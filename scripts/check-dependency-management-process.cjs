// Run with Playwright and Chromium available.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const root = path.join(__dirname, '..');
const file = 'dependency-management-process.html';
const flow = fs.readFileSync(path.join(root, 'dependency-management-process.flow.txt'), 'utf8');
assert.doesNotMatch(flow, /[^\x00-\x7f]/);

// Compare highlighted steps in page order, including stops before release.
const paths = {
  clean: 'tracks gateway green edr ci deploy monitor',
  tool: 'tracks gateway green endpoint install monitor',
  'low-maint': 'tracks gateway yellow edr ci deploy monitor',
  malware: 'tracks gateway red',
  poisoning: 'tracks gateway red',
  confusion: 'tracks gateway red',
  typosquat: 'tracks gateway red',
  'unverified-ext': 'tracks gateway red exception',
  runner: 'tracks gateway green edr ci response',
  secret: 'tracks gateway green edr ci',
  update: 'gateway monitor routine',
  advisory: 'gateway monitor urgent',
  retired: 'monitor retire',
  leaked: 'monitor response',
  compromised: 'monitor response'
};

async function check(page, width) {
  await page.setViewportSize({ width, height: 850 });
  await page.goto(pathToFileURL(path.join(root, file)).href);
  const active = key => page.locator('[data-' + key + '][aria-pressed=true]').getAttribute('data-' + key);
  const click = (key, value) => page.locator('[data-' + key + '="' + value + '"]').click();
  const fits = () => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth);
  await page.locator('.examples summary').click();
  assert(await fits(), 'Page overflow at ' + width);

  assert.equal(await page.locator('[data-scenario]').count(), Object.keys(paths).length + 1);
  for (const [key, path] of Object.entries(paths)) {
    await click('scenario', key);
    assert.equal(await active('scenario'), key);
    const steps = await page.locator('.node.on-path:visible, [data-trigger].on-path:visible')
      .evaluateAll(els => els.map(el => el.dataset.node || el.dataset.trigger));
    assert.equal(steps.join(' '), path, key);
    assert(steps.includes(await active('node')), key);
    assert(await page.locator('#scenarioBanner').isVisible());
    assert(await fits(), key + ' overflow at ' + width);
  }

  await click('scenario', 'runner');
  assert.equal(await active('node'), 'edr');
  assert.match(await page.locator('#insBadge').innerText(), /CI\/CD runtime security/i);
  assert.equal(await page.locator('#insTitle').textContent(), 'Monitor and protect the build runner');
  assert.match(await page.locator('#insPoints').innerText(), /Harden-Runner.*audit mode.*blocking/s);
  await click('scenario', 'poisoning');
  assert(await page.locator('[data-node=edr]').isHidden());
  assert.equal(await active('track'), 'ext');
  assert.match(await page.locator('#scenarioText').innerText(), /isolated scan/);
  await click('scenario', 'malware');
  assert.equal(await active('track'), 'code');
  assert.match(await page.locator('#scenarioText').innerText(), /No CVE/);
  assert.match(await page.locator('.volume').innerText(), /Example.*990 .*99%/);
  await click('scenario', 'clean');
  const visibleText = key => page.locator('[data-node=' + key + ']').innerText();
  assert.match(await visibleText('tracks'), /proxy or private registry/);
  assert.match(await visibleText('gateway'), /npm install.*typosquatting.*dependency confusion/is);
  assert.match(await visibleText('gateway'), /composition analysis.*threat intelligence.*MCP servers.*tool poisoning/is);
  assert.match(await visibleText('ci'), /CI\/CD.*npm ci/is);
  assert.match(await visibleText('monitor'), /CI runners/);
  await click('scenario', 'unverified-ext');
  assert.doesNotMatch(await visibleText('gateway'), /npm install/);
  assert.doesNotMatch(await visibleText('monitor'), /CI runners/);
  assert.equal(await active('track'), 'ext');
  assert(await page.locator('[data-node=ci]').isHidden());
  await click('track', 'code');
  assert.equal(await active('scenario'), 'overview');
  assert(await page.locator('#scenarioBanner').isHidden());
  assert(await page.locator('[data-node=endpoint]').isHidden());
  assert.equal(await page.locator('.on-path').count(), 0);
  await click('scenario', 'clean');
  await page.locator('#resetScenario').click();
  assert.equal(await active('track'), 'all');
  assert.equal(await active('node'), 'tracks');

  for (const node of await page.locator('[data-node]').all()) {
    await node.click();
    assert.equal(await page.locator('#insTitle').textContent(), await node.locator('.node-title').textContent());
    if (width <= 980) assert(await node.evaluate(el => el.nextElementSibling.id === 'inspector'));
    assert(await fits());
  }
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_EXECUTABLE_PATH });
  try {
    const page = await browser.newPage({ reducedMotion: 'reduce' });
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    await page.route('https://**/*', route => route.fulfill({ contentType: 'text/css', body: '' }));
    await page.goto(pathToFileURL(path.join(root, 'index.html')).href);
    await page.locator('#n19 a').click();
    assert.equal(page.url(), pathToFileURL(path.join(root, file)).href);
    for (const width of [1440, 981, 768, 375, 320]) await check(page, width);
    assert.deepEqual(errors, []);
    console.log('Dependency flow, scenarios, track changes and layouts passed.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
