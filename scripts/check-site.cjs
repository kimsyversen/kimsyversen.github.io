// Run npm ci, npx playwright install chromium, then npm test.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const root = path.resolve(__dirname, '..');
const problems = new Set();

async function inspect(page, file) {
  const errors = await page.evaluate(() => {
    const errors = [];
    const check = (ok, message) => { if (!ok) errors.push(message); };
    check(document.documentElement.scrollWidth <= innerWidth, 'horizontal overflow');
    for (const el of document.querySelectorAll('section, article')) {
      const heading = el.querySelector('h1,h2,h3,h4,h5,h6');
      if (heading) check(el.id || heading.id, 'missing container id ' + heading.textContent.slice(0, 60));
    }
    for (const h of document.querySelectorAll('h2,h3')) {
      const link = h.querySelector('a');
      if (link && link.pathname !== location.pathname) continue;
      check(h.id && link?.matches('.sec-link') && link.hash === '#' + h.id,
        'missing section link ' + h.textContent.slice(0, 60));
    }
    for (const group of document.querySelectorAll('section.group')) {
      const id = group.getAttribute('aria-labelledby');
      const ids = [...group.querySelectorAll('li.note')].map(li => Number(li.id.slice(1)));
      check(document.querySelector('.jump-links a[href="#' + id + '"] .jump-count')?.textContent === String(ids.length), id + ' badge');
      check(group.querySelector('.section-count')?.textContent === ids.length + ' pages', id + ' count');
      check(ids.every((n,i) => n > 0 && (!i || n < ids[i-1])), id + ' order');
    }
    return errors;
  });
  for (const error of errors) problems.add(file + ': ' + error);
}

async function main() {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.route(/^https?:/, route => route.fulfill({body: ''}));
    page.on('pageerror', e => problems.add(page.url() + ' ' + e.message));
    page.on('console', m => { if (m.type() === 'error') problems.add(page.url() + ' ' + m.text()); });
    const url = file => pathToFileURL(path.join(root, file)).href;
    await page.goto(url('index.html'));
    const entries = await page.locator('li.note h3 a').evaluateAll(links => links.map(a => a.getAttribute('href')));
    assert(entries.length && new Set(entries).size === entries.length);
    for (const file of ['index.html', ...entries, 'mcp-governance-microsoft.html']) {
      const html = fs.readFileSync(path.join(root, file), 'utf8');
      assert(!html.includes('.factcheck.md'), file);
      for (const [, target] of html.matchAll(/href="([\w./-]+\.(?:html|txt))"/g)) {
        assert(fs.existsSync(path.resolve(root, path.dirname(file), target)), file + ' ' + target);
      }
      for (const [, name, id] of html.matchAll(/\/([\w-]+\.evidence\.md)#ev-(V\d+)/g)) {
        const table = fs.readFileSync(path.join(root, name), 'utf8');
        assert(table.includes('id="ev-' + id + '"'), file + ' ' + id);
      }
      for (const width of [1360, 390]) {
        await page.setViewportSize({width, height: 900});
        await page.goto(url(file));
        await inspect(page, file);
        for (const tab of await page.locator('[role=tab], [data-view-btn]').all()) {
          if (await tab.isVisible()) {
            await tab.click();
            await inspect(page, file);
          }
        }
      }
    }
    assert.deepEqual([...problems], []);
    console.log(entries.length + ' entries, index and original MCP design checked at 1360 and 390 px');
  } finally {
    await browser.close();
  }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
