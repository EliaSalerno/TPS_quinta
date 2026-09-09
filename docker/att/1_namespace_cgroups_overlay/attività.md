# Guida pratica: cgroups, namespace, mount --bind, overlayFS su WSL2

> Ambiente di riferimento: **WSL2** (verificare con `wsl -l -v` da PowerShell: la colonna VERSION deve indicare `2`). Se la distribuzione risulta in versione 1, convertirla con:
> ```
> wsl --set-version <NomeDistro> 2
> ```
> Questa attività **non funziona su WSL1**, perché non fornisce un kernel Linux reale e quindi non supporta cgroups né namespace.

---

## 0. Verifica preliminare: cgroup v1 o v2?

Prima di iniziare, controllare quale versione dei cgroups è attiva sulla distribuzione:

```bash
mount | grep cgroup
```

- Se compare **una sola riga** con `cgroup2 on /sys/fs/cgroup type cgroup2` → si è in **cgroup v2 unificato** (caso più comune su Ubuntu moderne, incluse quelle di default in WSL2). **Questa guida è scritta per questo caso.**
- Se compaiono **più righe** (es. `.../cgroup/pids`, `.../cgroup/memory`, ecc.) → si è in **cgroup v1**: in tal caso il percorso base è `/sys/fs/cgroup/pids/` e il file di assegnazione si chiama `tasks` invece di `cgroup.procs` (i comandi vanno adattati di conseguenza).

---

## 1. cgroups — limitare il numero di processi (controller `pids`)

### Obiettivo
Creare un gruppo, impostare un limite massimo di processi contemporanei (es. 5), assegnare la shell corrente al gruppo, lanciare processi `sleep` in background e verificare che il limite venga rispettato.

### a. Aprire un terminale WSL e passare a root

```bash
sudo -i
```

> **Nota importante emersa durante il debug:** usare sempre lo **stesso comando e la stessa sessione** dall'inizio alla fine dell'esercizio. Passare a root con `sudo su` e poi aprire ulteriori sotto-shell può generare confusione su quale sia il PID (`$$`) effettivo da assegnare al gruppo. `sudo -i` apre una shell di login pulita: da qui in avanti **non cambiare più terminale/shell** fino alla fine del test.

### b. Posizionarsi sul filesystem virtuale dei cgroup

```bash
cd /sys/fs/cgroup
```

(in cgroup v1 il path sarebbe `/sys/fs/cgroup/pids/`)

### c. Abilitare il controller `pids` nel cgroup padre (necessario in cgroup v2)

Questo passaggio **non è menzionato nelle guide scritte per cgroup v1** ma è **obbligatorio in cgroup v2**: senza di esso, il limite `pids.max` impostato nel sotto-gruppo non ha alcun effetto reale, pur venendo scritto correttamente e letto senza errori (comportamento "silenzioso").

```bash
cat cgroup.subtree_control       # verifica quali controller sono già abilitati
echo "+pids" > cgroup.subtree_control
cat cgroup.subtree_control       # ora deve comparire "pids" nell'elenco
```

### d. Creare il gruppo "prova"

```bash
mkdir prova
cd prova
```

### e. Impostare il numero massimo di processi attivabili

```bash
echo 5 > pids.max
cat pids.max        # deve restituire esattamente: 5
```

> **Attenzione al nome del file**: è `pids.max`, **non** `pids.cmax` (refuso comune in alcune tracce/guide). Il file `pids.max` contiene sempre e solo il valore impostato — è un parametro di configurazione, **non** un contatore che cambia da solo.

### f. Aggiungere il PID della shell corrente al gruppo

```bash
echo $$ > cgroup.procs
echo "risultato: $?"        # deve stampare 0 = scrittura riuscita
```

> In cgroup v1 il file si chiama `tasks`; in v2 si chiama **`cgroup.procs`**.

**Verifica fondamentale** (passaggio spesso trascurato ma decisivo): controllare che la shell sia *davvero* entrata nel gruppo, leggendo il proprio cgroup direttamente dal kernel:

```bash
cat /proc/self/cgroup
```

Il risultato atteso è:
```
0::/prova
```

Se invece compare `0::/` (cgroup radice) la shell **non è stata spostata nel gruppo**, e qualunque processo lanciato da quella shell (inclusi i `sleep`) erediterà il cgroup di sistema, **senza alcun limite**: in questo caso tutti i test successivi risulteranno "non funzionanti" anche se il gruppo e il limite sono configurati correttamente. Se capita, ripetere il comando `echo $$ > cgroup.procs` nella shell corrente e verificare di nuovo con `cat /proc/self/cgroup` prima di proseguire.

### g. Lanciare più processi in background per superare il limite

