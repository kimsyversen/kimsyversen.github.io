// Run with Playwright and Chromium available: node scripts/check-mcp-governance-process.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const base = path.join(__dirname, '..', 'mcp-governance-and-assessment-process');
const url = pathToFileURL(base + '.html').href;
const markdown = fs.readFileSync(base + '.md', 'utf8');
const counts = { 'local-stdio': [9, 9], 'local-http': [11, 14], internal: [11, 14], external: [10, 15] };

async function checkReferences(page) {
  await page.goto(url + '?deploy=external#scanning-applicability-matrix');
  const before = await page.evaluate(() => worksheetRows());
  const reference = page.locator('#control-reference');
  await page.locator('#scanning-applicability-matrix a[href="#ctrl-artifact-integrity"]').first().press('Enter');
  assert.equal(page.url(), url + '?deploy=external#ctrl-artifact-integrity');
  assert.equal(await page.evaluate(() => document.activeElement.id), 'control-reference');
  assert.match(await reference.innerText(), /Artifact integrity/);
  assert(await page.locator('#provider-scan-note').isVisible());
  await page.reload();
  assert(await reference.isVisible());
  assert.equal(await page.locator('[data-deploy=external]').getAttribute('aria-pressed'), 'true');
  assert.deepEqual(await page.evaluate(() => worksheetRows()), before);
  assert.equal(before.length, 26);
  assert(before.some(row => row[1] === 'Publisher or operator identity' && row[6].includes('vulnerability scanning (If available)')));
  const download = page.waitForEvent('download');
  await page.locator('#download-checklist').click();
  const file = await download;
  assert.equal(file.suggestedFilename(), 'mcp-assessment-external.csv');
  const lines = fs.readFileSync(await file.path(), 'utf8').split('\r\n');
  assert.equal(lines.length, 26);
  assert(lines.slice(1).every(line => line.startsWith('"Externally hosted",')));
  assert.equal(lines.filter(line => line.includes(',"Required",')).length, 10);
  assert.equal(lines.filter(line => line.includes(',"Required if applicable",')).length, 15);
  await page.emulateMedia({media: 'print'});
  assert(await reference.isHidden());
  assert.equal(await page.locator('.mandatory-controls tbody tr:visible').count(), 25);
  await page.emulateMedia({media: 'screen'});
  await page.locator('#provider-scan-note a').click();
  assert(await reference.isHidden());
  assert.equal(await page.evaluate(() => document.activeElement.id), 'ctrl-publisher-or-operator-identity');
  await page.goBack();
  await reference.waitFor();
  await page.goForward();
  await reference.waitFor({state: 'hidden'});
  assert.deepEqual(await page.evaluate(() => worksheetRows()), before);

  await page.goto(url + '?deploy=local-stdio#mandatory-controls-by-deployment');
  await page.locator('.deployment-matrix a[href="#ctrl-oauth-discovery-destinations"]').click();
  assert.deepEqual(await reference.locator('p:not(.evidence) > b').allTextContents(),
    ['OAuth discovery destinations', 'OAuth authorization code protection', 'OAuth proxy consent']);
  assert(await page.locator('#provider-scan-note').isHidden());
  await page.locator('[data-deploy=local-http]').click();
  assert(await reference.isHidden());
  await page.goto(url + '?deploy=bridge&local=local-stdio&hosted=internal#ctrl-provider-custody-of-credentials');
  assert(await reference.isVisible());
  assert.equal(await page.evaluate(() => worksheetRows().length), 1 + 18 + 25);
}

async function checkProfiles(page) {
  await page.goto(url + '#profile-catalog');
  for (const [id, filename] of [['profile-catalog', 'mcp-profile-catalog.csv'],
                                ['tool-capability-checklist', 'mcp-tool-capabilities.csv']]) {
    const link = page.locator('#' + id + ' a[download]');
    assert.equal(await link.getAttribute('href'), filename);
    const download = page.waitForEvent('download');
    await link.click();
    const file = await download;
    assert.equal(file.suggestedFilename(), filename);
    assert.match(fs.readFileSync(await file.path(), 'utf8'), /^Profile ID,.*Evidence/i);
    if (id === 'profile-catalog') {
      await page.locator('#profile-catalog a[href="#cross-tool-decision-matrix"]').press('Enter');
      await page.reload();
      const matrix = page.locator('#step-3-assess #cross-tool-decision-matrix');
      assert(await matrix.locator('table').isVisible());
      assert.deepEqual(await matrix.locator('tbody th').allTextContents(),
        ['Block', 'Reuse', 'High-risk review', 'Restricted review', 'Standard review']);
      await matrix.locator('a[href="#tool-capability-checklist"]').click();
    }
  }
  assert.equal(await page.locator('#tool-capability-checklist tbody tr:visible').count(), 5);
}

