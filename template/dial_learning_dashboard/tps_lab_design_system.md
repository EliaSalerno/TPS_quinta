---
name: "TPS / LAB — Technical Lab System"
description: "Dark-mode technical learning interface with deep forest-charcoal surfaces, mint-emerald interactive accents, and monospace telemetry labels."
---

## Overview

**TPS / LAB** is a precision technical learning environment for fifth-year computer science and telecommunications students. The visual language combines a deep forest-charcoal laboratory canvas with high-contrast mint-emerald accents (`#62E8A2`), crisp hairline borders, and monospace telemetry tags (`01 / MATERIALI`, `CTRL / 01`). The interface feels like a calibrated hardware instrument: calm, structured, and immediately interactive.

## Colors

The palette pairs deep forest-charcoal surfaces with a luminous mint-emerald accent for active states, badges, and the rotary mode selector. Dark mode is the primary polarity.

- **Primary & Accent:** Mint-emerald (`#62E8A2` / `#A6FFC9`) signals active mode, primary badges, and interactive dial indicators.
- **Surfaces:** Deep forest-charcoal (`#09100B` lowest, `#0E1510` base, `#161D18` low container, `#1A211C` container) creates subtle tonal separation without harsh black `#000000`.
- **Outlines:** Subtle dark-sage hairline borders (`#27332B` / `#3D4A41`) define cards, panels, and the rotary dial ticks.

```yaml
colors:
  accent: "#62E8A2"
  on-accent: "#003920"
  dark:
    primary: "#A6FFC9"
    on-primary: "#003920"
    primary-container: "#62E8A2"
    on-primary-container: "#003920"
    secondary: "#A0D2B1"
    on-secondary: "#053821"
    secondary-container: "#235238"
    on-secondary-container: "#BBEECC"
    tertiary: "#FFE8D3"
    on-tertiary: "#472A00"
    error: "#FFB4AB"
    on-error: "#690005"
    background: "#09100B"
    on-background: "#DDE4DC"
    surface: "#0E1510"
    surface-container-lowest: "#09100B"
    surface-container-low: "#121A14"
    surface-container: "#161D18"
    surface-container-high: "#1E2721"
    surface-container-highest: "#27332B"
    on-surface: "#EBF3EA"
    on-surface-variant: "#A6ADA6"
    outline: "#6D7A70"
    outline-variant: "#27332B"
```

## Typography

A three-font technical hierarchy: **Red Hat Display** for bold geometric headlines, **Instrument Sans** for clean, legible body copy, and **Source Code Pro** for monospace indices, tags, and telemetry readouts.

```yaml
typography:
  display-lg:
    fontFamily: "Red Hat Display"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 48px
    letterSpacing: -0.75px
  display-lg-mobile:
    fontFamily: "Red Hat Display"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Red Hat Display"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.4px
  headline-md:
    fontFamily: "Red Hat Display"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.2px
  title-md:
    fontFamily: "Red Hat Display"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.1px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Instrument Sans"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 19px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Source Code Pro"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.8px
  mono-md:
    fontFamily: "Source Code Pro"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.6px
```

## Layout & Spacing

Desktop-first split workspace (`1280px+`) with a 68% / 32% asymmetric two-column layout: the left column presents the active section hero and a 2x2 grid of module/level cards, while the right column houses the persistent rotary mode selector (`Selettore di modalità`). On smaller viewports (`< 1024px`), the control panel stacks cleanly below or above the cards. Spacing follows a strict 4px/8px grid.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 40px
  page-margin: 32px
```

## Elevation & Depth

Flat tonal layering with low-contrast 1px hairline outlines (`outline-variant` `#27332B`). No heavy drop shadows. Interactive cards elevate subtly on hover by stepping from `surface-container-low` to `surface-container` and brightening their border toward `primary-container` (`#62E8A2`).

## Shapes

Crisp, technical corners: 4px for micro badges, 8px for buttons and control bars, 12px for module cards, 16px for the hero presentation panel, and `9999px` for the circular rotary dial and status dots.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  full: 9999px
```

## Motion & Micro-interaction

Motion is crisp and mechanical. The rotary dial rotates smoothly over 450ms with an ease-out curve when toggled by click, or tracks pointer angle 1:1 during drag before snapping cleanly to 0° (`Teoria`) or 180° (`Pratica`). Card hover transitions land in 150ms.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  dial-rotate:
    duration: 450ms
    delay: 0ms
    timingFunction: cubic-bezier(0.22, 1, 0.36, 1)
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Direct, academic-technical, and clear in Italian (`Informatica e Telecomunicazioni — Classe 5ª`).
- **Capitalisation:** Sentence case for headings and descriptions (`Tecnologie e progettazione.`, `Moduli di teoria`); uppercase monospace for telemetry tags and indices (`01 / TEORIA`, `NODI E PROCESSI`, `CTRL / 01`).
- **Labels:** Action-oriented and concise (`Ruota verso Pratica`, `Apri scheda`).

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