Per un test attendibile, i processi devono essere:
- lanciati **tutti insieme**, senza pause significative fra un lancio e l'altro (lanciarli uno alla volta "a mano" con freccia-su e invio può introdurre ritardi sufficienti a far terminare i primi `sleep` prima che si raggiunga il limite, specialmente se la durata è breve);
- di **durata sufficientemente lunga** da restare vivi durante tutta la verifica (`sleep 10` può essere già scaduto nel momento in cui si controlla, dando la falsa impressione che il limite non funzioni).

```bash
for i in $(seq 1 15); do sleep 300 & done
```

### h. Verificare che il numero di processi non superi il limite previsto

```bash
cat pids.current      # numero di processi attualmente vivi nel gruppo (shell inclusa)
cat cgroup.procs       # elenco dei PID effettivamente nel gruppo
jobs                   # job della shell corrente, con eventuali errori di fork
```

Con `pids.max=5`, il risultato atteso è:
- `pids.current` non supera mai **5** (shell compresa nel conteggio);
- solo un numero di `sleep` pari a `5 − 1 (shell)` riesce effettivamente a partire;
- per i tentativi eccedenti, bash stampa in output errori come:
  ```
  bash: fork: retry: Resource temporarily unavailable
  bash: fork: Resource temporarily unavailable
  ```
  Questo è il segnale che il kernel sta **negando la `fork()`** perché il cgroup ha raggiunto il tetto massimo di processi: il comportamento è corretto e atteso.

### Pulizia (per ripetere il test da zero)

```bash
kill <PID_dei_processi_residui>
cat pids.current      # dovrebbe scendere, lasciando solo la shell e gli eventuali sleep ancora vivi
```

### Riepilogo differenze v1/v2 (promemoria)

| Passaggio | cgroup v1 | cgroup v2 |
|---|---|---|
| Path base | `/sys/fs/cgroup/pids/` | `/sys/fs/cgroup/` |
| Abilitare controller nel padre | non necessario | `echo "+pids" > cgroup.subtree_control` |
| File limite | `pids.max` | `pids.max` |
| Assegnare processo | `echo $$ > tasks` | `echo $$ > cgroup.procs` |
| Contatore | non sempre disponibile | `pids.current` |

---

## 2. namespace — isolamento dello spazio dei PID

### Obiettivo
Creare un namespace di tipo PID, verificare che i processi al suo interno vedano PID diversi rispetto a quelli osservati dall'host.

### a. Aprire un terminale

### b. Creare il namespace PID e lanciare una shell al suo interno

```bash
sudo unshare -pf --mount-proc bash
```

- `-p` crea un nuovo PID namespace;
- `-f` (`--fork`) forka il processo `bash` in modo che diventi correttamente il PID 1 del nuovo namespace;
- `--mount-proc` rimonta `/proc` all'interno del namespace, altrimenti comandi come `ps` continuerebbero a leggere lo stato dei processi dell'host (perché `/proc` è collegato al PID namespace in cui è stato montato, non a quello del processo che lo legge).

### c. Lanciare un processo sleep in background (dentro il namespace)

```bash
sleep 1000 &
```

### d. Verificare l'elenco dei processi dentro il namespace

```bash
ps -edf
```

Ci si aspetta di vedere pochissimi processi, con la shell `bash` come **PID 1** (init del namespace) e `sleep` con un PID basso (es. 2 o 3) — completamente diverso e indipendente dalla numerazione dei PID dell'host.

### e. Aprire una seconda finestra terminale (fuori dal namespace) e verificare il PID reale

```bash
ps -edf | grep sleep
```