async function checkTableWords(page, width) {
  const issues = await page.evaluate(() => {
    document.querySelectorAll('.pane').forEach(pane => pane.hidden = false);
    document.querySelectorAll('details').forEach(details => details.open = true);
    const problems = new Set();
    const range = document.createRange();
    for (const table of document.querySelectorAll('table')) {
      const name = table.rows[0].innerText;
      if (!table.offsetWidth) problems.add('Hidden table: ' + name);
      if (table.parentElement.scrollWidth > table.parentElement.clientWidth &&
          !table.matches('.deployment-matrix, .mandatory-controls')) problems.add('Scroll: ' + name);
      for (const cell of table.querySelectorAll('th, td')) {
        if (!cell.offsetWidth || cell.closest('thead')?.offsetWidth === 1) continue;
        const nodes = document.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
        while (nodes.nextNode()) {
          const node = nodes.currentNode;
          for (const match of node.data.matchAll(/[a-zA-Z]{2,}/g)) {
            range.setStart(node, match.index);
            range.setEnd(node, match.index + match[0].length);
            if (range.getClientRects().length > 1) problems.add(name + ': ' + match[0]);
          }
        }
      }
    }
    return [...problems];
  });
  assert.deepEqual(issues, [], 'Table layout at ' + width + ': ' + issues.join(', '));
}

