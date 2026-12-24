# billederapport.dk

Static landing page for [Billederapport](https://app.billederapport.dk), hosted on GitHub Pages.

It's a marketing site only. The actual app lives at `app.billederapport.dk`.

## Structure

Every page is one HTML file with inline CSS and its own JSON-LD. There is no build step and no shared stylesheet.

```
billederapport.dk/
├── index.html              # front page (Danish)
├── <page>/index.html       # one folder per page: use cases, free templates, legal pages
├── loesninger/index.html   # hub that links to every use-case page
├── 404.html
├── design.md               # design system: tokens, components, voice
├── CLAUDE.md               # working rules for this repo
├── llms.txt, llms-full.txt # summaries for AI crawlers, kept in step with the pages
├── robots.txt, sitemap.xml
├── CNAME, .nojekyll        # GitHub Pages: custom domain, no Jekyll
├── Makefile, scripts/      # import screenshots and the sample PDF, build the Word templates
└── assets/                 # fonts, logo, og (share images), report, screenshots, skabeloner (Word files)
```

## Copy must match the app

Only describe what the app does today. Check the code in `app.billederapport.dk` before you write about a feature, and keep the visible text, the JSON-LD and the `llms` files the same.

## Local preview

No build step. Serve the folder with any static server:

```bash
python3 -m http.server 4000
# or
npx serve .
```

Open http://localhost:4000.

## Deployment (GitHub Pages)

1. Push this repo to GitHub.
2. In the repo settings → **Pages**, pick **Deploy from a branch** and select `main` / `/ (root)`.
3. DNS: point `billederapport.dk` at GitHub Pages:
   - `A` records for `@` → GitHub Pages IPs (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153), **or**
   - `CNAME` for `www` → `<username>.github.io`.
4. The `CNAME` file at the repo root tells GitHub Pages which custom domain to use.
5. Enable **Enforce HTTPS** in the Pages settings once the cert is issued.

## Brand tokens

`design.md` is the source for colours, type and components. The main ones, set as CSS variables in `:root` on each page:

| Token       | Light     | Role                                 |
| ----------- | --------- | ------------------------------------ |
| `--ink`     | `#0E1A2B` | headings and body text               |
| `--slate`   | `#5C6678` | secondary text                       |
| `--primary` | `#2C5A8C` | buttons, links, focus ring           |
| `--brand`   | `#2F5D4F` | the dot in the logo, confirmed state |
| `--bg`      | `#FFFFFF` | page background                      |
| `--well`    | `#F4F5F8` | alternating sections                 |

Dark mode redefines the same variables. A new colour goes in `:root` and in `design.md` in the same change.