Lo stesso processo `sleep` risulterà avere un **PID diverso (quello "reale", assegnato dall'host)**, a conferma che il PID è una vista locale al namespace: lo stesso processo fisico ha due identificatori diversi a seconda dell'osservatore (dentro/fuori dal namespace).

---

## 3. mount --bind — montare una directory in un altro punto del filesystem

### Obiettivo
Verificare che una directory montata con bind mount condivida il contenuto reale con la directory di origine.

### a. Aprire un terminale

### b. Creare una directory di origine con qualche file

```bash
mkdir origine
echo "contenuto di prova" > origine/file1.txt
```

### c. Creare la directory di destinazione (vuota)

```bash
mkdir montata
```

### d. Montare origine su montata

```bash
sudo mount --bind origine montata
```

> **Attenzione**: il flag deve essere scritto con **due trattini ASCII standard** (`--bind`), non con un *en dash* (`–bind`, carattere tipografico spesso introdotto automaticamente da editor di testo o PDF): quest'ultimo produce un errore tipo "unrecognized option" e il montaggio fallisce.

### e. Verificare che montata sia effettivamente la stessa origine

```bash
ls montata          # deve mostrare file1.txt
cat montata/file1.txt

echo "modifica" >> montata/file1.txt
cat origine/file1.txt      # la modifica è visibile anche da qui: stesso contenuto, stesso inode
```

### f. Verificare con findmnt

```bash
findmnt | grep montata
```

Deve comparire una riga che indica `montata` come bind mount della directory `origine`.

### Pulizia

```bash
sudo umount montata
```

---

## 4. overlayFS — filesystem a strati (lower + upper)

### Obiettivo
Costruire una directory "mischiata" come sovrapposizione di un layer di sola lettura (`inferiore`) e uno scrivibile (`superiore`), e osservare il comportamento copy-on-write.

### a. Aprire un terminale

### b. Creare la directory inferiore con qualche file

```bash
mkdir inferiore
echo "contenuto originale" > inferiore/file1.txt
```

### c. Creare la directory superiore (vuota, sarà il layer scrivibile)

```bash
mkdir superiore
```

### d. Creare la directory mischiata (il punto di mount finale)

```bash
mkdir mischiata
```

### e. Creare la directory di lavoro (richiesta dal kernel, deve essere vuota)

```bash
mkdir lavoro
```

### f. Montare overlayFS

```bash
sudo mount -t overlay overlay -o lowerdir=inferiore,upperdir=superiore,workdir=lavoro mischiata
```

> Il primo argomento dopo `-t overlay` (qui scritto `overlay`, ma può essere un nome arbitrario, es. `inferiore+superiore`) è solo un'**etichetta descrittiva** per il device, senza significato funzionale: il comportamento del mount dipende esclusivamente dalle opzioni `lowerdir`, `upperdir`, `workdir`.

### g. Verificare con findmnt

```bash
findmnt | grep mischiata
```

Deve comparire una riga di tipo `overlay` con le opzioni lowerdir/upperdir/workdir indicate.

### h. Verificare il comportamento copy-on-write

```bash
ls mischiata                       # mostra file1.txt (ereditato da "inferiore")
echo "modifica" >> mischiata/file1.txt

cat inferiore/file1.txt            # invariato: "contenuto originale"
cat superiore/file1.txt            # ora contiene la versione completa e modificata del file
cat mischiata/file1.txt            # mostra la versione aggiornata (quella presente in "superiore")
```

Questo dimostra il meccanismo di **copy-up**: alla prima modifica, il file viene copiato integralmente dal layer inferiore al layer superiore, e da quel momento tutte le operazioni di lettura/scrittura sulla vista *mischiata* fanno riferimento alla copia nel layer superiore, lasciando intatto l'originale.

### Pulizia

```bash
sudo umount mischiata
```

---

## Problemi riscontrati durante l'esecuzione e relative soluzioni (log del debug)

Questa sezione riassume gli errori concreti incontrati nel eseguire l'esercizio 1 (cgroups), utile come checklist in caso di comportamento anomalo:

1. **`pids.cmax` invece di `pids.max`** → nome file errato, il limite non viene affatto impostato. Verificare sempre con `cat pids.max` che il valore scritto corrisponda a quello atteso.

2. **Limite impostato ma mai raggiunto, apparentemente "non funziona"** → causa quasi sempre: i processi di test (`sleep 10 &`) hanno **durata troppo breve** rispetto al tempo impiegato a lanciarli uno alla volta, per cui i primi terminano prima che si raggiunga il numero massimo. Soluzione: lanciare tutti i processi in un'unica istruzione (es. con un ciclo `for`) e con durata più lunga (es. `sleep 300`).

3. **Il file `cgroup.subtree_control` del padre non contiene `pids`** → in cgroup v2 il controller deve essere abilitato esplicitamente nel gruppo padre prima di poterlo usare in un sotto-gruppo. Verificare con `cat /sys/fs/cgroup/cgroup.subtree_control` e, se assente, eseguire `echo "+pids" > cgroup.subtree_control`.

4. **La shell non risulta assegnata al gruppo, pur avendo eseguito `echo $$ > cgroup.procs` senza errori apparenti** → causa tipica: la scrittura è stata eseguita in una shell/sotto-shell diversa da quella effettivamente usata per lanciare i processi di test (ad esempio per un uso non lineare di `sudo su` che apre nuove sotto-shell con PID diversi). Verificare **sempre** con:
   ```bash
   cat /proc/self/cgroup
   ```
   Il risultato deve mostrare il path del gruppo creato (es. `0::/prova`); se mostra `0::/` la shell è ancora nella radice e va ripetuta l'assegnazione nella shell corretta, **senza più cambiare terminale** fino al termine del test.

5. **`mount --bind` fallisce con errore di opzione non riconosciuta** → verificare che il flag `--bind` non contenga un carattere *en dash* (`–`) al posto del doppio trattino ASCII standard (`--`), errore comune quando i comandi vengono copiati da documenti Word/PDF.
