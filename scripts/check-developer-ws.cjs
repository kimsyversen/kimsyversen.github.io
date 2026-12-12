// Check the public workstation map's labels, scenario coverage and citations offline.
// Run with node scripts/check-developer-ws.cjs. Source verdicts belong in the fact check.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const page = fs.readFileSync(path.join(__dirname, '..', 'Developer-WS.html'), 'utf8');
const script = page.match(/<script>([\s\S]*?)<\/script>/)[1];
new vm.Script(script, {filename: 'Developer-WS.html'});
function rows(name) {
  const match = script.match(new RegExp('var ' + name + ' = (\\[[\\s\\S]*?\\n  \\]);'));
  assert.ok(match, 'Missing ' + name);
  return JSON.parse(match[1]);
}

const ids = Array.from({length: 17}, (_, i) => 'D' + String(i + 1).padStart(2, '0'));
const cards = [...page.matchAll(/<article id="risk-(d\d+)" class="risk" data-id="(D\d+)" data-title="([^"]+)"[\s\S]*?<\/article>/g)];
const more = rows('MORE');
assert.deepEqual(cards.map(m => m[2]), ids.slice(0, 10));
assert.deepEqual(rows('START').map(([id]) => id), ids.slice(0, 10));
assert.deepEqual(more.map(m => m.id), ids.slice(10));
assert.equal((page.match(/class="seg" data-id=/g) || []).length, 10);

for (const [card, anchor, id, title] of cards) {
  assert.equal(anchor, id.toLowerCase());
  assert.ok(card.includes('>' + title + '</a></h3>'), 'Mismatched title for ' + id);
  assert.ok(card.includes('class="seg" data-id="' + id + '"'), 'Missing saved status for ' + id);
  assert.match(card, /<p class="impact">[^<]+<span class="tag">\[inference\]<\/span><\/p>/, id);
  assert.match(card, /<p class="finding"><span class="lbl">Evidence<\/span>[^<]+/, id);
  assert.match(card, /<p class="note"><a href="https:\/\//, id);
}
for (const m of more) {
  for (const key of ['t', 'impact', 'd', 'c', 'evidence']) {
    assert.ok(m[key]?.trim(), 'Missing ' + key + ' for ' + m.id);
  }
  assert.ok(m.refs.length, 'Missing evidence links for ' + m.id);
}

const markers = rows('PLACE');
assert.deepEqual(new Set(markers.map(([id]) => id)), new Set(ids));
assert.equal(new Set(markers.map(([id, box]) => id + '/' + box)).size, markers.length);
const sources = rows('SOURCES');
const urls = new Set(sources.map(s => s.u));
assert.equal(urls.size, sources.length);
const citations = [...page.matchAll(/<a href="(https:\/\/[^"]+)"/g)].map(m => m[1]);
for (const url of citations.concat(more.flatMap(m => m.refs.map(([url]) => url)))) {
  assert.ok(urls.has(url.split('#')[0]) || urls.has(url), 'Unlisted citation ' + url);
}
console.log(cards.length, 'checklist items,', more.length, 'further risks,', markers.length, 'markers,', sources.length, 'sources');
