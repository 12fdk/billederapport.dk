# Billederapport — Design System

The single source of truth for the visual language of `billederapport.dk`. Match this when adding or editing UI. All tokens live inline in `index.html` under `:root` — keep them in sync with this document.

The system is adapted from **Cadrify** (designmd.ai, `eugene-mccarthy/cadrify`): quiet operational software that looks like a well-run public service, not a start-up landing page. It replaced the earlier cream-paper-and-orange system in December 2026 because that look had become the default output of AI site generators and no longer set Billederapport apart.

> **Migration status (2026-12-06).** Every page, the 404 page, the logo, the icons, the app (app repo PR #383) and the framed app screenshots follow this system. Still in the old orange look: the example PDF report and the OG cards. See the "Migration checklist" at the end of this file.

## Design principles

- **White canvas, ink text.** The page is `#FFFFFF`. Text is a deep navy ink (`#0E1A2B`), never pure black. No cream, paper, beige, stone or ivory backgrounds anywhere.
- **Structure is drawn with hairlines, not tints or shadows.** A 1px translucent-ink line separates rows, frames cards and tables, and underlines table headings. Sections on the marketing site are separated by space and by pale grey wells; full-width hairlines belong in the app, not on the landing page.
- **Colour is spent on two things only: actions and state.** Civic blue is the one action colour. Forest green means confirmed. Amber means draft or needs review. Crimson means destructive or failed. If something is coloured, it means something. Nothing is coloured for decoration.
- **Dense and calm.** Facts are shown as facts: a figure, a label, a table cell. Nothing on the page explains how it works; if a section needs a paragraph to be understood, the section is wrong.
- **Sentence case everywhere.** Headings, buttons, table headings, navigation. No tracked uppercase labels, no eyebrow or kicker lines above headings, no coloured or italic phrase inside a headline.
- **Mobile-first phrasing.** Hero copy, CTAs and visuals assume a phone in the field. The product is a phone app, so the marketing should look like one too.
- **Motion is rare and functional.** Nothing moves unless the user did something. Respect `prefers-reduced-motion`.
- **Danish-first.** All copy in Danish (`lang="da"`). Currency in DKK. No translation infrastructure.

## Color tokens

Defined in `index.html` `:root`. Reference via `var(--token)` — never hardcode hex in new rules.

### Ink (text and structure)
| Token | Light | Role |
| --- | --- | --- |
| `--ink` | `#0E1A2B` | Headings, body text, structural lines |
| `--ink-700` | `#25334A` | Secondary headings |
| `--ink-600` | `#3D485C` | Ghost-button text |
| `--slate` | `#5C6678` | Secondary text, captions, table headings |
| `--subtle` | `#616B80` | The lightest text colour allowed on white (4.5:1). Lighter steps are for fills and graphics only, never text |
| `--ink-400` | `#8C94A3` | Fills, disabled graphics |
| `--ink-300` | `#BDC2CC` | Fills |
| `--ink-200` | `#DCDFE5` | Fills, tracks |
| `--ink-100` | `#EBEDF1` | Fills |

### Canvas
| Token | Light | Role |
| --- | --- | --- |
| `--bg` | `#FFFFFF` | Page background |
| `--surface` | `#FFFFFF` | Cards, panels, phone frame |
| `--well` | `#F4F5F8` | Recessed wells: alternating marketing sections, the quote block, hover rows, disabled fields |

### Hairlines
| Token | Value | Role |
| --- | --- | --- |
| `--hair` | `rgba(14, 26, 43, 0.12)` | Default: card and table borders, row dividers, inputs |
| `--hair-soft` | `rgba(14, 26, 43, 0.08)` | Soft dividers inside a panel |
| `--hair-strong` | `rgba(14, 26, 43, 0.20)` | Under table headings, top of fact rows |

### Action (civic blue)
| Token | Value | Role |
| --- | --- | --- |
| `--primary` | `#2C5A8C` | Primary button fill, links, focus ring, selected nav, info pills |
| `--primary-hover` | `#1F3F66` | Hover on filled buttons |
| `--primary-pressed` | `#163059` | Active/pressed |
| `--primary-soft` | `#EEF3F9` | Secondary button fill |
| `--on-primary-soft` | `#1F3F66` | Secondary button text |
| `--focus-halo` | `#DCE7F2` | 3px halo around the 1px blue focus edge |

### Brand (forest)
| Token | Value | Role |
| --- | --- | --- |
| `--brand` | `#2F5D4F` | The brand colour and the confirmed state: the dot in the logo, "sendt", "inkluderet" |
| `--brand-dark` | `#21443A` | Text on `--brand-soft` |
| `--brand-soft` | `#DBE7E2` | Confirm-button fill, confirmed pills |

### State
Each state is a pale fill, a mid border and dark text from the same hue. Always pair the colour with text (and an icon where the pill is small).

| State | Fill | Border | Text | Meaning |
| --- | --- | --- | --- | --- |
| success | `#E2F3E9` | `#A5D6B9` | `#1D6B41` | OK, sendt, inkluderet, ja |
| warning | `#F8F2DA` | `#E5D696` | `#7A5E10` | Kladde, afventer sync, nej (where "nej" is a limitation, not an error) |
| danger | `#F7EAEA` | `#E4B9B9` | `#7A1F1F` | Fejl, destructive confirmation |
| info | `#E3EDFA` | `#A9C5EA` | `#24558F` | Neutral status, "under behandling" |

Signal amber (`#A38219`) and crimson (`#9B2C2C`) exist as solid values for icons and destructive buttons only. Never decorative.

### Dark mode
| Token | Value | Role |
| --- | --- | --- |
| `--bg` | `#0A111C` | Canvas |
| `--surface` | `#131F2E` | Cards, phone frame |
| `--well` | `#182536` | Recessed wells |
| `--ink` | `#E6EBF2` | Text (never pure white) |
| `--slate`, `--subtle` | `#9BA5B5` | Secondary text |
| links and accents | `#6096D0` | Link colour and selected states |
| hairlines | `rgba(230, 235, 242, 0.14 / 0.09 / 0.24)` | Same three roles as in light |

Filled primary buttons keep the deep `#2C5A8C` with white text in dark mode. State pills invert to a dark fill with the pale colour as text (e.g. success `#163426` / `#A5D6B9`). Shadows stay ink-tinted and never coloured.

### Semantic aliases
- `--bg`, `--surface`, `--well`, `--text` (= `--ink`), `--text-muted` (= `--slate`), `--border` (= `--hair`) swap by colour scheme. Prefer these in component rules.
- `--link`: text links (`--primary` in light, `#6096D0` in dark, where `--primary` is too dark to read as text).
- `--focus`: the focus ring as one `box-shadow` value (`0 0 0 1px var(--primary), 0 0 0 4px var(--focus-halo)`). Every `:focus-visible` uses it.
- State colours are tokens too: `--success-fill`, `--success-border`, `--success-text`, and the same for `warning`, `danger` and `info`.

## Typography

- **Marketing font:** `Source Sans 3`, self-hosted variable woff2 (Latin subset, versioned filename, `font-display: swap`, preloaded). Weights used: 400 (body), 600 (headings, labels, buttons), 700 (h1, h2). Fallback stack: `"Source Sans 3", "Source Sans Pro", system-ui, -apple-system, "Segoe UI", sans-serif`.
- **App font** (for reference; lives in the app repo): `Inter` 400/500/600. The framed screenshots on the site therefore show Inter, the page around them Source Sans 3. That is intended: the app is a tool, the page is a document.
- **Monospace:** only for real identifiers: CVR number, report ids, timestamps. Use the system mono stack (`ui-monospace, "SF Mono", Menlo, Consolas, monospace`) so the page ships one font file. Never for labels, prices, bylines or decoration.
- **Base size:** `17px` body, `1.6` line height. Smoothing on.
- **Headings:** one colour (`--ink`), one weight per level, `text-wrap: balance`.
  - `h1`: `clamp(2.125rem, 4.6vw, 3.5rem)`, 700, line height 1.1, `-0.02em`.
  - `h2`: `clamp(1.75rem, 3.2vw, 2.25rem)`, 700, line height 1.2, `-0.02em`.
  - `h3`: `1.1875rem` (19px), 600, line height 1.3.
- **Lede:** `1.1875rem`, `--slate`, max `34em`.
- **Small / meta:** `0.9375rem` (15px), `--slate`.
- **Fact labels:** `0.875rem` `--slate` above a `1.0625rem` 600 `--ink` value. Sentence case, no tracking.
- **Numbers:** `font-variant-numeric: tabular-nums` on prices, dates and any aligned figure.

There is no display face, no serif, no uppercase tracked style and no italic accent phrase.

## Spacing & layout

- **8px base.** Steps: `4, 8, 12, 16, 24, 32, 48, 64, 96`. Nothing in between.
- **Container:** `max-width: 1200px`, horizontal padding `clamp(1rem, 4vw, 4rem)`.
- **Section rhythm:** `64px` top and bottom (`96px` for the hero on desktop). Adjacent sections alternate between the white canvas and a `--well` block with `6px` radius inside the container. Two white sections in a row collapse the rhythm; a full-width tinted band is not used.
- **Well markup:** a well section is `<section class="section section-alt"><div class="container"><div class="well">…`. The section gets `32px` block padding, the well `clamp(24px, 4vw, 48px)`. Count the alternation backwards from the FAQ, which is always white; the CTA is always a well.
- **Grid:** 12 columns, `24px` gutters. The hero is `1.1fr / 0.9fr` above `900px`, single column below.
- **Sticky header:** `64px`, white, `1px --hair` bottom border, `top: env(safe-area-inset-top, 0px)`. No translucency, no blur.
- **Smooth scroll:** `scroll-padding-top: 80px`.
- **Rows are dense:** one line high where the content allows, no zebra striping, `--well` only on hover.

## Radii & shadows

| Token | Value | Use |
| --- | --- | --- |
| `--radius-sm` | `2px` | Inputs, chips, photo thumbnails |
| `--radius` | `4px` | Buttons, cards, panels, status fills |
| `--radius-lg` | `6px` | Large surfaces: the phone frame, well blocks, the plan card |
| `--radius-full` | `999px` | Status pills and avatars only |

Depth is mostly flat; hairlines do the work shadows do elsewhere.

| Token | Value | Use |
| --- | --- | --- |
| `--lift` | `0 1px 2px rgba(14,26,43,.08)` | Every button at rest; filled primary adds `inset 0 1px 0 rgba(255,255,255,.14)` |
| `--shadow-1` | `0 1px 0 rgba(14,26,43,.04), 0 1px 2px rgba(14,26,43,.06)` | Cards that need it: the plan card |
| `--shadow-2` | `0 2px 4px rgba(14,26,43,.06), 0 8px 16px rgba(14,26,43,.06)` | Dropdowns, the device toggle menu if one appears |
| `--shadow-3` | `0 12px 32px rgba(14,26,43,.12)` | Dialogs, over a 28% ink scrim |

Shadows are always ink-tinted. No coloured shadows, no gradients, no glassmorphism.

## Components

### Buttons (`.btn`)
- Height `44px` (`48px` for `.btn-lg` in the hero and pricing), padding `0 18px`, radius `--radius`, weight 600, `15px`, sentence case, `--lift` at rest.
- `.btn-primary`: `--primary` fill, white text. Hover `--primary-hover`, active `--primary-pressed`.
- `.btn-secondary`: `--primary-soft` fill, `--on-primary-soft` text. Replaces the old ghost button.
- `.btn-confirm`: `--brand-soft` fill, `--brand-dark` text. Only for a confirming action.
- `.btn-ghost`: no fill, `--ink-600` text, `--well` on hover. Nav actions only.
- Disabled: 45% opacity. Focus-visible: `1px` `--primary` edge plus a `3px` `--focus-halo` ring (`box-shadow: 0 0 0 1px var(--primary), 0 0 0 4px var(--focus-halo)`).
- No arrows (`→`) appended to button or link text. The label is the verb.

### Header / nav
- White, `64px`, hairline underneath. Brand mark plus "Billederapport" in 600 `19px`.
- Links in 600 `15px` `--ink`; the current page gets a `2px` `--primary` underline, not a colour change.
- Nav links hidden below `820px`. Below `560px` the "Log ind" text link hides and only the primary button remains. Below `400px` the brand name hides and only the mark remains. All nav links and the brand link are at least `44px` tall.
- Front page: Funktioner, Sådan virker det, Pris, Spørgsmål. Subpages: the same four. No hamburger.

### Hero
- Two columns above `900px`, single column below. White background, no gradients, no blobs.
- Left: `h1` (max `18ch`), lede, a CTA row (`.btn-primary` + `.btn-secondary`), then `.facts`.
- `.facts`: a row of three fact items under a `1px --hair-strong` top rule. Each item is a `--slate` label over a 600 `--ink` value: "Pris / 199 kr pr. måned ekskl. moms", "Brugere / Ubegrænset", "Prøveperiode / 14 dage, intet kort". Keep these facts identical to the pricing card and FAQ. Below `900px` the items stack with `--hair-soft` dividers. This replaces the old one-line `.hero-price` with middle dots.
- `.hero-proof` (front page, below `900px` only): an excerpt of page 2 of the example report between the CTA row and `.facts`, so a phone visitor sees the finished product in the first screen. Full column width up to `440px`, `3 / 2` crop with `object-fit: cover`, `1px --hair` border, `--radius-sm`, and a `15px` `--slate` caption that says the example is made up. It is an image, not a link, so it never competes with the CTA. It is eager with `fetchpriority="high"`; from `900px` the `<picture>` serves an empty GIF and the figure is hidden, so desktop downloads nothing extra.
- Front page spacing below `900px`: `24px` above the `h1`, `16px` above the lede, `24px` above the CTA row. The primary CTA and the whole report excerpt must fit in 390×844 and 360×740; measure again if the `h1` or lede gets longer.
- Right: the **framed iPhone screenshot** (`.phone` wrapping a `<picture>`, AVIF + WebP, eager, `fetchpriority="high"`). Upright, no rotation. The frame is baked into the source PNG; the CSS adds only an ink-tinted `filter: drop-shadow(0 12px 32px rgba(14,26,43,.12))`.
- Vertical pages: the same framed iPhone screenshot, showing a report from that trade (`trade-<key>-{360,720}`): the trade's own template, a finding with status, description and a photo from the trade, the other findings folded. The shots come from the app repo's trade showcase (`make screenshots-trades`, data in `sites/app/tests/screenshots/trades/trades.ts`). Pages for the same trade share a shot; `/loesninger` shows the report list with every trade. The floating `.hero-card` is a white panel with a `--hair` border and `--shadow-1`, above the phone's top-right corner from `900px`, and under the phone below. It is decorative (`aria-hidden`); the screenshot carries the alt text. No rotation.
- Trust points: a plain list with `--brand` check icons (Lucide `check`, 1.5px stroke, 20px).

### Phone screenshot (`.phone`)
- A `<picture>` wrapper only. Source PNGs come from the app repo's framed Playwright shots (`make screenshots`, `make screenshots-trades`); `make import-screenshots` re-encodes them with `scripts/import-screenshots.py` (Pillow, runs under `uv`).
- Pre-resize to 720px wide (plus 360px for the trade heroes), AVIF + WebP.

### Strip / social proof
- Sits directly under the hero inside the container: a `1px --hair` line above and below, `16px` padding.
- Left: "Dansk firma. Data i EU. Ikke ejet af nogen i din branche." in 600 `--ink`. Right: the five categories (Ejendom, Skader og forsikring, Byggeri, Service og vedligehold, Rådgivning og tilsyn) in `--slate`, wrapping as needed, each a `44px`-tall inline-flex link. No icons, no middle dots.

### Features (`.features`)
- A definition list, not a card grid. Two columns above `860px`, one below, with a `1px --hair-strong` top rule and a `--hair` line under every item.
- Each item: `dt` 600 `--ink` (max `13em` column), `dd` `--slate` `16px`. Below `480px` the term sits above the description.
- Eight items on the front page, six on subpages. No icons, no tiles, no hover lift. Feature body copy stays under 30 words.

### Steps (`.steps`)
- No screenshots in the steps; the gallery shows the app.
- A three-row table, because the content is a real sequence: a `3ch` number column (tabular, `--slate`), "Trin" (600), "Hvad der sker" (`--slate`), and "Hvor" (`--slate`, 24% width). Table heading row in 600 `13px` `--slate` over a `--hair-strong` rule; body rows divided by `--hair`. The table has `min-width: 600px` inside an `overflow-x: auto` wrapper so it scrolls on a phone instead of jamming.

### Content tables (`.steps.steps-stack`)
- Three-column hairline tables for facts on the use-case pages: what the document must contain, and a worked example that is always labelled as made up. Same look as `.steps`; below `640px` each row stacks and the column name comes from `data-label`. Because the rows become blocks, the table carries explicit `role` attributes.
- Section order on these pages: contents table (white), worked example (well), features (white), steps (well), who reads it and common mistakes (white), pricing (well), FAQ (white).

### Why / quote
- A `--well` block with `--radius-lg`, `40px` padding. The quote is set in `clamp(1.25rem, 2.3vw, 1.625rem)` 400 `--ink`, max `34em`, no quotation glyph, no border rail. A `--slate` `15px` paragraph follows. The four "why" points move into the FAQ or stay as a plain list to the right above `760px`.

### Pricing
- One plan card: white, `1px --hair` border, `--radius`, `--shadow-1`, `32px` padding, two columns above `760px`.
- Left: `h3` "Billederapport for hele firmaet", the amount in 700 `clamp(2.5rem, 5vw, 3.5rem)` with "pr. måned" in `17px` `--slate`, a `15px` `--slate` VAT line, the `.btn-primary`, then `.plan-promise`.
- Right: an inclusion table as a list with `--hair` dividers. Each row is the thing on the left and "Ubegrænset" or "Inkluderet" on the right in 600 success text (`#1D6B41`). No check-mark pictograms.
- `.plan-promise`: a `--well` block, `--radius`, `16px` padding, `15px` `--slate`, lead phrase in 600 `--ink`. One per page, on every page with a pricing card.
- Inclusion rows: an item that starts with "Ubegrænset" reads "Rapporter / Ubegrænset"; anything else reads "<item> / Inkluderet".
- No badge, no accent ring, no "featured" treatment. One plan does not need to win against anything.

### Report preview (`#rapport`)
- Three PDF pages in a row (one column below `760px`), each with a `1px --hair` border and `--radius-sm`, no shadow. The section is always a well so the white pages stand out. On the front page it comes before the screenshot gallery.

### Screenshots gallery / carousel (`.carousel` + `.shots-grid`)
- Unchanged mechanics (device toggle rewriting `srcset`, scroll-snap track, arrows, visible-item counts 3 / 2 / 1, source sizes 500 / 1200 / 1800 px).
- `.device-toggle` buttons are `.btn-secondary` at `40px` with the active one as `.btn-primary`. Arrows are white `44px` circles with a `--hair` border and `--shadow-2`; disabled at 45% opacity.
- Captions: `h3` 600 `17px`, one line of `--slate` `15px`.

### Skabelon download (`.tpl-download`)
- Unchanged: one `.btn-primary` "Download som Word" above the sheet, a `--slate` note under it, hidden in print, `data-umami-event="template-download"`. Wide tables in the sheet stay in `.tpl-table-wrap` with `overflow-x: auto`.

### FAQ
- `<details>` / `<summary>` per item, no JS toggles. Items sit on the white canvas divided by `--hair` lines; no card, no shadow, no tinted band.
- Summary: 600 `17px`, `44px` minimum height, Lucide `chevron-down` 20px in `--slate` that rotates 180° on `[open]`. Open state does not change colour.
- Answers: `17px/1.65`, max `70ch`.
- Focus: the standard blue edge plus halo.

### CTA section
- A `--well` block, left-aligned text, `h2` plus one sentence in `--slate`, then `.btn-primary` and `.btn-secondary`. No gradient.

### Footer
- White, `1px --hair` top border, four columns above `680px` (brand `1.4fr`, then App, Produkt, Løsninger).
- Brand column carries the legal identity (`.footer-org`): "12F ApS, CVR 45362957", the address and `support@billederapport.dk`. The CVR number may be set in the mono stack.
- Footer-bottom band: `15px` `--slate`, copyright and "Bygget af 12F.dk" left; Privatlivspolitik, Handelsbetingelser, "Hostet i EU. GDPR." right. Links are `44px`-tall inline-flex boxes.

## Iconography

- Lucide line icons, `1.5px` stroke, `16px` or `20px`, inline `<svg>` with `stroke="currentColor"`, `fill="none"`, round caps and joins. No icon fonts, no emoji, no filled or two-tone icons, no decorative tiles behind icons.
- Icons appear only where they carry meaning: the check in the trust list, the chevron in the FAQ, the download icon on the Word button, the arrows on the carousel.

## Imagery

- **Logo mark:** the document-and-photo mark is kept but recoloured: document `--ink`, photo white with a `--ink` stroke, landscape `--ink`, the sun `--brand`. Light and dark variants in `assets/logo/` (`logo-color.svg`, `logo-dark.svg`), 26×26 in the nav, 24×24 in the footer. The orange sun is retired.
- **Favicon and app icons:** regenerate from the recoloured mark at the existing sizes.
- **OG cards:** `assets/og/og-card.png` plus one per vertical page, 1200×630, captured from the page's own hero in light mode exactly as before. Recapture every card after the migration.
- **No raster decoration.** The phone screenshots and the report images are the only raster content. No stock photography, no illustration.

## Accessibility

- `lang="da"`; OG locale `da_DK`.
- Skip link to `#main`.
- Decorative SVGs carry `aria-hidden="true"`.
- Every interactive element shows the blue edge plus `--focus-halo` on `:focus-visible` (never `:focus`).
- Contrast (WCAG, computed): `--ink` on white 17.5:1; `--slate` 5.8:1 (5.3:1 on `--well`); `--subtle` 5.4:1 on white and 4.9:1 on `--well`, which is the floor for text; white on `--primary` 7.1:1; `--on-primary-soft` on `--primary-soft` 9.6:1; state text on its own pale fill: success 5.6:1, warning 5.4:1, danger 8.8:1, info 6.4:1. Dark mode: text 15.8:1, muted 6.7:1, links 6.1:1. Text is never set in `--ink-400` or lighter.
- Never rely on colour alone. Every state pill carries text; the inclusion table says "Ubegrænset" rather than showing a tick.
- Touch targets at least `44×44px`: buttons, nav links, footer links, strip links, FAQ summaries, device toggle, carousel arrows. Inline link rows use `inline-flex` with `min-height: 44px` and negative `margin-block` to keep the visual rhythm.
- `prefers-reduced-motion: reduce` zeros every transition and makes the carousel scroll instantly.

## Performance

- Single-file HTML with inline CSS, inline structured data, one tiny script for the footer year, the carousel and Umami.
- One self-hosted font file (Source Sans 3 variable, Latin subset), preloaded, versioned filename. No Google Fonts request, no second family.
- `dns-prefetch` for `app.billederapport.dk` and the Umami host.
- No client-side framework and no CSS framework.

## Voice & content

- **Danish, plain, direct.** Short sentences. Say what a thing does. No SaaS jargon, no exclamation marks, no marketing superlatives.
- **Speak to the person on site.** "Færdig, inden du kører hjem." "Designet til store handsker, kolde fingre og skarpt sollys."
- **Sentence case everywhere**, including headings, buttons and table headings.
- **Facts as facts.** Price, trial length and user count appear as label/value pairs or table cells, never as a sentence that restates them, and never joined with middle dots.
- **CTAs are verbs:** "Prøv gratis i 14 dage", "Se eksempel-rapport", "Download som Word", "Åbn appen".
- Prices always "kr pr. måned" with "ekskl. moms" on its own line.

## Analytics events (Umami)

Unchanged. Conversion tracking is declarative via `data-umami-event` (+ `data-umami-event-*` props); the one scripted exception is FAQ opens.

| Event | Props | Where |
| --- | --- | --- |
| `signup-click` | `placement`: `nav` \| `hero` \| `pricing` \| `cta-bottom` \| `footer` | Every link to `app.billederapport.dk/signup` |
| `open-app-click` | `placement`: `cta-bottom` \| `footer` | Links to the app root |
| `report-preview-click` | `placement`: `hero` | Hero secondary CTA anchoring to `#rapport` |
| `report-pdf-download` | — | The example-report PDF button |
| `template-view-click` | `placement`: `hero` | Secondary CTA on the skabelon pages anchoring to `#skabelon` |
| `template-download` | `template`: the page slug | "Download som Word" above each skabelon sheet |
| `device-toggle` | `device`: `mobile` \| `tablet` \| `desktop` | Screenshot gallery toggle |
| `faq-open` | `question`: the question text | Every `.faq-item` (scripted) |

Every new signup or open-app link carries the event and a `placement` prop; reuse existing names across pages; never add a vendor or move tracking into inline `onclick`.

## When making changes

- Reuse the existing patterns (fact row, definition list, hairline table, well block, plan card) rather than inventing chrome. If a new token is needed, add it to `:root` in `index.html` *and* here in the same change.
- Test light and dark, and 360px, 760px and 1200px. The 560px, 820px and 900px breakpoints are load-bearing.
- After any visual change, serve the folder (`python3 -m http.server 4000`) and look at it in a browser.
- Any content change bumps the page's `<lastmod>` in `sitemap.xml` and the `dateModified` in its JSON-LD, and updates `llms.txt` / `llms-full.txt` where sections, pricing or FAQ changed.

## Things to never do on this site

- Use a cream, paper, beige, stone or ivory background, or a terracotta, coral or orange accent on it.
- Put a coloured or italic phrase inside a headline, or an eyebrow or kicker label above one.
- Use tracked uppercase small text as a labelling style, or monospace for anything but a real identifier.
- Add gradients, glassmorphism, coloured shadows, hover lifts, scroll-triggered fades or rotated elements.
- Give static cards a shadow. Hairlines separate; `--shadow-1` is for the plan card only.
- Use amber or crimson decoratively, or ink lighter than `--subtle` for text.
- Add a hamburger menu, a CSS or JS framework, a chat widget, a cookie banner or any popup.
- Use stock photography, illustration or emoji. The framed screenshots are the brand visual.
- Use lorem ipsum, even temporarily.

## Migration checklist

Work in this order so the live site never mixes the two systems for long:

1. ~~**Tokens and type.**~~ Done 2026-12-06. Replace the `:root` block in `index.html` and the subpages with the tokens above; swap the font preload and `@font-face` to a self-hosted Source Sans 3 variable woff2; remove the Inter stylistic sets.
2. ~~**Components.**~~ Done 2026-12-06, including the 404 page. Rebuild header, hero (fact row, upright phone), strip, features (definition list), steps (table), quote well, pricing card, carousel chrome, FAQ, CTA well and footer per this document. Delete the gradient blobs, the plan badge and the accent ring.
3. ~~**Logo and icons.**~~ Done 2026-12-06 (dark variant: light ink, sun `#6FAF95` so it reads on the dark canvas). The app repo's own `logo/` assets are part of step 4. Recolour `assets/logo/*.svg`, regenerate favicon and app icons.
4. ~~**App.**~~ Done 2026-12-06 in app repo PR #383. Port the same tokens to `app.billederapport.dk/sites/app/src/app.css` (Inter stays as the app font). Issue #380 there currently aligns the app to the *old* palette; redirect it to this one before merging.
5. **Screenshots, report and OG cards.** Screenshots done 2026-12-06 (`make import-screenshots`), including a real trade screenshot in every vertical page's hero. Still to do: the example PDF (`make import-report-pdf`) from the restyled app, then every OG card. The OG cards show the hero, so recapture them after the screenshots.
6. **Check.** Light and dark, 360 / 760 / 1200 px, contrast of every state pill, `lastmod` bumps.
