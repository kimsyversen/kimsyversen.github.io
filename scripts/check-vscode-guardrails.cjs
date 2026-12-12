// Exercise the simulator's own decision logic without executing any example action.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../wip/vscode-guardrails.html'), 'utf8');
const rules = html.match(/<script>\s*\(function\(\)\{([\s\S]+?)var gatesEl=/)[1];
const { st, change, evaluate, verdict, Q, ACTS, OPTS, PRESETS } =
  vm.runInNewContext(rules + '\n({ st, change, evaluate, verdict, Q, ACTS, OPTS, PRESETS })');

const settingsExample = JSON.parse(html.match(/<pre><code>([\s\S]*?)<\/code><\/pre>/)[1]);
assert.equal(settingsExample['chat.defaultConfiguration'].approvals, 'manual');
assert.equal(settingsExample['chat.agent.sandbox.enabled'], 'on');
assert.equal(settingsExample['chat.agent.sandbox.network.allowNetwork'], false);
assert.equal(settingsExample['chat.agent.sandbox.allowUnsandboxedCommands'], false);

const usedQuotes = new Set();
function checkQuote(id) {
  assert.ok(Q[id], 'Missing evidence for ' + id);
  usedQuotes.add(id);
}
for (const [, ids] of html.matchAll(/data-evidence="([^"]+)"/g)) {
  ids.split(' ').forEach(checkQuote);
}

function simulate(options) {
  const result = evaluate({ ...st, ...options });
  for (const gate of result.g) {
    gate.qs.forEach(checkQuote);
  }
  return result;
}

const fetch = simulate({ act: 'fetch' });
assert.equal(fetch.asks, 1);
assert.equal(fetch.why, 'answer');
assert.match(fetch.g[1].say, /host/);
assert.equal(simulate({ act: 'fetch', answer: 'no' }).why, 'no');
// The model assumes a blocked fetch requests separate approval to run outside the sandbox.
const fenced = { act: 'fetch', sandbox: 'on', net: 'blocked', answer: 'yes' };
assert.equal(simulate(fenced).asks, 2);
assert.equal(simulate(fenced).why, 'retry');
assert.equal(simulate(fenced).g[2].tag, 'inference');
const declinedRetry = simulate({ ...fenced, answer: 'yes', retry: 'no' });
assert.equal(declinedRetry.asks, 2);
assert.equal(declinedRetry.why, 'fence-no');
assert.deepEqual(Array.from(declinedRetry.g, gate => gate.state), ['pass', 'ask', 'stop']);
const approved = verdict(simulate({ ...fenced, retry: 'yes' }));
assert.match(approved[0], /approved a retry outside/);
assert.match(approved[1], /You approved the tool call/);
const assisted = simulate({ ...fenced, level: 'assisted', judge: 'yes', retry: 'yes' });
assert.equal(assisted.g[1].state, 'judge');
assert.equal(assisted.asks, 1);
assert.equal(assisted.ran, true);
assert.match(verdict(assisted)[1], /AI reviewer approved the tool call/);
assert.equal(simulate({ ...fenced, answer: 'no', retry: 'yes' }).g.length, 2);
assert.equal(simulate({ ...fenced, esc: 'never' }).why, 'fence');
assert.equal(simulate({ ...fenced, level: 'all', retry: 'no' }).why, 'fence-no');
assert.equal(simulate({ ...fenced, net: 'open' }).asks, 1);

const network = { act: 'curl', sandbox: 'on', net: 'blocked' };
assert.equal(simulate(network).why, 'retry');
assert.equal(simulate({ ...network, net: 'open' }).asks, 0);
assert.equal(simulate({ ...network, level: 'all', retry: 'no' }).why, 'fence-no');
assert.equal(simulate({ ...network, level: 'assisted', judge: 'no' }).why, 'answer');
const reviewed = { ...network, level: 'assisted', judge: 'no', answer: 'yes' };
assert.equal(simulate(reviewed).asks, 2);
const blocked = simulate({ ...reviewed, esc: 'never' });
assert.equal(blocked.asks, 1);
assert.equal(blocked.ran, false);
assert.match(verdict(blocked).join(' '), /Requests to run outside the sandbox are disabled/);

for (const sandbox of ['on', 'off']) {
  const edit = { act: 'env', sandbox };
  assert.equal(simulate(edit).why, 'answer');
  assert.equal(simulate({ ...edit, answer: 'yes' }).g[2].state, 'outside');
  assert.equal(simulate({ ...edit, env: 'off' }).asks, 0);
  assert.equal(simulate({ ...edit, level: 'all' }).asks, 0);
}
const mcp = { act: 'mcp', sandbox: 'on', net: 'blocked' };
assert.equal(simulate(mcp).why, 'answer');
const offline = simulate({ ...mcp, answer: 'yes' });
assert.equal(offline.why, 'mcp-network');
assert.equal(offline.g[2].tag, 'inference');
assert.equal(offline.asks, 1);
assert.match(verdict(offline)[0], /call allowed, connection blocked/);
assert.equal(simulate({ ...mcp, answer: 'yes', net: 'open' }).ran, true);
assert.equal(simulate({ ...mcp, answer: 'yes', sandbox: 'off' }).ran, true);
assert.equal(simulate({ act: 'rm' }).why, 'answer');
assert.equal(simulate({ act: 'rm', sandbox: 'on' }).asks, 0);
assert.equal(simulate({ act: 'ssh', sandbox: 'on', esc: 'never' }).why, 'fence');
assert.equal(simulate({ act: 'status' }).asks, 0);

// Stopping at a check must prevent later checks from running in every configuration.
const settings = Object.entries(OPTS).reduce((combinations, [key, options]) =>
  combinations.flatMap(combination => {
    const values = options.map(([value]) => value);
    if (key === 'answer' || key === 'retry') values.push(null);
    return values.map(value => ({ ...combination, [key]: value }));
  }), [{}]);
for (const { id } of ACTS) {
  for (const state of settings) {
    const result = simulate({ ...state, act: id });
    assert.deepEqual(Array.from(result.g, gate => gate.g),
      ['trust', 'approval', 'sandbox', 'review'].slice(0, result.g.length));
    assert.equal(result.ran, result.g.at(-1).state === 'after');
    assert.equal(result.ran ? 0 : 1, result.g.filter(gate => ['stop', 'pending'].includes(gate.state)).length);
    assert.equal(result.g.at(-1).state === 'pending', ['answer', 'retry'].includes(result.why));
    if (result.g.at(-1).state === 'pending') {
      assert.equal(result.requests.at(-1), result.why);
      assert.equal(state[result.why], null);
    }
    if (state.trust === 'restricted') assert.equal(result.why, 'trust');
    if (result.g[2] && id === 'fetch' && state.sandbox === 'on') {
      assert.equal(result.g[2].tag, 'inference');
    }
    if (result.g[1]?.state === 'ask') assert.equal(state.answer, 'yes');
    if (result.g[2]?.state === 'ask') assert.equal(state.retry, 'yes');
    assert.ok(verdict(result).every(Boolean));
  }
}
assert.deepEqual(usedQuotes, new Set(Object.keys(Q)), 'Unused evidence');

// Neither a tool approval nor a retry carries over to a different scenario.
change('act', 'fetch');
change('sandbox', 'on');
change('net', 'blocked');
change('answer', 'yes');
assert.equal(evaluate(st).why, 'retry');
change('retry', 'yes');
assert.equal(evaluate(st).ran, true);
change('answer', 'no');
change('answer', 'yes');
assert.equal(evaluate(st).why, 'retry');
change('retry', 'yes');
change('act', 'curl');
assert.equal(evaluate(st).why, 'retry');
change('act', 'fetch');
assert.equal(evaluate(st).why, 'answer');
change('answer', 'yes');
change('net', 'open');
assert.equal(evaluate(st).why, 'answer');
for (let i = 0; i < PRESETS.length; i++) {
  change('answer', 'yes');
  change('retry', 'yes');
  change('preset', i);
  assert.equal(st.act, 'fetch');
  assert.equal(st.answer, null);
  assert.equal(st.retry, null);
}
console.log(`Guardrails simulator checks passed for ${ACTS.length * settings.length} configurations.`);