async function check(page) {
  await page.goto(url);
  const ids = await page.locator('[id]').evaluateAll(nodes => nodes.map(node => node.id));
  assert.equal(new Set(ids).size, ids.length, 'Duplicate ids');
  for (const hash of await page.locator('a[href*="#"]').evaluateAll(links =>
    links.filter(a => a.pathname === location.pathname).map(a => a.hash.slice(1)))) {
    assert(ids.includes(hash), 'Missing target ' + hash);
  }
  const controls = page.locator('.mandatory-controls tbody tr');
  assert.equal(await controls.count(), 28);
  assert.equal(await controls.locator('.evidence').count(), 28);
  assert.equal(await page.locator('#scanning-applicability-matrix th a').count(), 15);
  for (const name of await controls.locator('th').allTextContents()) {
    assert(markdown.includes('| ' + name + ' |'), 'Missing control in Markdown: ' + name);
  }
  // Stub clipboard access so neither test path touches the system clipboard.
  await page.evaluate(() => Object.defineProperty(navigator, 'clipboard', {
    value: { writeText: async text => { window.template = text; } }
  }));
  await page.locator('.routes a[href="#step-1-request"]').first().click();
  await page.locator('#copy-request').click();
  assert.equal(await page.evaluate(() => window.template.split('\n').length), 5);
  await page.evaluate(() => { navigator.clipboard.writeText = () => Promise.reject(); });
  await page.locator('#copy-request').click();
  assert.equal(await page.locator('#copy-result textarea').inputValue(), await page.evaluate(() => window.template));
  for (let step = 1; step <= 5; step++) {
    assert.equal(await page.locator('.pane:visible').count(), 1);
    assert.match(await page.locator('.pane:visible').getAttribute('id'), new RegExp('^step-' + step + '-'));
    if (step < 5) await page.locator('.pane:visible .pane-nav a').last().click();
  }
  await page.goto(url + '#step-3-assess');
  await page.locator('.assessment-path a').first().press('Enter');
  assert.equal(await page.evaluate(() => document.activeElement.id), '1-assessment-execution');
  await page.keyboard.press('Tab');
  assert(await page.evaluate(() => !!document.activeElement.closest('.methods')));

  await page.locator('.mast a[href="#detailed-control-descriptions"]').click();
  for (const [key, [required, conditional]] of Object.entries(counts)) {
    await page.locator('[data-deploy="' + key + '"]').click();
    await page.reload();
    assert.equal(await page.locator('.filter-pill[aria-pressed=true]').getAttribute('data-deploy'), key);
    assert.equal(await controls.locator('.is-req').count(), required);
    assert.equal(await controls.locator('.is-cond').count(), conditional);
    const expected = required + conditional;
    assert.equal(await page.locator('.mandatory-controls tbody tr:visible').count(), expected);
    const [headers, ...rows] = await page.evaluate(() => worksheetRows());
    assert.equal(rows.length, expected);
    assert(headers.includes('Evidence owner') && headers.includes('Evidence valid until'));
    assert(headers.includes('Source assessment ID if inherited'));
    assert(rows.every(row => row.length === headers.length && row[4] && row[5] && row[8] === 'UNKNOWN'));
    const credentialTest = rows.find(row => row[1] === 'Token handling')[4];
    assert(credentialTest.includes('protected storage'));
    assert.equal(credentialTest.includes('MCP OAuth.'), key !== 'local-stdio');
    const limits = rows.find(row => row[1] === 'Access limits')[4];
    assert.equal(limits.includes('Local processes.'), key.startsWith('local-'));
    const visibleLimits = await page.locator('#ctrl-access-limits').innerText();
    assert.equal(visibleLimits.includes('Local processes.'), key.startsWith('local-'));
    assert(!rows.some(row => key !== 'local-stdio' && row[4].includes('Local stdio.')));
    if (key === 'local-stdio') {
      assert(rows.some(row => row[6].includes('vulnerability scanning (Required)')));
      await page.evaluate(() => { window.print = () => {}; });
      await page.locator('#print-checklist').click();
      await page.emulateMedia({media: 'print'});
      assert.equal(await page.locator('.mandatory-controls tbody tr:visible').count(), expected);
      assert(await page.locator('#mandatory-filter-summary').isVisible());
      assert(await page.locator('#ctrl-http-origin-validation').isHidden());
      assert(await page.locator('#security-assessment-methodology').isHidden());
      await page.evaluate(() => window.dispatchEvent(new Event('afterprint')));
      assert(await page.locator('#security-assessment-methodology').isVisible());
      await page.emulateMedia({media: 'screen'});
    }
  }
  await page.locator('[data-deploy=bridge]').click();
  for (const local of ['local-stdio', 'local-http']) {
    for (const hosted of ['external', 'internal']) {
      await page.selectOption('#bridge-local', local);
      await page.selectOption('#bridge-hosted', hosted);
      await page.reload();
      assert.equal(await page.inputValue('#bridge-local'), local);
      assert.equal(await page.inputValue('#bridge-hosted'), hosted);
      const results = await page.evaluate(() => worksheetRows().slice(1));
      assert.equal(results.length, [...counts[local], ...counts[hosted]].reduce((a, b) => a + b));
      assert.equal(new Set(results.map(row => row[0] + row[1])).size, results.length);
    }
  }
  const download = page.waitForEvent('download');
  await page.locator('#download-checklist').click();
  const file = await download;
  assert.equal(file.suggestedFilename(), 'mcp-assessment-local-http-internal.csv');
  const csv = fs.readFileSync(await file.path(), 'utf8');
  assert.equal(csv.split('\r\n').length, 51);
  assert(!csv.includes('Externally hosted.'));
  await page.goBack();
  assert.equal(await page.inputValue('#bridge-hosted'), 'external');
  await page.goForward();
  assert.equal(await page.inputValue('#bridge-hosted'), 'internal');
  await page.goto(url + '?deploy=invalid#detailed-control-descriptions');
  assert.equal(await page.locator('[data-deploy=all]').getAttribute('aria-pressed'), 'true');
  await page.goto(url + '#bridge-checklist');
  assert.equal(await page.inputValue('#bridge-local'), 'local-stdio');
  assert.equal(await page.inputValue('#bridge-hosted'), 'external');
  await checkReferences(page);
  await checkProfiles(page);

  for (const width of [320, 390, 640, 641, 701, 768, 1024, 1081, 1440, 1576]) {
    await page.setViewportSize({width, height: 844});
    await page.goto(url + '#step-2-classify');
    const risk = page.locator('.risk-table');
    assert(await risk.evaluate(table => table.parentElement.scrollWidth <= table.parentElement.clientWidth),
      'Risk table overflow at ' + width);
    const lines = await risk.locator('th:first-child').evaluateAll(labels => labels.map(label => {
      const range = document.createRange();
      range.selectNodeContents(label);
      return range.getClientRects().length;
    }));
    assert.deepEqual(lines, [1, 1, 1, 1], 'Wrapped risk label at ' + width);
    await page.goto(url);
    if (width <= 1080) {
      await page.locator('#map-request a').click();
      assert(await page.locator('#request-actions').isVisible());
    }
    await page.locator('.map-outcome').first().click();
    assert(await page.locator('#copy-request').isVisible());
    await page.locator('[data-deploy=bridge]').click();
    await page.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'Overflow at ' + width);
    await page.locator('a[href="#cross-tool-decision-matrix"]:visible').first().click();
    assert(await page.locator('#cross-tool-decision-matrix table').isVisible());
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'Matrix overflow at ' + width);
    await page.goto(url + '?deploy=all#step-2-classify');
    await checkTableWords(page, width);
  }
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_EXECUTABLE_PATH});
  try {
    const page = await browser.newPage({reducedMotion: 'reduce'});
    page.setDefaultTimeout(5000);
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    const templates = ['mcp-profile-catalog.csv', 'mcp-tool-capabilities.csv'].map(file => new URL(file, url).href);
    await page.route('**/*', route => {
      const target = route.request().url();
      return target.startsWith(url) || templates.includes(target) ? route.continue() : route.abort();
    });
    await check(page);
    assert.deepEqual(errors, []);
    console.log('MCP assessment checks passed in Chromium ' + browser.version());
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
