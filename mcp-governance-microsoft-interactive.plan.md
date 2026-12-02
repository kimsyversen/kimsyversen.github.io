Belongs to: [MCP governance in a Microsoft ecosystem, interactive](mcp-governance-microsoft-interactive.html)

# Plan: MCP governance in a Microsoft ecosystem, interactive

## Goal

A new page from the content of `mcp-governance-microsoft.html`. Design and Controls become one interactive diagram of the MCP call path, modeled on the architecture diagram in `AKS-sikkerhetsvurdering.html`. The old page stays unchanged.

## Sections and their jobs (MECE)

| Section | Job | Holds | Does not hold |
|---|---|---|---|
| Design | Where each part sits and which control lives on it | The diagram, filters by layer and objective, one detail panel per box (what it is, where it is set, controls, product guardrails, preview additions) | Order of work, tests, gaps, approval steps |
| Rollout and tests | Order of work and acceptance tests for the released design | Steps, test table | Control wording (lives on the box) |
| Gaps | What the sources or the design leave open | One list | Controls, tests |
| With preview (preview view only) | Process and checks for the preview additions | Approval workflow (interactive), tests added, pilot | Preview controls (they live on their box, marked preview) |

Rule: a control has one home box. Cross references are links to the box (`#n-<id>`) or to the gap (`#gap-...`).

## Build

```bash
python3 -I scripts/build-mcp-governance-interactive.py
python3 -I scripts/check-enterprise-agent-labels.py mcp-governance-microsoft-interactive.html
python3 -I scripts/section_anchors.py --check
```

The builder writes the page and the quote table in the fact check. Quotes come from `scripts/mcp_governance_evidence.py`, shared with the old page.

## Steps

- [x] Study the AKS diagram and repo conventions
- [x] Define the structure
- [x] Build the page
- [x] Verify statements against quotes and record the result
- [x] Index entry, label ledger, browser checks

## 2026-11-12, redesign for portrait and color

Goal from the owner: make the page beautiful and interactive, with no sideways scrolling in portrait mode, and with color. Content must stay correct and nothing essential may be lost.

Approach:

- Replace the 1226 px wide SVG with an HTML diagram that reflows. Boxes are links in a CSS grid, top to bottom: 1 source of truth, 2 policy targets and clients (four lanes: target, client, what sits before the gateway), 3 gateway with logging and the preview route, 4 company server.
- Draw connectors in one SVG layer that the script computes from the box positions, so they follow the layout at every width. Without script the boxes still read in order.
- Color with meaning, not one color per step: amber for the policy plane (Git, pipeline, policy targets), blue for the call path (clients, device, gateway, server), red for blocked and preview, neutral for logging.
- Desktop: diagram on the left, sticky detail panel on the right. Phone: panel below the diagram, Previous and Next to step through boxes, and a link back to the diagram.
- New interaction: Follow a path (one per client, plus the preview route and the blocked direct call) lights the boxes and lines on that path. Filters keep working and show matching counts on each box.
- Keep every panel's text, ids and the shared builder content unchanged. Keep `#n-<id>` and `#ctrl-<id>` links working.

Steps:

- [x] Rewrite the diagram, styles and script in the builder
- [x] Restyle the rest of the page with the same palette, light and dark
- [x] Compare content with the old build: every control, part and note still present
- [x] Browser checks: 375 px, 768 px and desktop, both designs, filters, paths, shared links, console
- [x] Label check, anchor check, fact check log

## Holistic review completed (2026-11-12)

- [x] Review all control, part, gap, test and workflow wording against current primary-source passages.
- [x] Correct released/preview boundaries, manual target work, identity/authorization and BYO topology.
- [x] Align STRIDE bases and related controls; preserve public IDs and regenerate exports.
- [x] Run quote, label, anchor, local-link, JavaScript/JSON syntax and deterministic-build checks.
- [ ] Browser QA follow-up: desktop/narrow rendering, console, filters, paths and preview deep links. Blocked by locked native access and in-app browser local-file URL policy; see fact check. No tenant acceptance tests have been run.

Completion pass: added mixed-mode connector enforcement and preview discovery/retry limits, aligned STRIDE T9/T14, and reran all static/build/evidence checks successfully. Browser QA was attempted again; Chrome remained unavailable and the Mac was locked. The browser follow-up above remains blocked; design-stage content review is complete.

Final completion pass: source and logic review complete, including workload-specific ACP availability (V216) and remaining automation wording. Static, source-snapshot and reproducible-build checks pass. Browser QA was retried and remains environment-blocked; no tenant acceptance test is claimed.

