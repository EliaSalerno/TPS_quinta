# Introduzione teorica: cgroups, namespace, mount --bind, overlayFS

## Obiettivo dell'attività

Il kernel Linux offre da anni un insieme di meccanismi di **isolamento e gestione delle risorse** che stanno alla base di tutte le tecnologie di containerizzazione moderne (Docker, LXC, Kubernetes, ecc.). Questa attività ha lo scopo di far sperimentare **manualmente**, senza alcun tool di containerizzazione, i quattro meccanismi fondamentali su cui questi strumenti si appoggiano:

1. **cgroups (control groups)** — limitare e contabilizzare le risorse usate da un gruppo di processi (qui: il numero massimo di processi attivabili contemporaneamente).
2. **namespace** — isolare la vista che un processo ha del sistema (qui: lo spazio dei PID, in modo che un processo dentro il namespace veda un proprio albero di processi indipendente da quello dell'host).
3. **mount --bind** — rendere visibile lo stesso contenuto di una directory in un altro punto del filesystem, senza copiarne i dati.
4. **overlayFS** — costruire un filesystem "a strati", dove le modifiche vengono scritte in un layer superiore senza toccare il layer di sola lettura sottostante (tecnica alla base delle immagini Docker).

L'obiettivo didattico non è usare Docker o altri strumenti di alto livello, ma capire **i mattoni di base del kernel** che questi strumenti orchestrano automaticamente.

Ambiente di lavoro: **WSL2** (Windows Subsystem for Linux versione 2), che a differenza di WSL1 esegue un vero kernel Linux all'interno di una VM leggera, e quindi supporta realmente cgroups e namespace (WSL1 non li supporta, perché traduce le system call senza un kernel Linux reale).

---

## 1. cgroups (control groups)

### Cosa sono
I **cgroups** sono un meccanismo del kernel Linux che permette di raggruppare un insieme di processi e di **limitare, contabilizzare e isolare** l'uso che questo gruppo fa di risorse di sistema: CPU, memoria, I/O, numero di processi (PID), banda di rete, ecc. Ogni tipo di risorsa è gestito da un **controller** (o *sottosistema*): `cpu`, `memory`, `pids`, `io`, ecc.

### cgroup v1 vs cgroup v2
Esistono due versioni dell'interfaccia dei cgroups, esposte attraverso il filesystem virtuale `/sys/fs/cgroup`:

- **cgroup v1**: gerarchie separate per ogni controller (es. `/sys/fs/cgroup/pids/`, `/sys/fs/cgroup/memory/`, ognuna con il proprio albero di gruppi indipendente).
- **cgroup v2**: gerarchia **unificata**, un solo albero sotto `/sys/fs/cgroup/`, dove ogni gruppo può abilitare uno o più controller tramite il file `cgroup.subtree_control`.

Le distribuzioni moderne (incluse le immagini Ubuntu usate di default in WSL2) utilizzano **cgroup v2**. Questo comporta differenze pratiche importanti rispetto a guide più datate scritte per v1:

| Concetto | cgroup v1 | cgroup v2 |
|---|---|---|
| Path del controller pids | `/sys/fs/cgroup/pids/<gruppo>/` | `/sys/fs/cgroup/<gruppo>/` (controller abilitato esplicitamente) |
| File limite processi | `pids.max` | `pids.max` |
| Assegnare un processo al gruppo | `echo $PID > tasks` | `echo $PID > cgroup.procs` |
| Contatore processi attivi | non sempre presente | `pids.current` |
| Abilitare un controller in un sotto-gruppo | automatico (una gerarchia per controller) | va abilitato esplicitamente nel padre con `echo "+pids" > cgroup.subtree_control` |

### Il controller `pids`
Il controller `pids` limita il **numero massimo di processi/thread** che possono esistere contemporaneamente all'interno di un cgroup. È utile per prevenire fork-bomb o per contenere l'uso di risorse di processi non fidati. Il limite si applica al numero di processi **vivi in un dato istante**, non al numero totale di processi lanciati nel tempo: un processo che termina libera immediatamente un "posto" nel conteggio.

---

## 2. namespace

### Cosa sono
I **namespace** sono un meccanismo del kernel Linux che permette di **isolare la vista** che un gruppo di processi ha di una particolare risorsa globale del sistema. Esistono diversi tipi di namespace, ciascuno per una risorsa diversa:

- **PID namespace**: isola lo spazio dei Process ID. Un processo all'interno del namespace vede un proprio albero di processi, a partire dal PID 1 (init del namespace), indipendente dai PID "reali" visti dall'host.
- **Mount namespace**: isola la vista dei mount point del filesystem.
- **Network namespace**: isola interfacce di rete, tabelle di routing, ecc.
- **UTS namespace**: isola hostname e domain name.
- **IPC, User namespace**: isolano rispettivamente le risorse di IPC e la mappatura user/group ID.

### Perché nel namespace i PID sono diversi da fuori
Quando un processo viene creato dentro un nuovo PID namespace, il kernel gli assegna un **nuovo PID locale al namespace** (tipicamente a partire da 1), mentre lo stesso processo continua ad avere anche un **PID "reale"** visibile dall'host (il namespace padre). Per questo lo stesso processo osservato da dentro il namespace (con `ps` dentro la shell creata da `unshare`) e da fuori (con `ps` in un altro terminale) mostra **due numeri di PID diversi** per lo stesso processo fisico.

Il comando `unshare` è lo strumento che permette di creare nuovi namespace e lanciare un processo al loro interno, senza bisogno di scrivere codice che invochi direttamente la system call `clone()` con i relativi flag (`CLONE_NEWPID`, `CLONE_NEWNS`, ecc.).

---

## 3. mount --bind

### Cosa fa
Un **bind mount** permette di "montare" una directory (o un file) già esistente in un altro punto del filesystem, **senza copiarne i dati**. Il punto di destinazione (mount point) diventa una vista alternativa sullo stesso contenuto: leggere, scrivere o modificare file da uno dei due path ha effetto immediato e visibile anche dall'altro, perché **entrambi puntano agli stessi inode sul disco**.

### A cosa serve
È una tecnica alla base di molte funzionalità di containerizzazione: ad esempio, per esporre una directory dell'host dentro un container (bind mount dei volumi Docker), oppure per riorganizzare parti del filesystem senza spostare fisicamente i dati.

---

## 4. overlayFS

### Cosa fa
**OverlayFS** è un filesystem "union", cioè capace di **sovrapporre logicamente più directory** (layer) e presentarle come un'unica directory di destinazione (il *merged/mount point*). I componenti principali sono:

- **lowerdir**: uno o più layer di **sola lettura** (il contenuto "base", immutabile).
- **upperdir**: un layer in **lettura/scrittura**, dove vengono scritte tutte le modifiche.
- **workdir**: una directory di lavoro interna usata dal kernel per operazioni atomiche (deve essere vuota e sullo stesso filesystem di `upperdir`).
- **merged (mischiata)**: il punto di mount che presenta la vista combinata di lower e upper.

### Copy-on-write
Il comportamento chiave di overlayFS è il **copy-on-write**: se si modifica un file che esiste solo nel layer inferiore, il kernel copia automaticamente il file nel layer superiore prima di applicare la modifica (tecnica *copy-up*). Questo significa che:

- il file originale nel `lowerdir` **non viene mai alterato**;
- la versione modificata risiede solo nell'`upperdir`;
- eliminare un file nella vista *merged* non cancella il file dal `lowerdir`, ma crea un marcatore speciale ("whiteout") nell'`upperdir` che nasconde il file nella vista combinata.

### Perché è importante
Questo è esattamente il meccanismo che permette alle **immagini container** (Docker, containerd, ecc.) di condividere layer di sola lettura comuni fra più container, mentre ogni container ha il proprio layer scrivibile isolato: efficiente in termini di spazio e velocità di avvio.

---

## Collegamento fra i quattro concetti

Questi quattro meccanismi, combinati, sono gli ingredienti di base con cui strumenti come Docker costruiscono un container:

- **namespace** → isolano la vista di processi, rete, filesystem, ecc.
- **cgroups** → limitano le risorse (CPU, memoria, numero di processi) che il container può consumare.
- **mount --bind / overlayFS** → costruiscono il filesystem del container, condividendo layer immutabili e isolando le modifiche.

Un "container" nella sua essenza tecnica è quindi un processo Linux ordinario, lanciato con un insieme opportuno di namespace attivati, vincolato da un cgroup, e con una root filesystem costruita tramite overlayFS.
