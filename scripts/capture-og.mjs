// Capture the 1200x630 share image of every page from its own hero.
//
// Reads each page's og:image path, opens the page from disk (no web server)
// and screenshots the hero with only the brand, headline, lede and phone, so
// nothing in the card is cut off mid-text.
//
// Usage: make og-cards            all pages
//        make og-cards PAGES="om-os ks-skabelon"
// Uses Playwright from the app repo (APP_REPO).
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve(import.meta.dirname, '..');
const appRepo = path.resolve(root, process.env.APP_REPO ?? '../app.billederapport.dk');
const { chromium } = await import(
  pathToFileURL(path.join(appRepo, 'sites/app/node_modules/playwright/index.mjs'))
);

const TYPES = {
  '.html': 'text/html', '.svg': 'image/svg+xml', '.avif': 'image/avif',
  '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2',
};

const CARD_CSS = `
  .site-header { position: static !important; border: 0 !important; }
  .site-header nav, .site-header .btn, .site-header .nav-login, nav.crumbs, .crumbs, .breadcrumb, nav[aria-label="Brødkrumme"], nav[aria-label="Brødkrummer"],
  .hero .cta-row, .hero .facts, .hero .trust-points, .hero .hero-card, .skip-link
    { display: none !important; }
  .hero { padding: 24px 0 0 !important; }
  .hero .hero-grid { align-items: start !important; }
  .hero .hero-copy { padding-top: 48px !important; }
  .hero h1 { font-size: 52px !important; line-height: 1.08 !important; }
  .hero .lede { font-size: 24px !important; line-height: 1.4 !important; }
  html, body { overflow: hidden !important; }
`;

const wanted = process.argv.slice(2);
const pages = ['', ...fs.readdirSync(root).filter((d) => fs.existsSync(path.join(root, d, 'index.html')))]
  .filter((p) => !wanted.length || wanted.includes(p || 'index'));

const browser = await chromium.launch(
  process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {},
);
const context = await browser.newContext({
  viewport: { width: 1200, height: 630 }, colorScheme: 'light', reducedMotion: 'reduce',
});
await context.route('**/*', (route) => {
  const url = new URL(route.request().url());
  if (url.host !== 'site.test') return route.abort();
  let file = path.join(root, decodeURIComponent(url.pathname));
  if (file.endsWith('/')) file += 'index.html';
  if (!fs.existsSync(file)) return route.fulfill({ status: 404, body: '' });
  return route.fulfill({
    body: fs.readFileSync(file),
    contentType: TYPES[path.extname(file)] ?? 'application/octet-stream',
  });
});

const done = new Set();
let failed = false;
for (const slug of pages) {
  const html = fs.readFileSync(path.join(root, slug, 'index.html'), 'utf8');
  const out = html.match(/property="og:image" content="https:\/\/billederapport\.dk\/([^"]+)"/)?.[1];
  // Legal pages share the front page's card and have no hero of their own.
  if (!out || done.has(out) || !html.includes('class="hero')) continue;
  done.add(out);
  const page = await context.newPage();
  await page.goto(`http://site.test/${slug ? `${slug}/` : ''}`);
  await page.addStyleTag({ content: CARD_CSS });
  await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.querySelectorAll('.hero img')].map((i) => i.decode().catch(() => {})));
  });
  const bottom = await page.evaluate(() =>
    Math.max(...[...document.querySelectorAll('.hero h1, .hero .lede')].map((e) => e.getBoundingClientRect().bottom)));
  await page.screenshot({ path: path.join(root, out) });
  if (bottom > 610) failed = true;
  console.log(`${bottom > 610 ? 'TEXT CUT OFF ' : ''}${out} (text ends at ${Math.round(bottom)}px)`);
  await page.close();
}
await browser.close();
process.exit(failed ? 1 : 0);