Commit attempted on `dev`; the workspace denied creation of `.git/index.lock` because git metadata is read-only. Reviewed changes remain uncommitted. Nothing was published.

## Gateway migration follow-up (2026-11-12)

- [x] Correct the preview explanation and test expectation: replacing the API Management service gateway with the separate AI Gateway resource requires a tested migration and rollback. Preserve baseline controls.
- [x] Recheck STRIDE gateway outage and private-path scenarios; their existing conditional bases cover this finding, so no STRIDE row or diagram change is needed.
- [x] Open the updated page in Firefox on desktop and exercise the preview switch, a cloud-client path and a call-layer filter.
- [x] Complete narrow-viewport and console checks for this revision (2026-11-12, local server, 375 px and desktop).
- [ ] Validate the proposed flows in a tenant before describing them as implemented controls.

This workspace again denied a local branch switch because `.git/index.lock` cannot be created. Edits are in the working tree on `master`; move them to `dev` before committing or publishing.

## Second holistic review (2026-11-12)

- [x] Restore V195 as verified and cite it for the separate AI Gateway product.
- [x] Fix the order of work, Purview "Applies to" and the GitHub built-in server gap wording.
- [x] Recheck the STRIDE page for the same issues; no change needed.
- [x] Second full read of every page line, logged per paragraph; fixed the Option 2 fragment and the blanket lead disclaimer (2026-11-12).
- [x] Move the working-tree changes from `master` to `dev` and commit (2026-11-12).

## Third review (2026-11-13)

- [x] Re-read every claim against its quote; fixed the cloud agent firewall gap (V23) and the V176 quote text; dates moved to 2026-11-13.
- [x] STRIDE page: no statement depends on the firewall wording; no change needed.

## Fourth review (2026-11-13)

- [x] Re-read every claim against its quote; V23 extended so the Playwright coverage statement is quoted. STRIDE I3 now cites V142 (secret exfiltration) with V125.

- 2026-11-13 sixth review: added V45 to the migration claim in the dedicated AI Gateway note. Repeat round follows.

- 2026-11-13 seventh review: added V217 for the local agents sentence. Per-statement round of all 168 claim and quote pairs repeated with written verdicts.

- 2026-11-13 eighth review: added V218 to V221, V44 on the BYO tool claim, and reworded the admin review sentence to match its source. Per-statement round repeated on all 169 pairs: pairs 110, 134, 141 and 158 compared against their printed quotes, all others identical to the reviewed text by diff. No findings.

- 2026-11-13 ninth review: added V222 and V39 on the connect step. Finding: the clause "AI Gateway can replace the API Management service gateway" had no quote (V36 only says Agent 365 can connect Azure AI Gateway). Reworded to V195, V36 and V194, and the Scope and Option 3 "replace" wording now says it is a design choice. Second finding in the same round: "This is the MCP server request queue" was cited only to V182 ("select the Requests (preview) tab"), which does not say MCP server. Added V223 ("To review and approve MCP server registration requests"). Third change: the two design-only sentences ("Until then, block at server level and authorize at the server" and "Gate promotion") now carry the recommendation tag, since their quotes (V188, V37, V44, V35) support only the premise. Fourth change: removed "This is advice only" (V107 does not say no control exists). Fixed, checks rerun, a fresh round follows.
- Ninth review, late finding: 'Custom and HTTP connectors need classic policies' cited V78, which only says they are not yet supported. Added V224 (source: 'continue using classic data policies') and reworded the sentence to match both quotes.
- Ninth review, second late finding: 'It is also an API Management service' was stronger than V197 ('uses Azure API Management behind the scenes'). Reworded to the quote. A final full round follows.

## 26 Nov 2026, verify inference tags

- [x] Check tagged claims against primary sources, edit builders, rebuild, run quote and label checks.

## 28 Nov 2026, statement review

- [x] Review rounds by five personas until two rounds in a row had no findings (rounds 13 and 14); fix verified findings in the builders; rebuild; record in the fact check.
- Open, outside this review: the first page may share the Defender status, GitHub switch, hook wording, device network link, private backend and figure description issues. Its connector and API Management resources statements were not checked. The threat model page's statements were not compared with these changes.

## 1 Dec 2026, statement review

- [x] Round 1: check every statement, verify findings with other personas, fix in the builders.
- [ ] Repeat rounds until two in a row have no findings; move the documentation date after the source recheck.
- Open, outside this review: the first page shares the web fetch approval wording, the Copilot Studio confirmation scope and Kusto sentence, and the cloud agent managed-policy sentence.
