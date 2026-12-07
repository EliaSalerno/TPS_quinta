---
name: "Quaderno Web 5ª"
description: "Sistema editoriale e tattile nei toni calmi del verde eucalipto per percorsi didattici HTML, CSS e JavaScript in quinta superiore."
---

## Overview

**Quaderno Web 5ª** è pensato per studenti di quinta superiore indirizzo informatico che lavorano su un miniprogetto web (HTML, CSS, JavaScript). Questa versione adotta un **tema notturno blu profondo e rosso scuro**, fluido e riposante per gli occhi, con superfici blu notte a strati e accenti cremisi scuro.

## Colors

La palette notturna abbina superfici blu notte (`#0C1421` → `#182438`) a un rosso scuro intenso (`#8F2326`) per le azioni principali e blu chiaro (`#93B7F0`) per collegamenti e indicatori di fase ad alta leggibilità.

- **Primary (`#8F2326` / `#A83636`):** Pulsanti principali, filtro attivo e barra di avanzamento.
- **Secondary (`#93B7F0` / `#1D3154`):** Tag di fase, link di navigazione e badge secondari su sfondo scuro.
- **Surface (`#0B121E` → `#1B273B`):** Sfondo notturno blu profondo senza nero puro (`#000000`) per evitare aloni sul testo chiaro.
- **Semantic (`success`, `error`):** Feedback immediato nei quiz e stato di completamento degli obiettivi.

```yaml
colors:
  primary: "#8F2326"
  on-primary: "#FFFFFF"
  primary-container: "#A83636"
  on-primary-container: "#FFEDEB"
  secondary: "#93B7F0"
  on-secondary: "#0A2244"
  secondary-container: "#1D3154"
  on-secondary-container: "#D6E4FF"
  tertiary: "#E09F67"
  on-tertiary: "#3A1E05"
  tertiary-container: "#4D2C10"
  on-tertiary-container: "#FFE3C9"
  success: "#6CD4AD"
  on-success: "#093626"
  success-container: "#13382C"
  on-success-container: "#B2ECD6"
  error: "#FF8984"
  on-error: "#5C090D"
  error-container: "#4D1619"
  on-error-container: "#FFDAD7"
  background: "#0B121E"
  on-background: "#E6EDF7"
  surface: "#0B121E"
  surface-dim: "#080E17"
  surface-bright: "#1E2B42"
  surface-container-lowest: "#111B2E"
  surface-container-low: "#142035"
  surface-container: "#19263E"
  surface-container-high: "#202F4B"
  surface-container-highest: "#283959"
  on-surface: "#E6EDF7"
  on-surface-variant: "#A9B8CE"
  outline: "#7D8FA8"
  outline-variant: "#2C3B57"
```

## Typography

La tipografia è interamente **senza grazie e fluida**, pensata per risultare leggera e naturale: **Outfit** per i titoli morbidi e arrotondati, **Hanken Grotesk** per testi e opzioni di risposta, e **Spline Sans Mono** per i riferimenti di fase, snippet e punteggi.

```yaml
typography:
  display-lg:
    fontFamily: "Outfit"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 48px
    letterSpacing: -0.4px
  display-lg-mobile:
    fontFamily: "Outfit"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.2px
  headline-lg:
    fontFamily: "Outfit"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.2px
  headline-lg-mobile:
    fontFamily: "Outfit"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: 0px
  headline-md:
    fontFamily: "Outfit"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: 0px
  title-md:
    fontFamily: "Outfit"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Hanken Grotesk"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25px
    letterSpacing: 0px
  body-md:
    fontFamily: "Hanken Grotesk"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Hanken Grotesk"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: "Spline Sans Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.2px
  code-sm:
    fontFamily: "Spline Sans Mono"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
```

## Layout & Spacing

Il layout adotta una struttura **Dual-Zone Workspace** fluida e reattiva:
- Su mobile (`< 768px`), flusso verticale a colonna singola con padding laterale `16px` e blocchi ben distanziati.
- Su tablet e desktop (`>= 768px`), contenitore fluido centrato fino a `1160px` con griglia asimmetrica per le card obiettivi (card in evidenza o a respiro variabile) e pagina quiz centrata su colonna singola leggibile (`max-w-3xl`).

Scala di spaziatura basata su passo da `8px` (con mezzo passo da `4px` per micro-allineamenti interni).

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 24px
```

## Elevation & Depth

Stile **Tactile Notebook**: nessuna ombra pesante, nessun effetto vetro (`backdrop-blur`), nessun bordo laterale colorato (`border-l-4`). La profondità si ottiene con:
1. Passaggi tonali tra sfondo (`surface` / `surface-container-low`) e card (`surface-container-lowest`).
2. Bordi sottili da `1px` in `outline-variant` (`#C0C8C5`) per definire le schede come fogli su un tavolo da lavoro.
3. Ombra naturale appena percepibile solo sugli stati hover o sul contenitore attivo del quiz.

## Shapes

Angoli morbidi ma disciplinati, coerenti con un quaderno digitale fluido:
- Card obiettivi e contenitore quiz: `12px` (`md`) o `16px` (`lg`).
- Pulsanti primari, secondari e opzioni risposta: `8px` (`DEFAULT`).
- Tag di modulo (`HTML`, `CSS`, `JS`), filtri e badge di completamento: pillola `full`.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Le transizioni sono rapide, fluide e rispettose di `prefers-reduced-motion`. Solo `transform`, `opacity` e `color`/`background-color` vengono animati. Nessuna animazione continua o decorativa.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tono di voce:** Chiaro, concreto, amichevole ma tecnico quanto basta per una quinta informatica. Niente frasi motivazionali generiche o inglesismi superflui.
- **Lingua:** Italiano per tutta l'interfaccia, con termini tecnici standard (`DOM`, `Flexbox`, `Grid`, `fetch`, `localStorage`, `async/await`) lasciati invariati.
- **Azioni:** Verbi diretti orientati al risultato (`Apri verifica`, `Segna completato`, `Prossima domanda`, `Torna agli obiettivi`).
- **Stati e numeri:** Punteggi, percentuali e conteggi obiettivi usano sempre numeri tabellari (`tabular-nums`) e font monospace `label-sm`.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`

## Do's and Don'ts

- **Fare:** Usare una sfumatura verde delicata e riposante sul fondo principale (`surface` verso `surface-container-low`) e lasciare ampio respiro intorno ai contenuti.
- **Non fare:** Mai usare verdi fluo/fosforescenti, gradienti viola/ciano, badge numerati decorativi `01 / 02 / 03`, strisce `border-l-4` sulle card o `backdrop-blur`.
