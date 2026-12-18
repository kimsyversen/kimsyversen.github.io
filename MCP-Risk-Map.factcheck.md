# Microsoft risk and threat links, 12 December 2026

Compared the [risk definitions](MCP-Risk-Map.html#classification-boundaries) with the [74 scenarios](mcp-governance-stride.threats.tsv). The 75 links from 13 checklists to 62 threats are interpretation by AI. A scenario can involve several controls. For example, E3 covers both command parsing (M03) and local HTTP exposure (M07). M13 links to the [scope limits](mcp-governance-stride.html#scope-limits) because the model excludes tool discovery. T14 concerns returned text.

Verified both directions of every link in Chromium at 1440 and 375 pixels. The diagram and zone table shortcuts, framework filters, keyboard focus, shared links, saved ratings and General view passed. No sideways page scroll or console errors. The index entries point to the same 14 cards and 74 scenarios.

The label check passed for 134 texts. The live quote check matched 216 of 218 quotes. The [Agent 365 gateway overview](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway) no longer contains the recorded wording for gw1 and gw3. Both failed before this change. The link review leaves the product evidence and its date unchanged.

# 14 November 2026: full statement recheck

This review supersedes earlier rows for the texts listed under "Changed". Every source in the page's source list was retrieved again on 14 November 2026, and the VS Code documentation pages behind the VS Code tab were read again (page dates 11 November 2026). Each page statement was compared with its quote and the surrounding passage: static prose, 14 cards, both mappings, General and Microsoft placements, start rows, product rows and callouts. A second full pass found one more error (the tool approval row, listed under "Changed"). A third full pass after that fix found nothing further.

## Changed

| Text | Verdict on 14 November 2026 | Evidence / reason |
|---|---|---|
| Quote `mi1` (Mitiga title) | CORRECTED | Mitiga retitled the article (updated 12 November 2026). New quote: "Stealing MCP Tokens in Claude Code: A Man-in-the-Middle Attack Chain via ~/.claude.json". |
| "Mitiga disagrees." (Current box, General view) | CORRECTED | Not supported. Mitiga writes "Anthropic classified the report as an out-of-scope determination", "The determination is defensible on those terms", "Anthropic claims this is by design" and "However, your CISO won't." The page now reports those points. Supersedes ledger rows that say "Mitiga disagrees". |
| M03: "The results it names are ..." | CORRECTED | The specification lists five risks for local server compromise (also command obfuscation and data loss). The page now says "The risks it names include". |
| M09 and M11: "This map assigns it a separate CoSAI home; see the mapping rules below." | REMOVED | Unclear, and the card header already lists the entries. |
| VS Code row "Ways a server gets added" | CORRECTED | "The default browse flow opens Find MCP Servers in Customizations; the legacy gallery depends on the marketplace setting" is not in the current docs. Docs: "MCP: Browse MCP Servers Open MCP discovery", "Customization Marketplace (Preview)", Dev Container config is "editor-managed", and `code --add-mcp` targets "editor-managed configuration, not the portable Copilot files". |
| VS Code row "Configuration destinations" | CORRECTED | "labelled deprecated in the guided flow" is not in the docs. Docs: "For new Copilot configurations, use these native destinations, not .vscode/mcp.json or profile mcp.json. Those files use the deprecated Local harness's editor-managed servers format." |
| VS Code row "Sandbox for local servers" | CORRECTED | Auto-approval is scoped. The MCP configuration reference page (rendered text, fetched 21 Nov 2026) says "editor-sandboxed MCP tools are auto-approved. This does not describe the Copilot harness's approval behavior." The sentence opens with a Local harness label. |
| VS Code row "What servers can ask of the model" | CORRECTED | `chat.mcp.serverSampling`: "Configure model access for editor-managed sampling. Copilot runtime sampling has a separate approval flow." |
| VS Code row "Tool approval" and the M09 device policy placement (Microsoft view) | CORRECTED | "always presents a confirmation" was stated as fact for every session. The policy reference says it (`vp2`), but "Manage AI settings in enterprise environments" says of Copilot harness sessions: "a tool marked false removes Allow all from the permissions picker for the whole session. It does not require confirmation for each call to that tool. Assisted permissions and saved session approvals can still approve it." Both texts now carry that limit. New source `vai`, new quote `vp3`. Supersedes the 10 November M09 device policy line. |
| Limits | ADDED | "The Local harness is deprecated and will be removed in February 2027." |
| Review dates (header, Current box, VS Code and Microsoft table intros, source notes for cc, codex, vconf) | UPDATED | Moved to 14 November 2026 after the full recheck. Heading ids keep their old text. |
| Footer | ADDED | "Tags on this page" key for `[inference]` and `[unverified]`, replacing the footer sentence that defined `[inference]`. Repeated "Nothing here was tested" lines removed from the two table intros and Limits; the footer still says it. |

## Gaps

- `cxcmd` and `studio3` match their sources only when whitespace is ignored.
- No setting, policy or attack path was run.

# 10 November 2026: risk-by-zone table scope and controls

This review supersedes the 9 November check for the risk-by-zone table. The page now shows each mapped component with its related finding, requirement, or control, exposes an exact quote and source link where the claim has a registered quote, and links each risk to its full checklist. “No mapped component” means this reference scenario assigns no component to that zone. It does not claim that no control exists.

New Microsoft policy claims were checked against primary documentation retrieved on 10 November 2026. The General-view sandbox and approval recommendations reuse MCP specification and CoSAI evidence reviewed on 9 November 2026:

- **M03 / Device policy, General view:** the page recommends requiring local servers to run sandboxed with minimal default privileges, tagged `[inference]`. It also says covered Copilot allowlists can match specific commands but do not verify code or provide runtime isolation, tagged `[inference]`. Evidence: `localsandbox`, `gh1`, `gh2`, `gh4`.
- **M03 / Device policy, Microsoft view:** the same Copilot command allowlist is shown with its scope and limitations. Windows On-device Agent Registry can control server access per agent, but it is prerelease and specific to that registry. Evidence: `gh1`, `gh2`, `gh4`, `odr2`, `odr4`.
- **M09 / Device policy, General view:** requiring human approval for high-impact tools and keeping prompts reviewable is a recommendation, tagged `[inference]`, based on the specification and CoSAI's human-in-the-loop and approval-fatigue risks. Evidence: `spt1`, `cs9`, `cs13`.
- **M09 / Device policy, Microsoft view:** VS Code's enterprise policy can make selected tools ineligible for auto-approval; the documentation says those tools always request confirmation. Evidence: `vp2`.
- **VS Code tool-approval row:** the new `ChatToolsEligibleForAutoApproval` control and its confirmation behavior were checked against the policy reference. The distinction from global auto-approval remains explicit.

The table still does not assert every control available for every product. Detailed risk checks remain in the risk cards. Browser status is self-reported, and no client policy or command was run. The quote checker verifies source wording and source links, not enforcement behavior.

# Final statement and MECE audit: 9 November 2026

This audit supersedes earlier completion claims and stale wording in the historical inventories below. The authoritative content is the current HTML and its generated data. The earlier claim that quote matching established correct attribution was false: four Copilot Studio quote identifiers had been overwritten by CoSAI quotes. Valid quotation text alone does not establish support for the attached claim.

## Scope, method and verdict

Reviewed the static prose, all 14 cards, the framework mapping, general placements, Microsoft cards and placements, product rows, first actions, labels and evidence declarations. Retrieved the external source set again into a fresh cache on 9 November 2026. Reviewed documentation as documentation; vendor claims are not measurements of enforcement. Research is attributed to its authors; CVE records are advisories, not independently verified victim incidents.

MECE applies to individual control failures within the 10 OWASP and 34 CoSAI entries, not to entire attacks or to the overlapping source taxonomies. The classification-boundaries section defines a single home and explicit exclusions for each failure. Attack chains can contain different failures. Broad entries #24 and #27 have related-control references instead of implying their entire scope is exclusive to their assigned home. Outside-scope findings remain unclassified. These classification decisions are interpretation by AI [inference], not a claim made by either framework.

## Final corrections and evidence

| Content reviewed | Verdict on 9 November 2026 | Evidence / reason |
| --- | --- | --- |
| Card labels and 44 framework entry homes | Corrected and checked | OWASP project page and CoSAI numbered threat list; M01 home is #6, M02 homes are #5, #25, #32. M13 owns tool definition poisoning. Exact ID coverage and distinct OWASP homes checked. |
| Boundaries for all 14 cards | Interpretation by AI [inference] | Distinguishes provenance, execution, model instructions, tool definitions, credentials, privileges, access checks, oversight, network reach, transport integrity, data isolation, resource limits, admission and visibility. Each definition names adjacent exclusions. |
| Claims that OWASP does not cover oversight, costs or transport | Removed | An absent category name does not establish absent coverage. The page now states its own classification choice. |
| Copilot Studio authentication, query keys, SSE and DLP | Citation attribution corrected; verified against source | Restored four quotations from the Copilot Studio add-server and DLP pages, now studio1 to studio4. cs1 to cs34 belong only to CoSAI. |
| Microsoft permission breadth | Supported documentation summary | Azure MCP Server security asks users to review their signed-in identity's access. M06 now holds this fact. |
| Microsoft approval controls | Supported documentation summary | Visual Studio tool confirmation and auto-confirm documentation now have their home in M09. Removed the false claim that no Microsoft source had been reviewed for M09. |
| Windows isolation | Supported documentation summary | Windows on-device registry prerelease documentation. Moved to M03, with preview qualification retained. |
| VS Code tool approval and server sampling risk links | Corrected interpretation by AI [inference] | Approval links to M09; model exposure and background requests link to M06/M11, not audit visibility. |
| VS Code discovery and configuration destinations | Updated from current documentation | Add MCP servers now documents Customizations / Marketplace as the default browse route, Copilot Global configuration, experimental guided workspace-root setup, and compatibility destinations labelled deprecated in that flow. Removed obsolete general gallery-preview wording. Routes explicitly non-exhaustive. |
| Remaining VS Code rows | Supported with harness and platform limits | Manage MCP servers, MCP configuration, AI security, enterprise policies, managed AI settings, telemetry and sandboxing pages freshly retrieved. No assumption that editor policies cover independently discovered runtime servers. |
| General client restrictions, command identity and token guidance | Supported with stated exceptions | Claude managed MCP, Codex managed configuration, MCP security best practices, transports and tools. Command matching does not validate executable contents. Narrow scopes are separate from token lifecycle. |
| Bearer-token explanation | Qualified | RFC 6750: validity, scope, expiry and revocation constrain reuse. |
| Mitiga and Invariant research, two Azure CVEs | Attributed source reports | Existing prerequisite, client scope, persistence and incident qualifications retained. No exploit reproduced. |
| M10 to M12 Microsoft coverage | Explicitly unassessed | General framework guidance remains visible; no new product capability is inferred from it. |
| First actions, findings, diagram placements and friction | Interpretation by AI [inference] | Recommendations and representative scenarios, not measured prevalence, guarantees or vendor endorsements. Footer defines every [inference] marker as interpretation by AI. |
| Status controls and section roles | Artifact definitions | Browser status is self-reported; OK requires the reader's own evidence. No evidence is stored in the tracker. Map, matrix and mapping are related views, not additional risks. |

Primary source URLs and exact quotations remain in the page data and source register below. The online checker compared all 135 quotations with freshly retrieved source text, including their CoSAI PDF pages. It validates the exact 10/34 ID sets, distinct OWASP homes, static card labels, quote namespaces and 98 distinct Microsoft-view presentation strings against the recorded verdicts. Two quotations, `cxcmd` and `studio3`, matched after whitespace normalization. A passing check is evidence consistency, not proof of product enforcement.

## Evidence moved from the reader-facing tab

The separate Evidence and Sources tabs have been removed, and the Risks tab is hidden from navigation at the owner's request. Risk details remain available from map markers and direct links. This file is the authoritative home for evidence, source register, statement inventory, verdicts and review limits. The former `#evidence-status` and `#sources-2` fragments are retained as aliases into Risks.

## Validation and limits

- Earlier browser checks covered 1440px and 375px, light and dark, both scopes, and five tabs. They predate removal of the Evidence and Sources tabs and hiding Risks from navigation. The current page has three tab panels and two visible navigation tabs. A fresh browser check could not be completed because the browser would not open the local workspace page.
- Framework mapping: All = 14 risks / 44 entries, OWASP = 10 / 10, CoSAI = 14 / 34 in both scopes. The static link-routing code opens Risks for its deep links and reveals a filtered-out risk; these behaviors were not rechecked in a browser after the navigation change.
- Section anchor and quote/label checks pass. Index entry and footer already carry 9 November 2026; the description remains aligned with the 10/14 risk views.
- No managed-product configuration, exploit reproduction, end-to-end OAuth test or per-marker manual mouse audit. No claim of exhaustive coverage outside the cited frameworks.
- Reviewed HTML SHA-256: `4aaa95e601679274c7c170e43a42911cbdc1f54ae55237b81631aac2950d8c95`.

## Historical audits below (superseded where wording differs)

Belongs to [MCP-Risk-Map.html](MCP-Risk-Map.html).

# Framework selector and CoSAI review: 9 November 2026

Scope: the new Risk list buttons (All, OWASP MCP Top 10, CoSAI), the four new risks M09 to M12, every placement the CoSAI paper touches, and the placements found wrong in the earlier review. Method: read the CoSAI PDF (27 pages, 34 threats in twelve categories), compared each threat with the twelve risks, tied every added sentence to a quote, and ran `scripts/check-mcp-risk-map.py`. The check script matched 127 quotes, including every CoSAI quote on the PDF page it cites, and matched all 10 OWASP names and all 34 CoSAI names to their sources.

## Placement corrections

- **M05, token reuse:** Mitiga's reuse of the captured Atlassian token sat on the local HTTP server box. It is a call to the remote Atlassian MCP server, so it moved to Remote MCP servers. A separate M05 row now covers the localhost proxy (quote `mitlocal`).
- **M06, confused deputy:** the OAuth proxy rule sat on SaaS and Azure APIs. The rule is about an MCP proxy server, so it was merged into the Remote MCP servers row, next to the token-audience rule.
- **M07, self-reference:** the AI host row repeated a sentence about itself. It now says only what the quote says.
- **Header counts:** "top 10" wording was removed. The page no longer claims the ten OWASP names are the whole list.

## Mapping (updated 9 November 2026, MECE pass)

Each OWASP entry and each CoSAI threat has one home risk, and each OWASP entry has a different home, so the OWASP view shows exactly ten risks. The assignment is interpretation by AI `[inference]`. The page has the full table under Risks.

- OWASP: MCP01 M05, MCP02 M06, MCP03 M13, MCP04 M02, MCP05 M03, MCP06 M04, MCP07 M14, MCP08 M08, MCP09 M01, MCP10 M10.
- CoSAI adds four risks of its own: M07 (network reach), M09 (approval and over-trust), M11 (cost), M12 (transport). CoSAI #10 (multitenancy) is not a separate risk: it is the same subject as OWASP MCP10 and sits under M10.
- Partial fits, labelled on the page: OWASP MCP03 also names tool outputs, which the page keeps under M04; OWASP MCP05 also touches M04; CoSAI #28 is about stdio streams (home M12, also M03).
- Before this pass, M02 held MCP03 and MCP04, M06 held MCP02 and MCP07, and M08 held MCP08 and MCP10. They were split (new M13 and M14) so no risk merges two OWASP entries.

## Text added or changed in the MECE pass (9 November 2026)

| Where | Statement | Source | Verdict |
|---|---|---|---|
| M02 | A tampered package, a bad update or a look-alike name brings malicious code in. | OWASP MCP04 name; CoSAI #5, #25, #32 (quotes on the card) | SUPPORTED, wording is interpretation by AI |
| M03 | OWASP command injection definition (quote `owcmd`) | OWASP MCP05 page | VERIFIED by the checker |
| M13 | OWASP tool poisoning definition (`ow2d`), CoSAI #2 and #3, specification: clients MUST consider tool annotations untrusted (`spt3`) | OWASP, CoSAI PDF, MCP Tools page | VERIFIED by the checker |
| M13 | The line between M13 (description and schema) and M04 (outputs) | none | `[inference]`, interpretation by AI |
| M14 | OWASP MCP07 name (`ow7`), CoSAI #1, #8, #18, specification token passthrough and confused deputy (moved from M06) | OWASP, CoSAI PDF, MCP security best practices | VERIFIED by the checker |
| M06, M08, M10 | Retitled to one subject each; check lists reworded. New checks without a source are labelled `[inference]`. | as before | SUPPORTED |
| Microsoft view | M13 takes the tool-change quote and check from M02; M14 takes the API Management and OAuth items from M06; M06 says not assessed | Microsoft Learn quotes unchanged | VERIFIED by the checker |

Not tested: no product setting or exploit was run. Saved statuses for M02, M06, M08 and M10 may now describe a narrower card than the reader had in mind; no migration was done.

## What was verified and what was not

- Each added CoSAI and specification sentence is tied to an exact quote with a link (PDF page or text fragment). The spec quotes sit in the Tools page's "Security Considerations" lists (Servers MUST: rate limit tool invocations; human in the loop SHOULD be present).
- The Microsoft view does not assess M10 to M12 and says "Not assessed in this view".
- CoSAI status: the paper says "Status: Draft" (PDF page 2) and also says the CoSAI Project Governing Board approved it on 8 January 2026 (page 4). The page reports both.
- CoSAI numbering quirks, not resolved by the paper: threat #4 cites "Prompt Injection (#12)" while the list numbers it #11; the category table (pages 8 and 9) names #8 "Confused Deputy (OAuth Proxy)" under one category and "Privilege Escalation" under another, while the list names #8 "Privilege Escalation via Authentication and Authorization Bypass". The page follows the list.
- Not tested: no CoSAI threat was reproduced. Quote matching shows the text is in the PDF, not that the paper's claims are right.

# Complete statement review: 9 November 2026

This review supersedes the 5 and 8 November reviews below. Both views, all five tabs, the shared glossary and VS Code table, all risk cards, both sets of diagram popovers, start recommendations, evidence descriptions, source descriptions and status/export wording were reviewed. Documentation claims describe the documented behavior; they are not product enforcement tests.

## Corrections and verdicts

- **GitHub lists:** corrected missing built-in-default-server exemption. Repository custom agent profiles remain excluded. Deny precedence is limited to servers subject to evaluation.
- **Visual Studio trust:** corrected unconditional prompting. The source documents an initial automatic baseline, built-in, RegistryOnly and Always Trust exceptions, and a switch to disable change prompts. Tool-list resets require a server notification, not detection of arbitrary changes to executable code.
- **VS Code:** separated editor per-server sandboxing from Copilot harness sandboxing; labelled Windows 11 harness support Experimental. Added the independent CLI-configuration discovery path, scoped editor policy claims, and included Assisted permissions in the auto-approval policy description.
- **Windows registry:** restricted the isolation claim to ODR-managed servers, not all programs on Windows. Prerelease labels retained.
- **Research evidence:** Invariant's demonstrated client was Claude Desktop with GitHub MCP. Removed the implication of a Microsoft Copilot client test and the broad claim that no Microsoft demonstration was found. Mitiga is evidence for the cited Claude Code chain only. CVEs are vendor records, not evidence here of observed victims.
- **Definitions:** clarified the OAuth confused-deputy scenario, the MCP client's role in SSRF, and that prompt injections can be visible.
- **Diagram evidence:** added quotations and passage links for all 28 general-view markers. Simplified marker wording to what its evidence supports. The detailed controls retain their authoritative home in the risk cards.
- **Review dates:** all current review dates now read 9 November 2026. Publication dates and historical reviews are retained. Index entry 03 and footer updated in the same change.
- **Evidence checker:** now checks general-view diagram quotations as well as Microsoft quotations. Earlier source mappings such as SELF for token scopes or CC for VS Code telemetry are superseded by this review.

## Evidence and review limits

All external sources in the page were retrieved on 9 November 2026. Source quotation matching alone is not semantic verification: the surrounding sections were also reviewed for scope, exceptions and prerequisites. All retained empirical claims are supported by the listed primary documentation or attributed research. Advice, risk grouping, placement, friction ratings, recommended controls and status meanings are editorial choices, not experimentally verified facts. Labels and interface instructions were checked against the page.

No exploit, OAuth flow, installed client, managed policy, server isolation or CVE remediation was exercised. This review verifies published documentation and research claims, not universal implementation behavior or absence of other incidents. Preview and experimental features remain explicitly identified. Sources can change after this review.

## Section responsibilities

The map explains the reference scenario and gives source-backed placement summaries. Risks own detailed controls and prerequisites; markers cross-reference them. The VS Code table owns harness-specific differences. The other Microsoft table summarizes the named products only. Evidence describes verification limits; Sources identifies primary documents. The eight editorial risk groups overlap in attack chains and are not asserted to exhaust every MCP threat.

## Source register

Keys ARCH, TOOLS, STDIO, HTTP, SEC, VER, OWASP, CC, CODEX, MITIGA, VADD, VMAN, VCONF, VSEC, VPOL, VMGMT, VOTEL, OAUTH and BEARER refer to the primary-source URLs in the historical register below, freshly retrieved for this review. SELF means the page's code, interface, declared scenario or editorial choice. VSANDBOX is [VS Code Copilot agent sandboxing](https://code.visualstudio.com/docs/agents/run/agent-sandboxing), including Experimental Windows support. Lowercase keys below identify the quotation sources in the page.

- **odr**: [MCP on Windows: Windows On-device Agent Registry](https://learn.microsoft.com/en-us/windows/ai/mcp/overview), retrieved 10 November 2026.
- **vs**: [Visual Studio: use MCP servers](https://learn.microsoft.com/en-us/visualstudio/ide/mcp-servers), retrieved 9 November 2026.
- **ghal**: [GitHub: configure an enterprise MCP allowlist](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist), retrieved 10 November 2026.
- **ghreg**: [GitHub: configure an MCP registry](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-mcp-registry), retrieved 9 November 2026.
- **ghenf**: [GitHub: MCP private registry enforcement](https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement), retrieved 9 November 2026.
- **csadd**: [Copilot Studio: add an existing MCP server](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent), retrieved 9 November 2026.
- **csdlp**: [Copilot Studio: data loss prevention](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention), retrieved 9 November 2026.
- **gsa**: [Entra Global Secure Access: MCP firewall](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall), retrieved 9 November 2026.
- **gsalog**: [Entra Global Secure Access: MCP logging](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-model-context-protocol-logging), retrieved 9 November 2026.
- **apim**: [Azure API Management: secure MCP servers](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers), retrieved 9 November 2026.
- **a365gw**: [Agent 365: tools gateway](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway), retrieved 9 November 2026.
- **a365byo**: [Agent 365: bring your own MCP server](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server), retrieved 9 November 2026.
- **azmcp**: [Azure MCP Server: security](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/security), retrieved 9 November 2026.
- **cve26118**: [CVE-2026-26118 (Azure MCP Server)](https://www.cve.org/CVERecord?id=CVE-2026-26118), retrieved 9 November 2026.
- **cve32211**: [CVE-2026-32211 (Azure MCP Server)](https://www.cve.org/CVERecord?id=CVE-2026-32211), retrieved 9 November 2026.
- **inv**: [Invariant Labs: GitHub MCP exploited](https://invariantlabs.ai/blog/mcp-github-vulnerability), retrieved 9 November 2026.
- **vscm**: [VS Code: manage MCP servers](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers), retrieved 9 November 2026.
- **vspol**: [Centrally manage VS Code settings with policies](https://code.visualstudio.com/docs/enterprise/policies), retrieved 10 November 2026.
- **vstel**: [VS Code: enterprise telemetry](https://code.visualstudio.com/docs/enterprise/telemetry), retrieved 9 November 2026.
- **sphttp**: [MCP specification: transports (Streamable HTTP)](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http), retrieved 9 November 2026.
- **spsec**: [MCP security best practices (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices), retrieved 9 November 2026.
- **spver**: [MCP versioning](https://modelcontextprotocol.io/specification/versioning), retrieved 9 November 2026.
- **owasp**: [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/), retrieved 9 November 2026.
- **cosai**: [CoSAI: Model Context Protocol (MCP) Security](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf), Workstream 4, 27 pages, retrieved 9 November 2026. Quotes are matched on the PDF page they cite.
- **sptools**: [MCP specification: tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), retrieved 9 November 2026.
- **mit**: [Mitiga: MCP token theft in Claude Code](https://www.mitiga.io/blog/claude-code-mcp-token-theft-mitm), retrieved 9 November 2026.
- **cc**: [Claude Code: managed MCP](https://code.claude.com/docs/en/managed-mcp), retrieved 9 November 2026.
- **codex**: [Codex managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration), retrieved 9 November 2026.
- **vai**: [Manage AI settings in enterprise environments](https://code.visualstudio.com/docs/enterprise/manage-ai-settings), retrieved 14 November 2026.
- **vconf**: [VS Code: MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration), retrieved 9 November 2026.

## Historical statement inventory (see final audit above)

Each row preserves a complete prose unit so its qualifications remain attached. Source text itself is checked through the quotation inventory; labels, recommendations and review declarations are not recast as empirical claims.

| Location | Current text | Evidence | Verdict |
| --- | --- | --- | --- |
| intro  | Risk map · MCP servers and AI agents | SELF | LABEL / REVIEW SCOPE |
| intro  | Risk map · MCP servers and AI agents · Microsoft ecosystem | SELF | LABEL / REVIEW SCOPE |
| intro  | Where the main risks sit when developers connect AI agents to MCP servers, what to check for each, and where to start. The detail is kept low on purpose. Exceptions exist. | SELF | LABEL / REVIEW SCOPE |
| intro  | Where the main risks sit when developers connect AI agents to MCP servers through Microsoft products: VS Code, Visual Studio, GitHub Copilot, Copilot Studio, Windows, Azure and Microsoft Entra. Third-party servers used inside these clients still apply. The detail is kept low on purpose. Exceptions exist. | SELF | LABEL / REVIEW SCOPE |
| p-map  | (Removed 9 Nov 2026 at the owner's request.) The sections "How MCP works", "In short" and "Words used on this page" (host/client/server basics, the In short list, and the ten word definitions from Token to Egress proxy). | n/a | REMOVED |
| p-map  | (Removed 9 Nov 2026 at the owner's request.) Was: "From where servers and content come from ... Risk list buttons above show the OWASP MCP Top 10 risks, the CoSAI risks or all of them." | n/a | REMOVED |
| p-map  | (Removed 9 Nov 2026 at the owner's request.) Was: "The diagram is wide. Drag sideways in it, or use the table below." | n/a | REMOVED |
| p-map  | The same placement as the diagram. (The sentence "Select a risk to show it in the diagram." was removed 9 Nov 2026.) | SELF | REVIEWED |
| p-map  | Risk1 · Sources2 · Workstation3 · Outbound4 · Governance | ARCH, TOOLS, STDIO, HTTP, SEC, OAUTH, BEARER; SELF for map instructions | REVIEWED / labelled judgement |
| p-map  | (Removed 9 Nov 2026 at the owner's request, with its heading "Before you use the map".) Was: "This is a reference layout, not your organisation's setup ... Draw your own variant and move the markers." | n/a | REMOVED |
| p-map  | (Removed 9 Nov 2026 at the owner's request.) Was: "The placement of risks is interpretation by AI based on the sources. [inference]" The same judgement is still stated for the mapping table and the risk grouping. | n/a | REMOVED |
| p-risks  | Grouped from the OWASP MCP Top 10 and the specification's security guidance. The order and the grouping are interpretation by AI. [inference] OWASP's list is in beta and may change. | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | OWASP MCP Top 10: in beta (phase 3). IDs and names can change. | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | Specification versions: the Origin, localhost and security rules were checked against version 2026-07-28, the current one on 9 November 2026. They can change. | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | Claude Code: reading the allowManagedMcpServersOnly lock and the allowlist across managed sources needs version 2.1.273 or later. | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | Mitiga: Mitiga reports that Anthropic told it the behaviour is out of scope and by design. This page does not take a side. | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | One suggested first control per risk. These are recommendations, and the friction is an AI estimate. [inference] None of them needs a preview feature. | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | RiskFirst controlFriction | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks  | OK: in place and tested on a named product and operating system, with evidence and a date recorded elsewhere; the tracker stores status values in this browser, with no evidence attachments. Partial: covers some products, platforms or users. Missing: not in place. Unknown: looked at but not confirmed. Not assessed: nobody has looked yet. Definitions are interpretation by AI. [inference] | OWASP, VER, CC, MITIGA; SELF for status definitions | REVIEWED / recommendation or label |
| p-risks M01 | OWASP MCP09 Shadow MCP Servers | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | In plain words: Without enforced restrictions, users can configure unapproved servers. An allowlist limits which servers can load within its documented scope. | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | By default in Claude Code anyone can connect any MCP server. Anthropic reviews connectors before listing them in its Directory, but does not security-audit or manage any MCP server. So each developer decides what the agent can reach, unless policy limits it. | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | Is there an approved list of servers, and is it enforced? | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | Does the list cover both remote servers and local ones? | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | Is a server's name used as the control? Claude Code's documentation says a serverName entry, in either list, is not a security control, because the name is only the label a user assigns. | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | Claude Code: use managed allowedMcpServers with allowManagedMcpServersOnly: true. For servers subject to the allowlist, URL entries require remote URL matches, and command entries require stdio command matches. Matching deny rules take precedence. | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | managed-mcp.json restricts user-added servers, but an empty mcpServers does not disable every server: managed-settings servers, in-process SDK servers and explicitly permitted connectors or built-ins can still load. SDK servers skip these checks; some managed and built-in servers skip the allowlist. Review the vendor's exceptions for your session type. | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | Codex: configure server identities under [mcp_servers.<name>] in managed requirements.toml. VS Code: use ChatAllowedMcpServers; review the selected harness and policy coverage. | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M01 | Typical findingsUnrestricted server configuration, required servers missing from the allowlist, user-assigned names used as identity checks. [inference] | CC, CODEX, VPOL, VMGMT | REVIEWED / recommendation or label |
| p-risks M02 | OWASP MCP04 Software Supply Chain Attacks and Dependency Tampering · MCP03 Tool Poisoning | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | In plain words: A local server is a program someone wrote. If it is malicious, it can act with the launching account's privileges unless isolation restricts it. | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | A local server may be installed from a package or repository, or written locally. Without adequate isolation, malicious server code can execute with the MCP client's privileges. No MCP-specific incident for this risk is cited here. | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | Are local servers allowed by exact command rather than by name? | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | Who wrote each approved server, and how does it update? [inference] | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | Claude Code matches serverCommand exactly but does not compare the env block. Matching a command does not verify the contents of its package or executable. [inference] | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | Codex: the string form of command does not check args, cwd or env; the structured form checks the executable, argument count, order and matching rules. It still ignores cwd, env and env_vars. | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M02 | Typical findingsServers installed from any package, no review of updates. [inference] | SEC, OWASP, CC, CODEX | REVIEWED / recommendation or label |
| p-risks M03 | OWASP MCP05 Command Injection and Execution | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M03 | In plain words: A local server is started by a command. If the client executes a malicious command, attacker code runs within the configured execution environment. | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M03 | The MCP specification lists local server compromise as a risk: a malicious startup command in the client config, or a malicious payload in the server. The results it names are arbitrary code execution, no visibility and data exfiltration. | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M03 | Does your client ask before it runs a server's command, and show the whole command? The specification (2026-07-28) says a client with one-click local setup must. | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M03 | Does your client sandbox local servers? For clients that offer one-click local setup, the specification says they should also run servers in a sandbox with minimal default privileges. | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M03 | Is stdio used where possible? The specification says server authors should use stdio, or restrict HTTP with an auth token or unix sockets. | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M03 | Typical findingsOne-click setup that hides the command, servers started with no sandbox. [inference] | SEC, OWASP | REVIEWED / recommendation or label |
| p-risks M04 | OWASP MCP06 Prompt Injection via Contextual Payloads | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M04 | In plain words: The agent reads text that tools bring back. If that text contains malicious instructions, the agent may follow them. | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M04 | A tool can read pages, tickets or files that someone else wrote. Malicious instructions, visible or hidden, can steer the agent. The Microsoft view cites an Invariant Labs research demonstration; no victim incident is verified here. | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M04 | Which servers read content you do not control (web, tickets, mail, shared files)? [inference] | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M04 | Are untrusted reading tasks separated into sessions without tools that can write, send or run things? [inference] | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M04 | Does a person approve tool calls that change something? [inference] | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M04 | Typical findingsOne agent holding both a reader of outside text and a server that can send or change things. [inference] | OWASP, inv | REVIEWED / recommendation or label |
| p-risks M05 | OWASP MCP01 Token Mismanagement and Secret Exposure | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | In plain words: A bearer token grants access to a service. An attacker who can intercept it may be able to reuse it. | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | Mitiga (May 2026) showed an npm postinstall hook that edits ~/.claude.json and points an MCP server URL at an attacker's localhost proxy. Mitiga shows interception and reuse of an OAuth bearer token with Atlassian. Its article discusses refresh-token persistence but does not separately demonstrate capture of a refresh token. | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | The chain requires local code execution through the npm installation. Mitiga describes a project SessionStart hook that writes the malicious endpoint back, and says rotation helps only after the hook and the configuration rewrite are removed. | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | Do you watch ~/.claude.json and project MCP files for changed server URLs? Mitiga recommends this. | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | Is there a baseline of approved MCP endpoints, with an alert on new local proxies? Mitiga recommends this too. | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | After a suspected case, is the config fixed as well as the tokens rotated? Mitiga says rotating tokens alone is not enough. | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M05 | Typical findingsNo watch on MCP config files, overly long-lived credentials. [inference] | MITIGA, OAUTH, BEARER | REVIEWED / recommendation or label |
| p-risks M06 | OWASP MCP02 Privilege Escalation via Scope Creep · MCP07 Insufficient Authentication and Authorization | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M06 | In plain words: A key that opens many doors does more harm when stolen. An MCP server must reject client tokens intended for a different service. | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M06 | A stolen token with wide scope reaches further than a narrow one. The specification forbids token passthrough: an MCP server must not accept tokens that were not issued for it. It also warns that a proxy server with a static client ID can be abused (confused deputy). | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M06 | Are tokens short-lived and narrow? The specification recommends a progressive, least-privilege scope model. | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M06 | Do servers you or a supplier run refuse tokens not issued for them? | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M06 | Proxy servers with a static client ID: per-client consent, exact redirect_uri match and single-use OAuth state. | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M06 | Typical findingsBroad personal tokens in MCP config, servers that forward whatever token they receive. [inference] | SEC, OAUTH, BEARER, OWASP | REVIEWED / recommendation or label |
| p-risks M07 | MCP specification: transports and security best practices | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M07 | In plain words: A server on your own computer can be reached by other programs, and sometimes by web pages. A server can also send your client to addresses it should not visit. | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M07 | A local HTTP MCP server that skips the Origin check, localhost binding or authentication can be used by web pages through DNS rebinding. The specification also warns that, during OAuth metadata discovery, a malicious server can supply URLs that point at internal addresses, such as 169.254.169.254. | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M07 | Streamable HTTP servers: do they check the Origin header on all incoming connections (must), and, when running locally, bind to 127.0.0.1 rather than 0.0.0.0 (should)? Source: specification 2026-07-28. | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M07 | For OAuth metadata discovery by an MCP client deployed to a server, does it require HTTPS, restrict private and reserved destinations, and recheck redirect targets? The guidance recommends these checks, says which apply depends on the network environment, and allows loopback exceptions for development. Operators should consider an egress proxy. | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M07 | Does the client require HTTPS authorization URLs, allow HTTP only for loopback during local development, reject dangerous schemes such as javascript:, and avoid shell execution when opening URLs? The guidance requires these protections. | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M07 | Typical findingsA server left running on localhost with no token, bound to all interfaces. [inference] | SEC, HTTP | REVIEWED / recommendation or label |
| p-risks M08 | OWASP MCP10 Context Injection and Over-Sharing · MCP08 Lack of Audit and Telemetry | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-risks M08 | In plain words: Without server inventories and suitable logs, it is harder to establish what was shared. [inference] | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-risks M08 | MCP calls send data to the selected server. Local calls can stay on the machine; external disclosure depends on the server, host and model deployment. OWASP separately lists context over-sharing and missing audit telemetry as risks. No MCP-specific incident for these risks is cited here. | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-risks M08 | Is there a list of servers in use, who runs them and what data each receives? [inference] | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-risks M08 | Can you see MCP use? Claude Code usage can be monitored with OpenTelemetry; OTEL_LOG_TOOL_DETAILS=1 is the variable the docs name for tool details. | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-risks M08 | Has someone decided what may be sent to remote servers? [inference] | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-risks M08 | Typical findingsNo inventory, no usage logs, remote servers receiving whole files. [inference] | ARCH, OWASP, CC | REVIEWED / recommendation or label |
| p-vscode  | What the VS Code documentation says about MCP, and which risk each point touches. The general risks still apply. Rows summarize the VS Code docs checked on 9 November 2026, except for the enterprise tool-approval policy checked on 10 November. Nothing here was tested. | SELF | REVIEWED / documentation scope |
| p-vscode  | TopicWhat VS Code doesRisk | SELF | REVIEWED / documentation scope |
| p-vscode  | Ways a server gets addedFrom the MCP server gallery (Preview), MCP: Add Server, your user mcp.json, a repo's .vscode/mcp.json or root .mcp.json, a Dev Container's devcontainer.json, or code --add-mcp.M01 | VADD, VCONF | REVIEWED / documentation scope |
| p-vscode  | Servers found in other appschat.mcp.discovery.enabled picks the sources. GitHub Copilot CLI discovery is on by default. Claude Desktop, Cursor and Windsurf are off by default. Copilot harness sessions independently read CLI configuration; this discovery setting does not control that path.M01 | VCONF | REVIEWED / documentation scope |
| p-vscode  | Workspace TrustServers in .vscode/mcp.json and .mcp.json follow Workspace Trust. Restricted mode stops them from starting. In a trusted workspace they can start with no separate MCP prompt, also after the config changes.M03 | VMAN | REVIEWED / documentation scope |
| p-vscode  | Autostartchat.mcp.autostart (experimental) defaults to newAndOutdated. When you send a chat message, VS Code starts servers that never ran or whose config changed. Setting it to never does not stop Copilot harness sessions from starting their own servers. Disable the server to stop it.M03 | VMAN, VCONF | REVIEWED / documentation scope |
| p-vscode  | Trust and autostart togetherIn a trusted repo, a new or changed server entry can start on your next chat message. [inference] Built from the two rows above. Not tested.M03 | VMAN (inference) | REVIEWED / documentation scope |
| p-vscode  | Sandbox for local serversThe editor per-server sandbox uses sandboxEnabled and access rules for stdio servers on macOS and Linux; its tool calls are auto-approved. The Copilot harness has a separate sandbox, controlled by chat.agent.sandbox.mcpServers. The scopes and approval behavior differ.M03, M09 | VMAN, VCONF, VSANDBOX | REVIEWED / documentation scope |
| p-vscode  | Tool approvalMCP invocations use approval controls; saved grants and sandbox auto-approval can avoid repeated prompts. Allow all permissions and Autopilot mode bypass manual tool approval. Setting ChatToolsAutoApprove to false disables global auto-approval and hides Assisted permissions, Allow all permissions and Autopilot, but does not establish that every invocation prompts in every harness.M04 | VSEC, VPOL, VMGMT | REVIEWED / documentation scope |
| p-vscode  | Logins and secretsVS Code-format input variables can prompt for secrets and store them securely. Servers requiring these inputs are not forwarded to Copilot harness sessions. OAuth is supported for compatible servers. Do not commit tokens, passwords or populated authentication headers.M05, M06 | VCONF, VADD | REVIEWED / documentation scope |
| p-vscode  | Settings SyncIf you select MCP Servers in Settings Sync, your user-profile mcp.json syncs to your other devices. Workspace .mcp.json files do not. [inference] A bad entry on one device could reach the others. Not observed.M05 | VMAN (plus labelled inference) | REVIEWED / documentation scope |
| p-vscode  | What servers can ask of the modelchat.mcp.serverSampling sets which models are exposed to servers for background requests.M08 | VCONF | REVIEWED / documentation scope |
| p-vscode  | Organisation policyChatMCP (chat.mcp.access), ChatAllowedMcpServers, ChatAllowManagedMcpServersOnly, ChatDeniedMcpServers and McpGalleryServiceUrl. For editor-managed servers subject to these policies, an allowlist requires a match and deny rules take precedence. These editor policies do not establish coverage of independently discovered Copilot runtime servers; check the harness-specific management guidance.M01 | VPOL, VMGMT | REVIEWED / documentation scope |
| p-vscode  | Other agents inside VS CodeClaude and Codex harness integrations are disabled while Copilot enterprise-managed settings apply, because those harnesses cannot enforce them. This includes server-, MDM- and file-delivered settings. It is a restriction on harness availability, not on selecting Claude or OpenAI models within Copilot.M01 | VMGMT | REVIEWED / documentation scope |
| p-vscode  | VisibilityMCP: Show Installed Servers lists the servers. Copilot Chat can export traces, metrics and events through OpenTelemetry, which covers tool execution.M08 | VMAN, VOTEL | REVIEWED / documentation scope |
| p-vscode  | Example commandsThe docs' own example runs npx -y @playwright/mcp@latest, an unpinned package. [inference] Pinning a package version reduces changes from resolving @latest; it does not guarantee immutable dependencies or safe code.M02 | VCONF (plus labelled inference) | REVIEWED / documentation scope |
| p-vscode  | What Microsoft and GitHub documentation or CVE records say about MCP outside VS Code, and which risk each row touches. Each row has the exact quote and a link to the source. Checked on 9 November 2026. Nothing here was tested. | SELF | REVIEWED / documentation scope |
| p-vscode  | TopicWhat the source saysRisk | SELF | REVIEWED / documentation scope |
| p-vscode  | VS Code has more than one kind of agent session (local and Copilot harness), and the settings do not always reach both. The rows say where the docs name a difference. Settings and policy names come from the docs; none was run on a managed machine. | SELF | REVIEWED / documentation scope |
| p-evidence  | What was checked, what is interpretation by AI, and what is still open. | SELF | LABEL / REVIEW SCOPE |
| p-sources  | All opened on 9 November 2026, except the Developer-WS page, which is on this site. | SELF | LABEL / REVIEW SCOPE |
| p-sources  | All external sources opened on 9 November 2026. The Developer-WS page sits on this site. | SELF | LABEL / REVIEW SCOPE |
| p-sources  | Marked [inference] is interpretation by AI, not stated in a source. The documented product settings and attack paths were not tested on a real system. | SELF | LABEL / REVIEW SCOPE |
| p-sources  | No setting or command on this page was run on a managed machine. | SELF | LABEL / REVIEW SCOPE |
| p-sources  | Versions and dates change quickly in this area. Check the "Current" box against the sources before you use it in a report. | SELF | LABEL / REVIEW SCOPE |
| p-sources  | Made with AIThis page was written with the help of AI. Its content has not necessarily been fully quality checked by a human. | SELF | LABEL / REVIEW SCOPE |
| START M01 | Claude Code allowManagedMcpServersOnly with an allowlist of both URLs and commands; the Codex and VS Code allowlists, with session-specific exceptions reviewed; friction: Moderate | SELF | RECOMMENDATION / ESTIMATE |
| START M02 | Allow local servers by exact command, not by name; friction: Low | SELF | RECOMMENDATION / ESTIMATE |
| START M03 | Check that each client shows the full command and asks before running it; friction: Low | SELF | RECOMMENDATION / ESTIMATE |
| START M04 | Use separate sessions for untrusted reading, without tools that can write or send; friction: Moderate | SELF | RECOMMENDATION / ESTIMATE |
| START M05 | Alert on changes to ~/.claude.json and project MCP files; friction: Low | SELF | RECOMMENDATION / ESTIMATE |
| START M06 | Short-lived, narrowly scoped tokens per server; friction: Moderate | SELF | RECOMMENDATION / ESTIMATE |
| START M07 | Bind local HTTP servers to 127.0.0.1, check Origin and require a token; friction: Low | SELF | RECOMMENDATION / ESTIMATE |
| START M08 | A list of approved servers, and Claude Code usage export through OpenTelemetry; friction: Low | SELF | RECOMMENDATION / ESTIMATE |
| EVIDENCE Checked against sources | OWASP MCP Top 10 names and IDs (MCP01 to MCP10), read 9 November 2026. The project is in beta (phase 3). | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Checked against sources | MCP specification 2026-07-28 (the current version), Streamable HTTP: Origin validation, localhost binding, authentication. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Checked against sources | MCP security best practices (2026-07-28): confused deputy, token passthrough, SSRF, local server compromise, authorization URL validation, scope minimisation. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Checked against sources | Mitiga research, published 5 May 2026, updated 12 November 2026: endpoint rewriting, bearer-token interception and reuse, prerequisite local code execution, and the vendor response as reported by Mitiga. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Checked against sources | Claude Code managed MCP page: managed-mcp.json, allowedMcpServers and deniedMcpServers, allowManagedMcpServersOnly, URL and command matching, OpenTelemetry. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Checked against sources | Codex managed configuration: mcp_servers allowlist and string versus structured command matching; neither form verifies cwd or environment variables. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Checked against sources | VS Code docs (agent customization, manage MCP servers, MCP configuration reference, AI security, policies, telemetry): the rows on the VS Code tab. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Interpretation by AI | The choice of eight risks, their order and the OWASP mapping. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Interpretation by AI | Where each risk sits on the map. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Interpretation by AI | Statements tagged [inference] (advice questions, not facts), and the friction estimates. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Interpretation by AI | Which VS Code facts are shown, and the risk each is tied to. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | The specification can change. This page was checked against version 2026-07-28, the current one on 9 November 2026. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | The general view cites Mitiga; the Microsoft view adds Invariant Labs and two vendor CVE records. No victim incident was independently verified. That does not mean none exists. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | Mitiga reports that Anthropic told it the issue was out of scope and by design. This page does not take a side. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | Product policy coverage depends on the harness and configuration source. Editor controls do not necessarily cover independently discovered Copilot servers. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | No setting or command on this page was run on a managed machine. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | VS Code has local and Copilot harness sessions. Settings do not always reach both. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| EVIDENCE Still open | Documentation was reviewed, but no exploit or managed-product behavior was reproduced. Mitiga is a research demonstration, not evidence here of an observed victim incident. | Primary sources below; SELF for audit scope | REVIEWED / scope or judgement |
| SOURCES | OWASP MCP Top 10: OWASP. Beta (phase 3). MCP01 to MCP10. | https://owasp.org/www-project-mcp-top-10/ | SOURCE DESCRIPTION |
| SOURCES | MCP specification: transports (Streamable HTTP): Model Context Protocol, version 2026-07-28 (current). Origin validation, localhost binding, authentication. | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-endpoint | SOURCE DESCRIPTION |
| SOURCES | MCP security best practices (2026-07-28): Model Context Protocol. Confused deputy, token passthrough, SSRF, local server compromise, authorization URL validation, scope minimisation. | https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices | SOURCE DESCRIPTION |
| SOURCES | Stealing MCP tokens in Claude Code via ~/.claude.json: Mitiga (5.5.2026, updated 12.11.2026). Attack steps, vendor response and recommendations. | https://www.mitiga.io/blog/claude-code-mcp-token-theft-mitm | SOURCE DESCRIPTION |
| SOURCES | Claude Code: managed MCP: Anthropic. managed-mcp.json, allowlist and denylist matching, allowManagedMcpServersOnly, OpenTelemetry monitoring. | https://code.claude.com/docs/en/managed-mcp | SOURCE DESCRIPTION |
| SOURCES | Codex managed configuration: OpenAI. requirements.toml mcp_servers allowlist and identity forms. | https://learn.chatgpt.com/docs/enterprise/managed-configuration | SOURCE DESCRIPTION |
| SOURCES | VS Code: Add MCP servers: Microsoft. Gallery, adding servers, trust warning. | https://code.visualstudio.com/docs/agent-customization/mcp-servers | SOURCE DESCRIPTION |
| SOURCES | VS Code: Manage MCP servers: Microsoft. Workspace Trust, autostart, sandbox, Settings Sync, Dev Containers. | https://code.visualstudio.com/docs/agents/run/manage-mcp-servers | SOURCE DESCRIPTION |
| SOURCES | VS Code: MCP configuration reference: Microsoft. Settings, discovery sources, sandbox schema. | https://code.visualstudio.com/docs/agents/reference/mcp-configuration | SOURCE DESCRIPTION |
| SOURCES | VS Code: AI security: Microsoft. Tool approval, permission levels, secure credentials store, MCP sandboxing. | https://code.visualstudio.com/docs/copilot/security | SOURCE DESCRIPTION |
| SOURCES | Centrally manage VS Code settings with policies: Microsoft. ChatMCP, ChatAllowedMcpServers, ChatDeniedMcpServers, McpGalleryServiceUrl, ChatToolsAutoApprove. | https://code.visualstudio.com/docs/enterprise/policies | SOURCE DESCRIPTION |
| SOURCES | VS Code: enterprise telemetry: Microsoft. OpenTelemetry export from Copilot Chat. | https://code.visualstudio.com/docs/enterprise/telemetry | SOURCE DESCRIPTION |
| SOURCES | Developer workstation risk map: This site. The wider page this one was cut from; it covers MCP together with VS Code, git and agents. | Developer-WS.html | SOURCE DESCRIPTION |
| SOURCES | MCP specification: stdio: Subprocess launch and standard-stream transport. | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio | SOURCE DESCRIPTION |
| SOURCES | MCP specification: tools: Tool capabilities, invocation and host interaction choices. | https://modelcontextprotocol.io/specification/2026-07-28/server/tools | SOURCE DESCRIPTION |
| SOURCES | MCP versioning: Current protocol revision and compatibility rules. | https://modelcontextprotocol.io/specification/versioning | SOURCE DESCRIPTION |
| SOURCES | OAuth bearer token usage (RFC 6750): Bearer possession and authorized resource access. | https://www.rfc-editor.org/rfc/rfc6750 | SOURCE DESCRIPTION |
| SOURCES | VS Code: manage AI settings: Management layers, precedence and harness coverage. | https://code.visualstudio.com/docs/enterprise/manage-ai-settings | SOURCE DESCRIPTION |
| SOURCES | MCP architecture overview: Hosts, clients, servers and application control of model context. | https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture | SOURCE DESCRIPTION |
| SOURCES | OAuth 2.0 (RFC 6749): Access tokens, service credentials and authorization scopes. | https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3 | SOURCE DESCRIPTION |
| SOURCES | VS Code: Copilot agent sandboxing: Separate Copilot harness sandbox. | https://code.visualstudio.com/docs/agents/run/agent-sandboxing | SOURCE DESCRIPTION |
| general place[0] M01/src | Anthropic says it does not security-audit or manage MCP servers. | cc | REVIEWED; inference where labelled |
| general place[1] M01/cfgin | VS Code documents sharing server definitions in a workspace-root .mcp.json. | vscm | REVIEWED; inference where labelled |
| general place[2] M01/agent | Without administrator restrictions, Claude Code lets users connect their choice of MCP server. | cc | REVIEWED; inference where labelled |
| general place[3] M01/policy | A user-assigned server name does not identify the underlying code or endpoint. Claude Code explicitly says name matching is not a security control. | cc | REVIEWED; inference where labelled |
| general place[4] M02/pkg | OWASP lists software supply chain attacks and dependency tampering as MCP04. | owasp | REVIEWED; inference where labelled |
| general place[5] M02/local | Local servers execute on the same machine as their client. Review and isolate their code. [inference] | spsec | REVIEWED; inference where labelled |
| general place[6] M02/agent | OWASP lists tool poisoning as MCP03. A changed description can change agent behavior. [inference] | owasp | REVIEWED; inference where labelled |
| general place[7] M02/policy | Command matching is only one check: Claude Code ignores env; Codex string-form identity matches only the command. Review executable contents and environment separately. [inference] | cc, codex | REVIEWED; inference where labelled |
| general place[8] M03/cfgin | For one-click local setup, MCP guidance requires showing the full command and explicit approval. | spsec | REVIEWED; inference where labelled |
| general place[9] M03/cfgf | Review startup commands in client configuration as executable code. [inference] | spsec | REVIEWED; inference where labelled |
| general place[10] M03/local | MCP security guidance, in its one-click local server setup mitigation, recommends running server commands in a sandbox with minimal default privileges. | spsec | REVIEWED; inference where labelled |
| general place[11] M03/files | Limit local server access to sensitive files and credentials. [inference] | spsec | REVIEWED; inference where labelled |
| general place[12] M03/agent | MCP security guidance, in its one-click local server setup mitigation, recommends running server commands in a sandbox with minimal default privileges. | spsec | REVIEWED; inference where labelled |
| general place[13] M04/content | Untrusted tool content can carry malicious instructions, visible or hidden. OWASP calls this contextual prompt injection. [inference] | owasp | REVIEWED; inference where labelled |
| general place[14] M05/pkg | Mitiga describes a post-install hook rewriting MCP endpoints to route traffic through attacker infrastructure. | mit | REVIEWED; inference where labelled |
| general place[15] M05/cfgf | Mitiga describes rewriting MCP endpoints in configuration as how its chain routes requests through attacker-controlled infrastructure. | mit | REVIEWED; inference where labelled |
| general place[16] M05/lhttp | Mitiga demonstrates reuse of a captured Atlassian MCP token to access account information and Jira issues. | mit | REVIEWED; inference where labelled |
| general place[17] M05/tok | Mitiga says rotation helps only after the hook and configuration rewrite are removed. | mit | REVIEWED; inference where labelled |
| general place[18] M05/edr | Mitiga recommends endpoint baselines, configuration monitoring and alerts for local proxies or unexpected URL changes. | mit | REVIEWED; inference where labelled |
| general place[19] M06/tok | MCP guidance recommends progressive, least-privilege scopes to reduce token compromise impact. | spsec | REVIEWED; inference where labelled |
| general place[20] M06/mcpr | MCP servers must reject tokens not explicitly issued for them. | spsec | REVIEWED; inference where labelled |
| general place[21] M06/saas | MCP OAuth proxies must implement per-client consent and other protections against confused-deputy attacks. | spsec | REVIEWED; inference where labelled |
| general place[22] M07/lhttp | Streamable HTTP servers must validate Origin and should bind to localhost when running locally. | sphttp | REVIEWED; inference where labelled |
| general place[23] M07/egress | For OAuth metadata discovery by an MCP client deployed to a server, MCP guidance identifies cloud metadata URLs as an SSRF target and says such clients should block private and reserved IP ranges and validate redirect targets the same way, as the network environment requires. CoSAI lists open outbound or inbound network access (#26). | spsec, sp6, sp7, cs26 | REVIEWED; inference where labelled |
| general place[24] M07/agent | MCP clients must avoid shell execution when opening authorization URLs. See M07 for the scheme restrictions. | spsec | REVIEWED; inference where labelled |
| general place[25] M08/agent | OWASP lists context injection and over-sharing as MCP10. | owasp | REVIEWED; inference where labelled |
| general place[26] M08/policy | Maintain an inventory and usable audit logs. [inference] OWASP MCP08 concerns missing audit and telemetry. | owasp | REVIEWED; inference where labelled |
| general place[27] M08/tele | Claude Code documents OTEL_LOG_TOOL_DETAILS=1 for MCP server and tool names in telemetry. | cc | REVIEWED; inference where labelled |
| M01.body[0] | GitHub enterprise allowlists and denylists govern covered Copilot servers. Repository custom agent profiles are excluded, and built-in default servers are always allowed. | ghal | REVIEWED; inference where labelled |
| M01.body[1] | GitHub's registry enforcement is in public preview, and GitHub says it is not the recommended method. It matches on server name or ID, which can be bypassed by editing configuration files. | ghreg, ghenf | REVIEWED; inference where labelled |
| M01.checks[0] | Is there an enterprise allowlist or denylist, and do repository custom agent profiles add servers outside it? | ghal | REVIEWED; inference where labelled |
| M01.checks[1] | Does Visual Studio 2026 follow the same list? Its docs say it respects allow list policies set through GitHub. | vs | REVIEWED; inference where labelled |
| M01.checks[2] | Do not rely on a gateway for this. The Agent 365 tools gateway can block or allow a server, but it is in preview. | a365gw | REVIEWED; inference where labelled |
| M01.how[0] | GitHub: define allowedMcpServers and deniedMcpServers in managed-settings.json. Match by name, URL or command. Built-in default servers bypass these lists; for other covered servers, deny rules take precedence. | ghal | REVIEWED; inference where labelled |
| M01.how[1] | A malformed list is treated as an empty allowlist, which blocks all servers except built-in default servers. | ghal | REVIEWED; inference where labelled |
| M01.how[2] | VS Code: use the policies ChatAllowedMcpServers and ChatDeniedMcpServers. A deny rule wins over an allow rule. | vspol | REVIEWED; inference where labelled |
| M02.body[0] | The Azure MCP Server security page says to prefer the official Microsoft-maintained Azure MCP Server, and not to use a local one with production data or production credentials. | azmcp | REVIEWED; inference where labelled |
| M02.body[1] | A tool definition can change after approval. Visual Studio resets earlier tool acceptances when a server reports that its tool list changed. The Azure page asks for review, pinning and re-approval of tool definitions. | vs, azmcp | REVIEWED; inference where labelled |
| M02.checks[0] | Is each server package pinned to a version in its command? Visual Studio runs the command you specify. | vs | REVIEWED; inference where labelled |
| M02.checks[1] | Are tool changes reviewed before a server is approved again? | azmcp | REVIEWED; inference where labelled |
| M02.how[0] | Visual Studio respects whatever command you specify, so you can pin versions or pass flags as needed. Matching a command does not verify the contents of its package. [inference] | vs | REVIEWED; inference where labelled |
| M03.body[0] | Visual Studio 2026 18.7+ can prompt for changed server configuration or capabilities. Prompts can be disabled and are skipped on first use, for built-in servers, under RegistryOnly policy, or after Always Trust. | vs | REVIEWED; inference where labelled |
| M03.body[1] | The VS Code editor per-server sandbox supports stdio servers on macOS and Linux, not Windows. The separate Copilot harness sandbox has different platform support; see the VS Code table. Microsoft says Azure MCP Server can act with your Azure identity. | vscm, azmcp | REVIEWED; inference where labelled |
| M03.checks[0] | In VS Code, are unfamiliar repositories opened in Restricted mode, which prevents these servers from starting? | vscm | REVIEWED; inference where labelled |
| M03.checks[1] | In Visual Studio 2026, is server trust in use? It needs version 18.7 or later. | vs | REVIEWED; inference where labelled |
| M03.checks[2] | Does a person confirm tool calls, and who may turn on auto-confirm for a session, a solution or all future calls? | vs | REVIEWED; inference where labelled |
| M04.body[0] | Invariant Labs demonstrated prompt injection through a malicious GitHub issue using Claude Desktop and the GitHub MCP server, leaking private repository data. This is third-party research, not a demonstration against Microsoft Copilot clients. | inv | REVIEWED; inference where labelled |
| M04.body[1] | Windows says its on-device agent registry (prerelease) keeps MCP servers in a separate environment by default, with access to approved resources only. | odr | REVIEWED; inference where labelled |
| M04.checks[0] | Does an agent that reads GitHub issues also hold a token for private repositories? [inference] | inv | REVIEWED; inference where labelled |
| M04.checks[1] | Is auto-confirm in Visual Studio allowed for tools that write or send? [inference] | vs | REVIEWED; inference where labelled |
| M05.body[0] | The Mitiga research targets Claude Code, so it is outside this view. This article does not demonstrate the same chain against a Microsoft product. | mit | REVIEWED; inference where labelled |
| M05.body[1] | Visual Studio change prompts have exceptions; see M03. In a trusted VS Code workspace, changed MCP configuration can start without a separate prompt. The experimental VS Code autostart setting defaults to newAndOutdated. | vs, vscm | REVIEWED; inference where labelled |
| M05.body[2] | In the MCP onboarding wizard for Copilot Studio agents powered by the standard harness, an MCP server can use an API key, and the key can be sent as a query parameter in the URL. A key in a URL can leak through logs and history. [inference] | csadd | REVIEWED; inference where labelled |
| M05.checks[0] | Are changes to mcp.json and .mcp.json reviewed like code changes? [inference] | vscm | REVIEWED; inference where labelled |
| M05.checks[1] | Where the server allows it, does Copilot Studio use OAuth 2.0 instead of an API key in the query string? [inference] | csadd | REVIEWED; inference where labelled |
| M05.checks[2] | Is there a baseline of approved MCP endpoints, with an alert when a URL changes? [inference] | SELF | REVIEWED; inference where labelled |
| M06.body[0] | Azure API Management can secure inbound access (client to API Management) and outbound access (API Management to the MCP server). Inbound can use Microsoft Entra ID tokens validated by API Management, for example with the validate-azure-ad-token policy. | apim | REVIEWED; inference where labelled |
| M06.body[1] | Its credential manager can inject OAuth 2.0 tokens for backend requests. Request headers are forwarded to tool calls with certain exclusions, so check which headers reach the backend. [inference] | apim | REVIEWED; inference where labelled |
| M06.body[2] | CVE-2026-32211 is a missing-authentication flaw in Azure MCP Server (CVSS 9.1). The record lists Azure Web Apps. It is a vendor advisory, not evidence here of a victim incident. | cve32211 | REVIEWED; inference where labelled |
| M06.checks[0] | If remote servers sit behind API Management, does inbound access validate Microsoft Entra ID tokens, not only a subscription key? [inference] | apim | REVIEWED; inference where labelled |
| M06.checks[1] | Which request headers reach the backend tool calls? [inference] | apim | REVIEWED; inference where labelled |
| M06.checks[2] | In the MCP onboarding wizard for Copilot Studio agents powered by the standard harness, which authentication type does each server use? | csadd | REVIEWED; inference where labelled |
| M07.body[0] | Entra Global Secure Access has an MCP firewall in preview. It inspects MCP traffic to remote servers and can allow or block by server URL pattern. It needs TLS inspection to enforce MCP policy. | gsa | REVIEWED; inference where labelled |
| M07.body[1] | CVE-2026-26118 is a server-side request forgery flaw in Azure MCP Server (CVSS 8.8). It is a vendor advisory, not evidence here of a victim incident. | cve26118 | REVIEWED; inference where labelled |
| M07.checks[0] | Are local HTTP servers bound to 127.0.0.1, and do they validate the Origin header? | sphttp | REVIEWED; inference where labelled |
| M07.checks[1] | Is the Azure MCP Server updated in line with the vendor advisory for CVE-2026-26118? | cve26118 | REVIEWED; inference where labelled |
| M08.body[0] | Copilot Chat in VS Code can export traces, metrics and events through OpenTelemetry, covering tool execution. Defender advanced hunting shows activity for servers registered through Agent 365 BYO (preview). | vstel, a365byo | REVIEWED; inference where labelled |
| M08.body[1] | Entra MCP logging (preview) can help discover shadow MCP servers, but it captures remote traffic only. Local servers are not visible to it. | gsalog | REVIEWED; inference where labelled |
| M08.body[2] | Windows says users and administrators can log and audit client and server interactions in its on-device agent registry (prerelease). | odr | REVIEWED; inference where labelled |
| M08.checks[0] | Is OpenTelemetry export on in VS Code, and does it reach your SIEM? | vstel | REVIEWED; inference where labelled |
| M08.checks[1] | Are local servers, which Entra logging cannot see, covered by endpoint tooling? [inference] | gsalog | REVIEWED; inference where labelled |
| row[0] Visual Studio trust and tool reset | Visual Studio resets earlier tool acceptances when a server reports a tool-list change. Visual Studio 2026 18.7+ also prompts on server changes, with the exceptions listed in M03. A setting can turn the trust prompt off. | vs | REVIEWED; inference where labelled |
| row[1] Visual Studio tool confirmation | Copilot asks for confirmation before it runs a tool. A tool can be auto-confirmed for the session, the solution or all future calls. | vs | REVIEWED; inference where labelled |
| row[2] Visual Studio configuration discovery | Visual Studio also reads MCP configurations that other development environments set up. | vs | REVIEWED; inference where labelled |
| row[3] GitHub allowlist and registry (registry in preview) | Enterprise lists exclude repository custom agent profiles and always allow built-in default servers. Registry enforcement is in public preview, matches on name or ID, and can be bypassed by editing configuration files. | ghal, ghreg, ghenf | REVIEWED; inference where labelled |
| row[4] Copilot Studio authentication, SSE and DLP | For agents powered by the standard harness, the MCP onboarding wizard lets a server use none, an API key or OAuth 2.0, and an API key can be sent in the URL query. For those agents, Copilot Studio no longer supports SSE for MCP after August 2025. Blocking Power Platform connectors also blocks tools in connected MCP servers. | csadd, csdlp | REVIEWED; inference where labelled |
| row[5] Windows on-device agent registry (prerelease) | Servers run in a separate environment by default. Users and IT admins can control access per agent with Windows Settings and tools such as Intune, and interactions can be logged. | odr | REVIEWED; inference where labelled |
| row[6] Entra MCP firewall and logging (preview) | The firewall can allow or block remote MCP servers by URL pattern and needs TLS inspection. Logging can help discover shadow servers, but it sees remote traffic only. | gsa, gsalog | REVIEWED; inference where labelled |
| row[7] Azure API Management | An MCP server managed in API Management can have inbound and outbound access secured. Inbound can use Microsoft Entra ID tokens. The credential manager can inject OAuth 2.0 tokens for backend requests. Headers are forwarded with certain exclusions. | apim | REVIEWED; inference where labelled |
| row[8] Agent 365 gateway and BYO (preview) | For MCP servers registered with a connected gateway and supported by the integration, a gateway can discover and govern them, and a server can be blocked or allowed. BYO servers can be monitored through Defender advanced hunting. | a365gw, a365byo | REVIEWED; inference where labelled |
| row[9] Azure MCP Server security and CVEs | Microsoft says to prefer the official Azure MCP Server and not to use a local one with production data or credentials. Two CVE records name Azure MCP Server: a server-side request forgery flaw and a missing-authentication flaw. Both are vendor advisories, not evidence here of victim incidents. | azmcp, cve26118, cve32211 | REVIEWED; inference where labelled |
| place[0] M01/src | GitHub's registry feature is in public preview, and GitHub says it is not the recommended way to restrict servers. | ghreg | REVIEWED; inference where labelled |
| place[1] M01/cfgin | Visual Studio also checks for MCP configurations that other development environments set up. | vs | REVIEWED; inference where labelled |
| place[2] M01/agent | In VS Code, servers in .vscode/mcp.json and .mcp.json can start in a trusted workspace without a separate MCP trust prompt. | vscm | REVIEWED; inference where labelled |
| place[3] M01/policy | GitHub enterprise lists exclude repository custom agent profiles and always allow built-in default servers. Visual Studio 2026 documents GitHub allow list policy support; the Visual Studio 2022 version of the page does not; verify coverage in the deployed client. | ghal, vs | REVIEWED; inference where labelled |
| place[4] M01/gw | The Agent 365 tools gateway can block or allow an MCP server (preview). | a365gw | REVIEWED; inference where labelled |
| place[5] M02/pkg | OWASP lists software supply chain attacks and dependency tampering as MCP04. | owasp | REVIEWED; inference where labelled |
| place[6] M02/local | Microsoft says not to use a local Azure MCP Server for production data or production credentials. | azmcp | REVIEWED; inference where labelled |
| place[7] M02/agent | OWASP lists tool poisoning as MCP03. Visual Studio resets earlier tool acceptances when a server reports a tool-list change. | owasp, vs | REVIEWED; inference where labelled |
| place[8] M02/policy | Visual Studio runs the command you specify, so you can pin versions. The Azure page says to prefer the official Microsoft-maintained Azure MCP Server. | vs, azmcp | REVIEWED; inference where labelled |
| place[9] M03/cfgin | Visual Studio 2026 18.7+ can prompt for changed server configuration or capabilities. Prompts can be disabled and are skipped on first use, for built-in servers, under RegistryOnly policy, or after Always Trust. | vs | REVIEWED; inference where labelled |
| place[10] M03/cfgf | In VS Code, a trusted workspace can start servers from .vscode/mcp.json and .mcp.json without a separate prompt, also after configuration changes. | vscm | REVIEWED; inference where labelled |
| place[11] M03/local | The VS Code editor per-server sandbox supports stdio servers on macOS and Linux, not Windows. The Copilot harness sandbox is separate; see the VS Code table. | vscm | REVIEWED; inference where labelled |
| place[12] M03/files | Microsoft says the Azure MCP Server can act with your Azure identity, and asks you to review what your signed-in account can access. | azmcp | REVIEWED; inference where labelled |
| place[13] M03/agent | Visual Studio asks for confirmation before Copilot runs a tool. You can auto-confirm a tool for the session, the solution or all future calls. | vs | REVIEWED; inference where labelled |
| place[14] M04/content | Invariant Labs demonstrated a malicious GitHub issue causing private repository leakage through GitHub MCP in Claude Desktop. Microsoft Copilot clients were not the demonstrated client. | inv | REVIEWED; inference where labelled |
| place[15] M04/agent | Auto-confirm in Visual Studio removes the prompt for that tool. [inference] | vs | REVIEWED; inference where labelled |
| place[16] M04/local | Microsoft describes default isolation for servers in the Windows on-device agent registry (prerelease). This is a claim about that registry, not all MCP servers running on Windows. | odr | REVIEWED; inference where labelled |
| place[17] M05/cfgf | Visual Studio 2026 18.7+ can prompt for changed server configuration or capabilities. Prompts can be disabled and are skipped on first use, for built-in servers, under RegistryOnly policy, or after Always Trust. | vs | REVIEWED; inference where labelled |
| place[18] M05/agent | The experimental VS Code autostart setting defaults to newAndOutdated: it starts servers that have never run or whose configuration has changed. | vscm | REVIEWED; inference where labelled |
| place[19] M05/tok | In the MCP onboarding wizard for Copilot Studio agents powered by the standard harness, an API key can be sent as a query parameter in the URL. A key in a URL can leak through logs and history. [inference] | csadd | REVIEWED; inference where labelled |
| place[20] M06/tok | API Management can inject OAuth 2.0 tokens for backend requests. Headers are forwarded with certain exclusions, so check which ones reach the backend. [inference] | apim | REVIEWED; inference where labelled |
| place[21] M06/mcpr | CVE-2026-32211: missing authentication in Azure MCP Server (CVSS 9.1). The record lists Azure Web Apps. A vendor advisory, not evidence here of a victim incident. | cve32211 | REVIEWED; inference where labelled |
| place[22] M06/saas | In the MCP onboarding wizard for Copilot Studio agents powered by the standard harness, the authentication type can be none, API key or OAuth 2.0. | csadd | REVIEWED; inference where labelled |
| place[23] M06/gw | API Management can secure inbound and outbound access. Inbound can use Microsoft Entra ID tokens validated by API Management, for example with the validate-azure-ad-token policy. | apim | REVIEWED; inference where labelled |
| place[24] M07/lhttp | The MCP specification says servers must validate the Origin header, and should bind to localhost (127.0.0.1) when running locally. | sphttp | REVIEWED; inference where labelled |
| place[25] M07/egress | During OAuth metadata discovery, the MCP specification names URLs that target 169.254.169.254, the cloud metadata address, as a way to exfiltrate cloud credentials. | spsec | REVIEWED; inference where labelled |
| place[26] M07/agent | The MCP specification warns that authorization URLs from malicious servers can lead to cross-site scripting and remote code execution in the client. | spsec | REVIEWED; inference where labelled |
| place[27] M07/mcpr | CVE-2026-26118: server-side request forgery in Azure MCP Server (CVSS 8.8). A vendor advisory, not evidence here of a victim incident. | cve26118 | REVIEWED; inference where labelled |
| place[28] M07/gw | The Entra MCP firewall (preview) can allow or block remote MCP servers by URL pattern. It needs TLS inspection to enforce MCP policy. | gsa | REVIEWED; inference where labelled |
| place[29] M08/agent | OWASP lists context injection and over-sharing as MCP10. | owasp | REVIEWED; inference where labelled |
| place[30] M08/policy | The Windows on-device agent registry (prerelease) says users and administrators can log and audit client and server interactions. | odr | REVIEWED; inference where labelled |
| place[31] M08/tele | Copilot Chat in VS Code can export traces, metrics and events through OpenTelemetry, covering tool execution. Defender advanced hunting shows activity for Agent 365 BYO servers (preview). | vstel, a365byo | REVIEWED; inference where labelled |
| place[32] M08/gw | Entra MCP logging (preview) can help discover shadow MCP servers. It captures remote traffic only. | gsalog | REVIEWED; inference where labelled |
| callout[0] | OWASP MCP Top 10: in beta (phase 3). IDs and names can change. | owasp | REVIEWED; inference where labelled |
| callout[1] | Specification versions: the Origin, localhost and security rules were checked against version 2026-07-28, the current one on 9 November 2026. They can change. | spver | REVIEWED; inference where labelled |
| callout[2] | Preview: Microsoft or GitHub describe these as preview or prerelease: the Windows on-device agent registry, the Entra MCP firewall and logging, the Agent 365 tools gateway and BYO servers, and GitHub registry enforcement. They can change. | odr, gsa, gsalog, a365gw, a365byo, ghreg | REVIEWED; inference where labelled |
| callout[3] | Visual Studio: MCP server trust needs Visual Studio 2026 version 18.7 or later. | vs | REVIEWED; inference where labelled |
| callout[4] | Mitiga: the research targets Claude Code, which is outside this view. This article does not demonstrate the same chain against a Microsoft product. | mit | REVIEWED; inference where labelled |

## Validation

- Retrieved 36 distinct external primary-source URLs on 9 November 2026; no retrieval failures. This includes the separately added Copilot sandbox documentation.
- Quote and label check: 92 quotes, 108 reviewed presentation texts, zero problems. Whitespace normalization was needed for cs3 and cxcmd.
- Reviewed 288 current prose units in the inventory above, plus quoted evidence, interface labels, diagram labels and generated status/export text.
- Browser: both views, all five tabs, 1440px and 375px, light and dark themes (40 combinations). No page-wide horizontal overflow, JavaScript exceptions or console errors. Desktop and narrow screenshots visually inspected.
- All 61 risk markers opened with quotations and source links. CVE links intentionally point to records without text fragments. Shared scope links and independent saved statuses survived reload in both views.
- Inline JavaScript syntax passed. HTML ids are unique and unchanged; local links resolve. The Made with AI wording remains unchanged. No build system exists for this standalone HTML page.
- Product controls and attack reproduction remain untested, as stated above.

Reviewed page SHA-256: `42f4956428b12fbed1fae2f0f2bf70d052c96b709414af9f3417e9d4f5331b7b`.

## Superseded reviews and maintained label-check inventory

The following dated reviews are historical. Their statement wording and source mappings must not override the current inventory above. The final reviewed-presentation-text block is maintained for the current automated label check.

# Statement review: 5 November 2026

This review supersedes the 2 November ledger retained below. All listed external primary sources were opened on 5 November 2026. The page was read in full, including static prose, glossary, VS Code rows, and JavaScript-generated popovers, first controls, evidence and source descriptions. Each inventory row below records one sentence or a short inseparable source-backed unit. Advice and questions are not empirical findings.

## Findings corrected

- The host is distinct from its MCP clients. Servers need not expose tools. Context inclusion is a host decision.
- Local process privileges depend on the execution account and isolation. Remote servers need not hold upstream tokens. MCP does not force all data off the machine.
- A token is authorization, not universally proof of a human login. Bearer use is limited by validity, permissions and service checks.
- Empty Claude Code managed MCP configuration is not a universal shutdown. SDK, built-in, managed and connector exceptions are documented. Deny precedence is scoped to servers that undergo those checks.
- A URL-only Claude allowlist does not permit arbitrary stdio commands: unmatched stdio entries are blocked. Command identity does not prove code integrity.
- Structured Codex command matching checks argument count and order, but not cwd or environment variables.
- Mitiga demonstrates bearer-token interception/reuse. Separate refresh-token capture is not demonstrated in the article. Its vendor-response account is attributed, not independently confirmed. The persistent hook must be removed during remediation.
- Authorization HTTP is limited to development loopback. SSRF checks cover OAuth discovery and redirects; server-side client egress guidance is scoped accordingly.
- VS Code editor per-server and Copilot harness sandboxes are separate. Windows support exists for the latter on supported systems. Saved approvals and auto-approval mean every tool call need not prompt.
- Secret inputs are configuration-format and harness dependent. Editor policies do not cover every independently discovered Copilot runtime server.
- Package version pinning reduces drift but is not a guarantee of immutable dependencies or safety.

## Evidence limits

No exploit, managed-client setting, OAuth flow, server installation or vendor enforcement was reproduced. Product statements report documentation, not measured behavior. Mitiga is research, not an independently confirmed victim incident. This audit does not claim that other incidents do not exist. Diagram topology, risk grouping, friction ratings, suggested controls and status definitions are editorial judgements. The diagram's named components and arrows are a reference scenario, not an inventory of a real organization.

Source keys below apply to the relevant named sections, not to unrelated statements on those pages. SELF denotes statements about this artifact, its behavior or this review. REVIEWED means checked against the named sources with the qualifiers present in the final page, not proof of universal implementation compliance.

## Primary sources

- **ARCH**: [MCP architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture), opened 9 November 2026.
- **TOOLS**: [MCP tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), opened 9 November 2026.
- **STDIO**: [MCP stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio), opened 9 November 2026.
- **HTTP**: [MCP Streamable HTTP, Security & Endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-endpoint), opened 9 November 2026.
- **SEC**: [MCP Security Best Practices, relevant named subsection](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices), opened 9 November 2026.
- **VER**: [MCP versioning](https://modelcontextprotocol.io/specification/versioning), opened 9 November 2026.
- **OWASP**: [OWASP MCP Top 10, phase 3 and entries MCP01 to MCP10](https://owasp.org/www-project-mcp-top-10/), opened 9 November 2026.
- **CC**: [Claude Code managed MCP, matching / exceptions / monitoring](https://code.claude.com/docs/en/managed-mcp), opened 9 November 2026.
- **CODEX**: [OpenAI managed configuration, Enforce command rules from requirements](https://learn.chatgpt.com/docs/enterprise/managed-configuration), opened 9 November 2026.
- **MITIGA**: [Mitiga research, five-step chain / disclosure / FAQ](https://www.mitiga.io/blog/claude-code-mcp-token-theft-mitm), opened 9 November 2026.
- **VADD**: [VS Code add MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers), opened 9 November 2026.
- **VMAN**: [VS Code manage MCP servers](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers), opened 9 November 2026.
- **VCONF**: [VS Code MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration), opened 9 November 2026.
- **VSEC**: [VS Code AI security, approvals / sandboxing / policy gaps](https://code.visualstudio.com/docs/agents/run/security), opened 9 November 2026.
- **VPOL**: [VS Code device policy reference](https://code.visualstudio.com/docs/enterprise/policies), opened 9 November 2026.
- **VMGMT**: [VS Code manage AI settings, harness availability and coverage](https://code.visualstudio.com/docs/enterprise/manage-ai-settings), opened 9 November 2026.
- **VOTEL**: [VS Code enterprise telemetry, OpenTelemetry support](https://code.visualstudio.com/docs/enterprise/telemetry), opened 9 November 2026.
- **OAUTH**: [RFC 6749, sections 1.4, 3.3, 4.4](https://www.rfc-editor.org/rfc/rfc6749.html), opened 9 November 2026.
- **BEARER**: [RFC 6750, bearer token usage](https://www.rfc-editor.org/rfc/rfc6750), opened 9 November 2026.
- **SELF**: [Page source and review scope](MCP-Risk-Map.html), opened 9 November 2026.

## Complete statement inventory

| # | Location | Final statement | Evidence | Verdict |
| --- | --- | --- | --- | --- |
| 1 | intro , line 271 | Risk map · MCP servers and AI agents | ARCH, SEC | REVIEWED |
| 2 | intro , line 273 | Where the main risks sit when developers connect AI agents to MCP servers, what to check for each, and where to start. | ARCH, SEC | REVIEWED |
| 3 | intro , line 273 | The detail is kept low on purpose. | SELF | REVIEWED |
| 4 | intro , line 273 | Exceptions exist. | SELF | REVIEWED |
| 5 | p-map , line 295 | The host is the AI application. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 6 | p-map , line 295 | Its MCP clients connect to servers. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 7 | p-map , line 295 | Servers can offer tools for the agent to call; a server need not offer tools. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 8 | p-map , line 296 | A local server is a program on your computer. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 9 | p-map , line 296 | With the stdio transport the client starts it and talks to it over its standard streams. | ARCH, SEC, STDIO | REMOVED 9 Nov 2026 |
| 10 | p-map , line 296 | A server can also run behind an HTTP address, on your computer or elsewhere. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 11 | p-map , line 297 | The client sends tool arguments to a server and receives results. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 12 | p-map , line 297 | The host decides how to use those results, including whether to include them in the model's context. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 13 | p-map , line 303 | An MCP server can offer tools. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 14 | p-map , line 303 | An unrestricted local server can act with the launching account's privileges. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 15 | p-map , line 303 | A remote server receives the data sent to it; authentication and token storage depend on the deployment. | ARCH, BEARER, OAUTH, SEC | REMOVED 9 Nov 2026 |
| 16 | p-map , line 304 | The main questions are: which servers are allowed, what can each one reach, and who would notice if one changed? [inference] | ARCH, SEC | REMOVED 9 Nov 2026 |
| 17 | p-map , line 305 | Only one MCP-specific research demonstration is cited here (Mitiga, May 2026). | MITIGA | REMOVED 9 Nov 2026 |
| 18 | p-map , line 305 | The other risks come from OWASP categories or specification warnings, and no incident is cited for them. | OWASP | REMOVED 9 Nov 2026 |
| 19 | p-map , line 311 | An access token authorizes access to a service. | BEARER, OAUTH, SEC | REMOVED 9 Nov 2026 |
| 20 | p-map , line 311 | A valid bearer token can be used by whoever holds it, within its permissions and other service checks. | BEARER, OAUTH, SEC | REMOVED 9 Nov 2026 |
| 21 | p-map , line 311 | Tokens do not always represent a human user. | BEARER, OAUTH, SEC | REMOVED 9 Nov 2026 |
| 22 | p-map , line 312 | A named permission requested or granted during authorization. | SELF | REMOVED 9 Nov 2026 |
| 23 | p-map , line 312 | The service must still enforce access checks. | SELF | REMOVED 9 Nov 2026 |
| 24 | p-map , line 313 | A list of permitted servers, enforced within the control's scope and documented exceptions. | ARCH, BEARER, OAUTH, SEC | REMOVED 9 Nov 2026 |
| 25 | p-map , line 314 | An isolation mechanism that restricts access to resources such as files and networks. | SELF | REMOVED 9 Nov 2026 |
| 26 | p-map , line 314 | Its protection depends on its rules and implementation. | SELF | REMOVED 9 Nov 2026 |
| 27 | p-map , line 315 | Malicious instructions in content the agent reads that may steer its behavior. | OWASP, VSEC | REMOVED 9 Nov 2026 |
| 28 | p-map , line 315 | They can be visible or hidden. | SELF | REMOVED 9 Nov 2026 |
| 29 | p-map , line 316 | An attacker changes where a domain resolves, potentially letting a web page reach a local server. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 30 | p-map , line 316 | Streamable HTTP servers must validate Origin; an invalid supplied origin requires HTTP 403. | ARCH, HTTP, SEC | REMOVED 9 Nov 2026 |
| 31 | p-map , line 316 | Local binding and authentication provide additional protection. | SELF | REMOVED 9 Nov 2026 |
| 32 | p-map , line 317 | A proxy server that connects clients to another service can be tricked into giving an attacker a login code without the user agreeing. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 33 | p-map , line 318 | A server accepts a token that was not made for it and passes it on. | ARCH, BEARER, OAUTH, SEC | REMOVED 9 Nov 2026 |
| 34 | p-map , line 318 | The specification forbids this. | SELF | REMOVED 9 Nov 2026 |
| 35 | p-map , line 319 | Tricking a client into requesting addresses it should not, such as internal systems or a cloud metadata address. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 36 | p-map , line 320 | A gate that outbound traffic must pass. | SELF | REMOVED 9 Nov 2026 |
| 37 | p-map , line 320 | It can block internal destinations. | SELF | REMOVED 9 Nov 2026 |
| 38 | p-map , line 326 | From where servers and content come from, through the agent and its servers, to what goes out. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 39 | p-map , line 326 | Each marker shows where a risk enters or must be controlled. | SELF | REMOVED 9 Nov 2026 |
| 40 | p-map , line 326 | M01 to M08 are coloured by the status you set under Risks. | SELF | REMOVED 9 Nov 2026 |
| 41 | p-map , line 337 | Servers, packages, config and content (1) reach the workstation (2), where this example places the agent, local servers and client credentials. | ARCH, SEC | REMOVED 9 Nov 2026 (the Microsoft version too) |
| 42 | p-map , line 337 | Traffic leaves through the egress boundary (3), a control point only where traffic is forced through a proxy or gateway. | SELF | REVIEWED |
| 43 | p-map , line 337 | Governance and monitoring (4) covers every layer. | SELF | REVIEWED |
| 44 | p-map , line 338 | Arrows show selected paths, not every data flow. | SELF | REVIEWED |
| 45 | p-map , line 338 | Select a marker or a box to see its risks. | SELF | REMOVED 9 Nov 2026 |
| 46 | p-map , line 348 | The diagram is wide. | SELF | REVIEWED |
| 47 | p-map , line 348 | Drag sideways in it, or use the table below. | SELF | REMOVED 9 Nov 2026 |
| 48 | p-map , line 352 | The same placement as the diagram. | SELF | REVIEWED |
| 49 | p-map , line 352 | Select a risk to show it in the diagram. | SELF | REMOVED 9 Nov 2026 |
| 50 | p-map , line 356 | Risk1 · Sources2 · Workstation3 · Outbound4 · Governance | SELF | REVIEWED |
| 51 | p-map , line 364 | This is a reference layout, not your organisation's setup. | SELF | REMOVED 9 Nov 2026 |
| 52 | p-map , line 364 | Common differences: only remote servers, only local servers, servers inside dev containers, or an internal gateway in front of all servers. | ARCH, SEC | REMOVED 9 Nov 2026 |
| 53 | p-map , line 364 | Draw your own variant and move the markers. | SELF | REMOVED 9 Nov 2026 |
| 54 | p-map , line 365 | The placement of risks is interpretation by AI based on the sources. [inference] | SELF | REMOVED 9 Nov 2026 |
| 55 | p-risks , line 373 | Grouped from the OWASP MCP Top 10 and the specification's security guidance. | OWASP | JUDGEMENT / CHECK QUESTION |
| 56 | p-risks , line 373 | The order and the grouping are interpretation by AI. [inference] OWASP's list is in beta and may change. | OWASP | JUDGEMENT / CHECK QUESTION |
| 57 | p-risks , line 379 | OWASP MCP Top 10: in beta (phase 3). | OWASP | REVIEWED |
| 58 | p-risks , line 379 | IDs and names can change. | SELF | REVIEWED |
| 59 | p-risks , line 380 | Specification versions: the Origin, localhost and security rules were checked against version 2026-07-28, the current one on 5 November 2026. | ARCH, HTTP, SEC, VER | REVIEWED |
| 60 | p-risks , line 380 | They can change. | SELF | REVIEWED |
| 61 | p-risks , line 381 | Claude Code: reading the allowManagedMcpServersOnly lock and the allowlist across managed sources needs version 2.1.273 or later. | ARCH, CC, SEC | REVIEWED |
| 62 | p-risks , line 382 | Mitiga: Mitiga reports that Anthropic told it the behaviour is out of scope and by design. | BEARER, CC, MITIGA, OAUTH, SEC | REVIEWED |
| 63 | p-risks , line 382 | Mitiga disagrees. | MITIGA | REVIEWED |
| 64 | p-risks , line 382 | This page does not take a side. | SELF | REVIEWED |
| 65 | p-risks , line 388 | One suggested first control per risk. | SELF | JUDGEMENT / CHECK QUESTION |
| 66 | p-risks , line 388 | These are recommendations, and the friction is an AI estimate. [inference] | SELF | JUDGEMENT / CHECK QUESTION |
| 67 | p-risks , line 392 | RiskFirst controlFriction | SELF | REVIEWED |
| 68 | p-risks , line 400 | OK: in place and tested on a named product and operating system, with evidence and a date recorded elsewhere; the tracker stores status values in this browser, with no evidence attachments. | SELF | JUDGEMENT / CHECK QUESTION |
| 69 | p-risks , line 400 | Partial: covers some products, platforms or users. | SELF | JUDGEMENT / CHECK QUESTION |
| 70 | p-risks , line 400 | Missing: not in place. | SELF | JUDGEMENT / CHECK QUESTION |
| 71 | p-risks , line 400 | Unknown: looked at but not confirmed. | SELF | JUDGEMENT / CHECK QUESTION |
| 72 | p-risks , line 400 | Not assessed: nobody has looked yet. | SELF | JUDGEMENT / CHECK QUESTION |
| 73 | p-risks , line 400 | Definitions are interpretation by AI. [inference] | SELF | JUDGEMENT / CHECK QUESTION |
| 74 | p-risks M01, line 424 | OWASP MCP09 Shadow MCP Servers | ARCH, OWASP, SEC | REVIEWED |
| 75 | p-risks M01, line 425 | In plain words: Without enforced restrictions, users can configure unapproved servers. | ARCH, SEC | REVIEWED |
| 76 | p-risks M01, line 425 | An allowlist limits which servers can load within its documented scope. | ARCH, BEARER, OAUTH, SEC | REVIEWED |
| 77 | p-risks M01, line 426 | By default in Claude Code anyone can connect any MCP server. | ARCH, CC, SEC | REVIEWED |
| 78 | p-risks M01, line 426 | Anthropic reviews connectors before listing them in its Directory, but does not security-audit or manage any MCP server. | ARCH, CC, SEC | REVIEWED |
| 79 | p-risks M01, line 426 | So each developer decides what the agent can reach, unless policy limits it. | SELF | REVIEWED |
| 80 | p-risks M01, line 429 | Is there an approved list of servers, and is it enforced? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 81 | p-risks M01, line 430 | Does the list cover both remote servers and local ones? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 82 | p-risks M01, line 431 | Is a server's name used as the control? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 83 | p-risks M01, line 431 | Claude Code's documentation says a serverName entry, in either list, is not a security control, because the name is only the label a user assigns. | CC | REVIEWED |
| 84 | p-risks M01, line 434 | Claude Code: use managed allowedMcpServers with allowManagedMcpServersOnly: true. | ARCH, CC, SEC | REVIEWED |
| 85 | p-risks M01, line 434 | For servers subject to the allowlist, URL entries require remote URL matches, and command entries require stdio command matches. | ARCH, SEC, STDIO | REVIEWED |
| 86 | p-risks M01, line 434 | Matching deny rules take precedence. | SELF | REVIEWED |
| 87 | p-risks M01, line 435 | managed-mcp.json restricts user-added servers, but an empty mcpServers does not disable every server: managed-settings servers, in-process SDK servers and explicitly permitted connectors or built-ins can still load. | ARCH, CC, SEC | REVIEWED |
| 88 | p-risks M01, line 435 | SDK servers skip these checks; some managed and built-in servers skip the allowlist. | ARCH, SEC | REVIEWED |
| 89 | p-risks M01, line 435 | Review the vendor's exceptions for your session type. | SELF | REVIEWED |
| 90 | p-risks M01, line 436 | Codex: configure server identities under [mcp_servers.<name>] in managed requirements.toml. | ARCH, CODEX, SEC | REVIEWED |
| 91 | p-risks M01, line 436 | VS Code: use ChatAllowedMcpServers; review the selected harness and policy coverage. | ARCH, SEC, VCONF | REVIEWED |
| 92 | p-risks M01, line 438 | Typical findingsUnrestricted server configuration, required servers missing from the allowlist, user-assigned names used as identity checks. [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 93 | p-risks M02, line 443 | OWASP MCP04 Software Supply Chain Attacks and Dependency Tampering · MCP03 Tool Poisoning | OWASP, SEC | REVIEWED |
| 94 | p-risks M02, line 444 | In plain words: A local server is a program someone wrote. | ARCH, SEC | REVIEWED |
| 95 | p-risks M02, line 444 | If it is malicious, it can act with the launching account's privileges unless isolation restricts it. | SEC | REVIEWED |
| 96 | p-risks M02, line 445 | A local server may be installed from a package or repository, or written locally. | ARCH, SEC | REVIEWED |
| 97 | p-risks M02, line 445 | Without adequate isolation, malicious server code can execute with the MCP client's privileges. | ARCH, SEC | REVIEWED |
| 98 | p-risks M02, line 445 | No MCP-specific incident for this risk is cited here. | SEC | REVIEWED |
| 99 | p-risks M02, line 448 | Are local servers allowed by exact command rather than by name? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 100 | p-risks M02, line 449 | Who wrote each approved server, and how does it update? [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 101 | p-risks M02, line 451 | Claude Code matches serverCommand exactly but does not compare the env block. | ARCH, CC, SEC | JUDGEMENT / CHECK QUESTION |
| 102 | p-risks M02, line 451 | Matching a command does not verify the contents of its package or executable. [inference] | SEC | JUDGEMENT / CHECK QUESTION |
| 103 | p-risks M02, line 451 | Codex: the string form of command does not check args, cwd or env; the structured form checks the executable, argument count, order and matching rules. | CODEX, SEC | REVIEWED |
| 104 | p-risks M02, line 451 | It still ignores cwd, env and env_vars. | SEC | REVIEWED |
| 105 | p-risks M02, line 452 | Typical findingsServers installed from any package, no review of updates. [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 106 | p-risks M03, line 457 | OWASP MCP05 Command Injection and Execution | OWASP, SEC | REVIEWED |
| 107 | p-risks M03, line 458 | In plain words: A local server is started by a command. | ARCH, SEC | REVIEWED |
| 108 | p-risks M03, line 458 | If the client executes a malicious command, attacker code runs within the configured execution environment. | ARCH, SEC | REVIEWED |
| 109 | p-risks M03, line 459 | The MCP specification lists local server compromise as a risk: a malicious startup command in the client config, or a malicious payload in the server. | ARCH, SEC | REVIEWED |
| 110 | p-risks M03, line 459 | The results it names are arbitrary code execution, no visibility and data exfiltration. | SEC | REVIEWED |
| 111 | p-risks M03, line 462 | Does your client ask before it runs a server's command, and show the whole command? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 112 | p-risks M03, line 462 | The specification (2026-07-28) says a client with one-click local setup must. | ARCH, SEC, VER | REVIEWED |
| 113 | p-risks M03, line 463 | Does your client sandbox local servers? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 114 | p-risks M03, line 463 | The specification says clients should run them with minimal default privileges. | ARCH, SEC | REVIEWED |
| 115 | p-risks M03, line 464 | Is stdio used where possible? | SEC, STDIO | JUDGEMENT / CHECK QUESTION |
| 116 | p-risks M03, line 464 | The specification says server authors should use stdio, or restrict HTTP with an auth token or unix sockets. | ARCH, BEARER, OAUTH, SEC, STDIO | REVIEWED |
| 117 | p-risks M03, line 467 | Typical findingsOne-click setup that hides the command, servers started with no sandbox. [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 118 | p-risks M04, line 472 | OWASP MCP06 Prompt Injection via Contextual Payloads | OWASP, VSEC | REVIEWED |
| 119 | p-risks M04, line 473 | In plain words: The agent reads text that tools bring back. | SELF | REVIEWED |
| 120 | p-risks M04, line 473 | If that text hides instructions, the agent may follow them. | OWASP, VSEC | REVIEWED |
| 121 | p-risks M04, line 474 | A tool can read pages, tickets or files that someone else wrote. | SELF | REVIEWED |
| 122 | p-risks M04, line 474 | Hidden instructions in that text can steer the agent. | OWASP, VSEC | REVIEWED |
| 123 | p-risks M04, line 474 | OWASP lists this as a category; no MCP-specific incident is cited here. | OWASP | REVIEWED |
| 124 | p-risks M04, line 477 | Which servers read content you do not control (web, tickets, mail, shared files)? [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 125 | p-risks M04, line 478 | Are untrusted reading tasks separated into sessions without tools that can write, send or run things? [inference] | SELF | JUDGEMENT / CHECK QUESTION |
| 126 | p-risks M04, line 479 | Does a person approve tool calls that change something? [inference] | SELF | JUDGEMENT / CHECK QUESTION |
| 127 | p-risks M04, line 482 | Typical findingsOne agent holding both a reader of outside text and a server that can send or change things. [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 128 | p-risks M05, line 487 | OWASP MCP01 Token Mismanagement and Secret Exposure | BEARER, OAUTH, OWASP, SEC | REVIEWED |
| 129 | p-risks M05, line 488 | In plain words: A bearer token grants access to a service. | BEARER, OAUTH, SEC | REVIEWED |
| 130 | p-risks M05, line 488 | An attacker who can intercept it may be able to reuse it. | SELF | REVIEWED |
| 131 | p-risks M05, line 489 | Mitiga (May 2026) showed an npm postinstall hook that edits ~/.claude.json and points an MCP server URL at an attacker's localhost proxy. | ARCH, MITIGA, SEC | REVIEWED |
| 132 | p-risks M05, line 489 | Mitiga shows interception and reuse of an OAuth bearer token with Atlassian. | BEARER, MITIGA, OAUTH, SEC | REVIEWED |
| 133 | p-risks M05, line 489 | Its article discusses refresh-token persistence but does not separately demonstrate capture of a refresh token. | BEARER, OAUTH, SEC | REVIEWED |
| 134 | p-risks M05, line 489 | The chain requires local code execution through the npm installation. | SELF | REVIEWED |
| 135 | p-risks M05, line 489 | Mitiga describes a project SessionStart hook that writes the malicious endpoint back, and says rotation helps only after the hook and the configuration rewrite are removed. | MITIGA | REVIEWED |
| 136 | p-risks M05, line 492 | Do you watch ~/.claude.json and project MCP files for changed server URLs? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 137 | p-risks M05, line 492 | Mitiga recommends this. | MITIGA | REVIEWED |
| 138 | p-risks M05, line 493 | Is there a baseline of approved MCP endpoints, with an alert on new local proxies? | SELF | JUDGEMENT / CHECK QUESTION |
| 139 | p-risks M05, line 493 | Mitiga recommends this too. | MITIGA | REVIEWED |
| 140 | p-risks M05, line 494 | After a suspected case, is the config fixed as well as the tokens rotated? | BEARER, OAUTH, SEC | JUDGEMENT / CHECK QUESTION |
| 141 | p-risks M05, line 494 | Mitiga says rotating tokens alone is not enough. | BEARER, MITIGA, OAUTH, SEC | REVIEWED |
| 142 | p-risks M05, line 497 | Typical findingsNo watch on MCP config files, overly long-lived credentials. [inference] | SELF | JUDGEMENT / CHECK QUESTION |
| 143 | p-risks M06, line 502 | OWASP MCP02 Privilege Escalation via Scope Creep · MCP07 Insufficient Authentication and Authorization | BEARER, OAUTH, OWASP, SEC | REVIEWED |
| 144 | p-risks M06, line 503 | In plain words: A key that opens many doors does more harm when stolen. | SEC | REVIEWED |
| 145 | p-risks M06, line 503 | An MCP server must reject client tokens intended for a different service. | ARCH, BEARER, OAUTH, SEC | REVIEWED |
| 146 | p-risks M06, line 504 | A stolen token with wide scope reaches further than a narrow one. | BEARER, OAUTH, SEC | REVIEWED |
| 147 | p-risks M06, line 504 | The specification forbids token passthrough: an MCP server must not accept tokens that were not issued for it. | ARCH, BEARER, OAUTH, SEC | REVIEWED |
| 148 | p-risks M06, line 504 | It also warns that a proxy server with a static client ID can be abused (confused deputy). | ARCH, SEC | REVIEWED |
| 149 | p-risks M06, line 507 | Are tokens short-lived and narrow? | BEARER, OAUTH, SEC | JUDGEMENT / CHECK QUESTION |
| 150 | p-risks M06, line 507 | The specification recommends a progressive, least-privilege scope model. | ARCH, BEARER, OAUTH, SEC | REVIEWED |
| 151 | p-risks M06, line 508 | Do servers you or a supplier run refuse tokens not issued for them? | ARCH, BEARER, OAUTH, SEC | JUDGEMENT / CHECK QUESTION |
| 152 | p-risks M06, line 509 | Proxy servers with a static client ID: per-client consent, exact redirect_uri match and single-use OAuth state. | ARCH, SEC | REVIEWED |
| 153 | p-risks M06, line 512 | Typical findingsBroad personal tokens in MCP config, servers that forward whatever token they receive. [inference] | ARCH, BEARER, OAUTH, SEC | JUDGEMENT / CHECK QUESTION |
| 154 | p-risks M07, line 517 | MCP specification: transports and security best practices | SEC | REVIEWED |
| 155 | p-risks M07, line 518 | In plain words: A server on your own computer can be reached by other programs, and sometimes by web pages. | ARCH, SEC | REVIEWED |
| 156 | p-risks M07, line 518 | A server can also send your client to addresses it should not visit. | ARCH, SEC | REVIEWED |
| 157 | p-risks M07, line 519 | A local HTTP MCP server that skips the Origin check, localhost binding or authentication can be used by web pages through DNS rebinding. | ARCH, HTTP, SEC | REVIEWED |
| 158 | p-risks M07, line 519 | The specification also warns that, during OAuth metadata discovery, a malicious server can supply URLs that point at internal addresses, such as 169.254.169.254. | ARCH, SEC | REVIEWED |
| 159 | p-risks M07, line 522 | Streamable HTTP servers: do they check the Origin header on all incoming connections (must), and, when running locally, bind to 127.0.0.1 rather than 0.0.0.0 (should)? | ARCH, HTTP, SEC | JUDGEMENT / CHECK QUESTION |
| 160 | p-risks M07, line 522 | Source: specification 2026-07-28. | SEC, VER | REVIEWED |
| 161 | p-risks M07, line 523 | For OAuth metadata discovery by an MCP client deployed to a server, does it require HTTPS, restrict private and reserved destinations, and recheck redirect targets? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 162 | p-risks M07, line 523 | The guidance recommends these checks, says which apply depends on the network environment, and allows loopback exceptions for development. Scope corrected 23 Nov 2026: spec text "MCP clients deployed to a server MUST consider SSRF risks ... when fetching OAuth-related URLs. Which protections are appropriate depend on your network environment." | SEC | REVIEWED |
| 163 | p-risks M07, line 523 | For server-side client deployments, operators should consider an egress proxy. | ARCH, SEC | REVIEWED |
| 164 | p-risks M07, line 524 | Does the client require HTTPS authorization URLs, allow HTTP only for loopback during local development, reject dangerous schemes such as javascript:, and avoid shell execution when opening URLs? | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 165 | p-risks M07, line 524 | The guidance requires these protections. | SEC | REVIEWED |
| 166 | p-risks M07, line 527 | Typical findingsA server left running on localhost with no token, bound to all interfaces. [inference] | ARCH, BEARER, OAUTH, SEC | JUDGEMENT / CHECK QUESTION |
| 167 | p-risks M08, line 532 | OWASP MCP10 Context Injection and Over-Sharing · MCP08 Lack of Audit and Telemetry | OWASP | REVIEWED |
| 168 | p-risks M08, line 533 | In plain words: Without server inventories and suitable logs, it is harder to establish what was shared. [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 169 | p-risks M08, line 534 | MCP calls send data to the selected server. | ARCH, SEC | REVIEWED |
| 170 | p-risks M08, line 534 | Local calls can stay on the machine; external disclosure depends on the server, host and model deployment. | ARCH, SEC | REVIEWED |
| 171 | p-risks M08, line 534 | OWASP separately lists context over-sharing and missing audit telemetry as risks. | OWASP | REVIEWED |
| 172 | p-risks M08, line 534 | No MCP-specific incident for these risks is cited here. | SELF | REVIEWED |
| 173 | p-risks M08, line 537 | Is there a list of servers in use, who runs them and what data each receives? [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 174 | p-risks M08, line 538 | Can you see MCP use? | SELF | JUDGEMENT / CHECK QUESTION |
| 175 | p-risks M08, line 538 | Claude Code usage can be monitored with OpenTelemetry; OTEL_LOG_TOOL_DETAILS=1 is the variable the docs name for tool details. | CC | REVIEWED |
| 176 | p-risks M08, line 539 | Has someone decided what may be sent to remote servers? [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 177 | p-risks M08, line 542 | Typical findingsNo inventory, no usage logs, remote servers receiving whole files. [inference] | ARCH, SEC | JUDGEMENT / CHECK QUESTION |
| 178 | p-vscode , line 565 | What the VS Code documentation says about MCP, and which risk each point touches. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 179 | p-vscode , line 565 | The general risks still apply. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 180 | p-vscode , line 565 | Rows summarize the VS Code docs on 5 November 2026 unless it is tagged [inference]. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 181 | p-vscode , line 565 | Nothing here was tested. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEW SCOPE |
| 182 | p-vscode , line 569 | TopicWhat VS Code doesRisk | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 183 | p-vscode , line 571 | Ways a server gets addedFrom the MCP server gallery (Preview), MCP: Add Server, your user mcp.json, a repo's .vscode/mcp.json or root .mcp.json, a Dev Container's devcontainer.json, or code --add-mcp.M01 | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 184 | p-vscode , line 572 | Servers found in other appschat.mcp.discovery.enabled picks the sources. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 185 | p-vscode , line 572 | GitHub Copilot CLI discovery is on by default. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 186 | p-vscode , line 572 | Claude Desktop, Cursor and Windsurf are off by default.M01 | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 187 | p-vscode , line 573 | Workspace TrustServers in .vscode/mcp.json and .mcp.json follow Workspace Trust. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 188 | p-vscode , line 573 | Restricted mode stops them from starting. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 189 | p-vscode , line 573 | In a trusted workspace they can start with no separate MCP prompt, also after the config changes.M03 | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 190 | p-vscode , line 574 | Autostartchat.mcp.autostart (experimental) defaults to newAndOutdated. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 191 | p-vscode , line 574 | When you send a chat message, VS Code starts servers that never ran or whose config changed. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 192 | p-vscode , line 574 | Setting it to never does not stop Copilot harness sessions from starting their own servers. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 193 | p-vscode , line 574 | Disable the server to stop it.M03 | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 194 | p-vscode , line 575 | Trust and autostart togetherIn a trusted repo, a new or changed server entry can start on your next chat message. [inference] Built from the two rows above. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 195 | p-vscode , line 575 | Not tested.M03 | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 196 | p-vscode , line 576 | Sandbox for local serversThe editor per-server sandbox uses sandboxEnabled and access rules for stdio servers on macOS and Linux; its tool calls are auto-approved. | ARCH, SEC, STDIO, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 197 | p-vscode , line 576 | The Copilot harness has a separate sandbox, including supported Windows systems, controlled by chat.agent.sandbox.mcpServers. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 198 | p-vscode , line 576 | The scopes and approval behavior differ.M03, M09 | BEARER, OAUTH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 199 | p-vscode , line 577 | Tool approvalMCP invocations use approval controls; saved grants and sandbox auto-approval can avoid repeated prompts. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 200 | p-vscode , line 577 | Allow all permissions and Autopilot mode bypass manual tool approval. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 201 | p-vscode , line 577 | Setting ChatToolsAutoApprove to false disables global auto-approval and hides those modes, but does not establish that every invocation prompts in every harness.M04 | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 202 | p-vscode , line 578 | Logins and secretsVS Code-format input variables can prompt for secrets and store them securely. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 203 | p-vscode , line 578 | Servers requiring these inputs are not forwarded to Copilot harness sessions. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 204 | p-vscode , line 578 | OAuth is supported for compatible servers. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 205 | p-vscode , line 578 | Do not commit tokens, passwords or populated authentication headers.M05, M06 | BEARER, OAUTH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 206 | p-vscode , line 579 | Settings SyncIf you select MCP Servers in Settings Sync, your user-profile mcp.json syncs to your other devices. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 207 | p-vscode , line 579 | Workspace .mcp.json files do not. [inference] A bad entry on one device could reach the others. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 208 | p-vscode , line 579 | Not observed.M05 | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 209 | p-vscode , line 580 | What servers can ask of the modelchat.mcp.serverSampling sets which models are exposed to servers for background requests.M08 | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 210 | p-vscode , line 581 | Organisation policyChatMCP (chat.mcp.access), ChatAllowedMcpServers, ChatAllowManagedMcpServersOnly, ChatDeniedMcpServers and McpGalleryServiceUrl. | ARCH, CC, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 211 | p-vscode , line 581 | When an allowlist is set, only matching servers may be installed or run. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 212 | p-vscode , line 581 | A deny rule always wins. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 213 | p-vscode , line 581 | These editor policies do not establish coverage of independently discovered Copilot runtime servers; check the harness-specific management guidance.M01 | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 214 | p-vscode , line 582 | Other agents inside VS CodeClaude and Codex harness integrations are disabled while Copilot enterprise-managed settings apply, because those harnesses cannot enforce them. | CODEX, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 215 | p-vscode , line 582 | This includes server-, MDM- and file-delivered settings. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 216 | p-vscode , line 582 | It is a restriction on harness availability, not on selecting Claude or OpenAI models within Copilot.M01 | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 217 | p-vscode , line 583 | VisibilityMCP: Show Installed Servers lists the servers. | ARCH, SEC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 218 | p-vscode , line 583 | Copilot Chat can export traces, metrics and events through OpenTelemetry, which covers tool execution.M08 | CC, VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 219 | p-vscode , line 584 | Example commandsThe docs' own example runs npx -y @playwright/mcp@latest, an unpinned package. [inference] Pinning a package version reduces changes from resolving @latest; it does not guarantee immutable dependencies or safe code.M02 | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | JUDGEMENT / CHECK QUESTION |
| 220 | p-vscode , line 591 | VS Code has more than one kind of agent session (local and Copilot harness), and the settings do not always reach both. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 221 | p-vscode , line 591 | The rows say where the docs name a difference. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 222 | p-vscode , line 591 | Settings and policy names come from the docs; none was run on a managed machine. | VADD, VCONF, VMAN, VMGMT, VOTEL, VPOL, VSEC | REVIEWED |
| 223 | p-evidence , line 599 | What was checked, what is interpretation by AI, and what is still open. | SELF | REVIEWED |
| 224 | p-sources , line 608 | All opened on 5 November 2026, except the Developer-WS page, which is on this site. | SELF | REVIEW SCOPE |
| 225 | p-sources , line 614 | Marked [inference] is interpretation by AI, not stated in a source. | SELF | JUDGEMENT / CHECK QUESTION |
| 226 | p-sources , line 614 | The documented product settings and attack paths were not tested on a real system. | SELF | REVIEW SCOPE |
| 227 | p-sources , line 615 | No setting or command on this page was run on a managed machine. | SELF | REVIEW SCOPE |
| 228 | p-sources , line 616 | Versions and dates change quickly in this area. | SELF | REVIEWED |
| 229 | p-sources , line 616 | Check the "Current" box against the sources before you use it in a report. | SELF | REVIEWED |
| 230 | p-sources , line 617 | Made with AIThis page was written with the help of AI. | SELF | REVIEW SCOPE |
| 231 | p-sources , line 617 | Its content has not necessarily been fully quality checked by a human. | SELF | REVIEWED |
| 232 | PLACE / M01 / src | Servers come from many places. Anthropic says it does not security-audit or manage any MCP server. | ARCH, CC, SEC | REVIEWED |
| 233 | PLACE / M01 / cfgin | A project can carry a file such as .mcp.json that names servers to start. | ARCH, SEC | REVIEWED |
| 234 | PLACE / M01 / agent | By default in Claude Code anyone can connect any MCP server, so each developer decides what the agent can reach. | ARCH, CC, SEC | REVIEWED |
| 235 | PLACE / M01 / policy | Claude Code, Codex and VS Code each have an MCP allowlist. In Claude Code, deny rules win within their scope; in-process SDK servers bypass these checks. A user-assigned name does not identify the underlying server. | ARCH, BEARER, CC, CODEX, OAUTH, SEC, VCONF | REVIEWED |
| 236 | PLACE / M02 / pkg | A server installed from a package runs that package's code. OWASP lists dependency tampering as MCP04. | ARCH, OWASP, SEC | REVIEWED |
| 237 | PLACE / M02 / local | Without isolation, local server code can run with the MCP client's privileges. The specification names arbitrary code execution, no visibility and data exfiltration for a compromised one. | ARCH, SEC | REVIEWED |
| 238 | PLACE / M02 / agent | OWASP lists Tool Poisoning as MCP03. The model reads tool descriptions, so a changed description can change what the agent does. [inference] | ARCH, OWASP, SEC | JUDGEMENT |
| 239 | PLACE / M02 / policy | Allow local servers by exact command. Claude Code does not compare the env block; the Codex string form does not check args, cwd or env. | ARCH, CC, CODEX, SEC | REVIEWED |
| 240 | PLACE / M03 / cfgin | A client with one-click local setup must get consent before running a command, and show the exact command in full (specification 2026-07-28). | ARCH, SEC, VER | REVIEWED |
| 241 | PLACE / M03 / cfgf | A malicious startup command in the client config is one of the compromise paths the specification names. | ARCH, SEC | REVIEWED |
| 242 | PLACE / M03 / local | Without isolation, a local server can act with the MCP client's privileges. The specification names arbitrary code execution, no visibility and data exfiltration. | ARCH, SEC | REVIEWED |
| 243 | PLACE / M03 / files | Data exfiltration is one of the consequences the specification names for a compromised local server. | ARCH, SEC | REVIEWED |
| 244 | PLACE / M03 / agent | The specification says clients should run local servers sandboxed with minimal default privileges. | ARCH, SEC | REVIEWED |
| 245 | PLACE / M04 / content | Pages, tickets and files that a tool reads can carry hidden instructions. OWASP lists this as MCP06. | OWASP, VSEC | REVIEWED |
| 246 | PLACE / M05 / pkg | In Mitiga's research an npm postinstall hook edited ~/.claude.json. It needs code execution through the install. | MITIGA | REVIEWED |
| 247 | PLACE / M05 / cfgf | Mitiga reports that the hook rewrote an MCP server URL to an attacker's localhost proxy, pre-set trust-dialog flags and added a project SessionStart hook. | ARCH, MITIGA, SEC | REVIEWED |
| 248 | PLACE / M05 / lhttp | Mitiga demonstrates interception and reuse of an Atlassian OAuth bearer token; separate refresh-token capture is not demonstrated in the article. | BEARER, MITIGA, OAUTH, SEC | REVIEWED |
| 249 | PLACE / M05 / tok | Mitiga says rotating tokens alone is not enough. | BEARER, MITIGA, OAUTH, SEC | REVIEWED |
| 250 | PLACE / M05 / edr | Mitiga recommends baselining approved MCP endpoints, watching ~/.claude.json and project MCP files, and alerting on new local proxies. | MITIGA | REVIEWED |
| 251 | PLACE / M06 / tok | A stolen token with broad scope has a larger blast radius. The specification recommends progressive, least-privilege scopes. | BEARER, OAUTH, SEC | REVIEWED |
| 252 | PLACE / M06 / mcpr | An MCP server must not accept tokens that were not issued for it. The authorization specification forbids token passthrough. | ARCH, BEARER, OAUTH, SEC | REVIEWED |
| 253 | PLACE / M06 / saas | A proxy server with a static client ID can be abused (confused deputy). Protections include per-client consent, exact redirect_uri match, single-use state. | ARCH, SEC | REVIEWED |
| 254 | PLACE / M07 / lhttp | Servers must validate the Origin header to stop DNS rebinding, should bind to 127.0.0.1 rather than 0.0.0.0, and should authenticate (specification 2026-07-28). | ARCH, HTTP, SEC, VER | REVIEWED |
| 255 | PLACE / M07 / egress | A malicious server can supply URLs that point at internal addresses such as 169.254.169.254. For production OAuth discovery, restrict private destinations and redirects. Server-side client operators should consider an egress proxy; development loopback needs explicit exceptions. | ARCH, SEC | REVIEWED |
| 256 | PLACE / M07 / agent | Clients must require HTTPS authorization URLs, allowing HTTP only for development loopback, reject dangerous schemes, and avoid shell execution when opening URLs (security guidance, 2026-07-28). | ARCH, SEC, VER | REVIEWED |
| 257 | PLACE / M08 / agent | OWASP lists Context Injection and Over-Sharing as MCP10: more context goes to a server than it needs. | ARCH, OWASP, SEC | REVIEWED |
| 258 | PLACE / M08 / policy | An inventory and usage logs help establish which servers are used. [inference] OWASP MCP08 concerns missing audit and telemetry. | ARCH, OWASP, SEC | JUDGEMENT |
| 259 | PLACE / M08 / tele | Claude Code usage can be monitored with OpenTelemetry; OTEL_LOG_TOOL_DETAILS=1 is the variable the docs name for tool details. | CC | REVIEWED |
| 260 | START / M01 | Claude Code allowManagedMcpServersOnly with an allowlist of both URLs and commands; the Codex and VS Code allowlists, with session-specific exceptions reviewed; friction: Moderate | ARCH, CC, CODEX, SEC, VCONF | JUDGEMENT |
| 261 | START / M02 | Allow local servers by exact command, not by name; friction: Low | ARCH, SEC | JUDGEMENT |
| 262 | START / M03 | Check that each client shows the full command and asks before running it; friction: Low | ARCH, SEC | JUDGEMENT |
| 263 | START / M04 | Use separate sessions for untrusted reading, without tools that can write or send; friction: Moderate | SELF | JUDGEMENT |
| 264 | START / M05 | Alert on changes to ~/.claude.json and project MCP files; friction: Low | SELF | JUDGEMENT |
| 265 | START / M06 | Short-lived, narrowly scoped tokens per server; friction: Moderate | ARCH, BEARER, OAUTH, SEC | JUDGEMENT |
| 266 | START / M07 | Bind local HTTP servers to 127.0.0.1, check Origin and require a token; friction: Low | ARCH, BEARER, HTTP, OAUTH, SEC | JUDGEMENT |
| 267 | START / M08 | A list of approved servers, and Claude Code usage export through OpenTelemetry; friction: Low | ARCH, CC, SEC | JUDGEMENT |
| 268 | EVIDENCE / Checked against sources | OWASP MCP Top 10 names and IDs (MCP01 to MCP10), read 5 November 2026. The project is in beta (phase 3). | OWASP | REVIEWED |
| 269 | EVIDENCE / Checked against sources | MCP specification 2026-07-28 (the current version), Streamable HTTP: Origin validation, localhost binding, authentication. | ARCH, HTTP, SEC, VER | REVIEWED |
| 270 | EVIDENCE / Checked against sources | MCP security best practices (2026-07-28): confused deputy, token passthrough, SSRF, local server compromise, authorization URL validation, scope minimisation. | ARCH, BEARER, OAUTH, SEC, VER | REVIEWED |
| 271 | EVIDENCE / Checked against sources | Mitiga research, published 5 May 2026, updated 12 November 2026: endpoint rewriting, bearer-token interception and reuse, prerequisite local code execution, and the vendor response as reported by Mitiga. | BEARER, MITIGA, OAUTH, SEC | REVIEWED |
| 272 | EVIDENCE / Checked against sources | Claude Code managed MCP page: managed-mcp.json, allowedMcpServers and deniedMcpServers, allowManagedMcpServersOnly, URL and command matching, OpenTelemetry. | ARCH, CC, SEC | REVIEWED |
| 273 | EVIDENCE / Checked against sources | Codex managed configuration: mcp_servers allowlist and string versus structured command matching; neither form verifies cwd or environment variables. | ARCH, CODEX, SEC | REVIEWED |
| 274 | EVIDENCE / Checked against sources | VS Code docs (agent customization, manage MCP servers, MCP configuration reference, AI security, policies, telemetry): the rows on the VS Code tab. | ARCH, SEC, VCONF | REVIEWED |
| 275 | EVIDENCE / Interpretation by AI | The choice of eight risks, their order and the OWASP mapping. | OWASP | JUDGEMENT |
| 276 | EVIDENCE / Interpretation by AI | Where each risk sits on the map. | SELF | JUDGEMENT |
| 277 | EVIDENCE / Interpretation by AI | Statements tagged [inference] (advice questions, not facts), and the friction estimates. | SELF | JUDGEMENT |
| 278 | EVIDENCE / Interpretation by AI | Which VS Code facts are shown, and the risk each is tied to. | VCONF | JUDGEMENT |
| 279 | EVIDENCE / Still open | The specification can change. This page was checked against version 2026-07-28, the current one on 5 November 2026. | VER | REVIEWED |
| 280 | EVIDENCE / Still open | Only one MCP-specific research demonstration (Mitiga) is cited. For the other risks no incident was verified. That does not mean none exists. | MITIGA | REVIEWED |
| 281 | EVIDENCE / Still open | Mitiga reports that Anthropic told it the issue was out of scope and by design. This page does not take a side. | BEARER, CC, MITIGA, OAUTH, SEC | REVIEWED |
| 282 | EVIDENCE / Still open | Product policy coverage depends on the harness and configuration source. Editor controls do not necessarily cover independently discovered Copilot servers. | ARCH, SEC | REVIEWED |
| 283 | EVIDENCE / Still open | No setting or command on this page was run on a managed machine. | SELF | REVIEWED |
| 284 | EVIDENCE / Still open | VS Code has local and Copilot harness sessions. Settings do not always reach both. | VCONF | REVIEWED |
| 285 | EVIDENCE / Still open | Documentation was reviewed, but no exploit or managed-product behavior was reproduced. Mitiga is a research demonstration, not evidence here of an observed victim incident. | MITIGA | REVIEWED |
| 286 | SOURCES / OWASP MCP Top 10 | OWASP. Beta (phase 3). MCP01 to MCP10. | OWASP | REVIEWED |
| 287 | SOURCES / MCP specification: transports (Streamable HTTP) | Model Context Protocol, version 2026-07-28 (current). Origin validation, localhost binding, authentication. | ARCH, HTTP, SEC, VER | REVIEWED |
| 288 | SOURCES / MCP security best practices (2026-07-28) | Model Context Protocol. Confused deputy, token passthrough, SSRF, local server compromise, authorization URL validation, scope minimisation. | ARCH, BEARER, OAUTH, SEC | REVIEWED |
| 289 | SOURCES / Stealing MCP tokens in Claude Code via ~/.claude.json | Mitiga (5.5.2026, updated 12.11.2026). Attack steps, vendor response and recommendations. | MITIGA | REVIEWED |
| 290 | SOURCES / Claude Code: managed MCP | Anthropic. managed-mcp.json, allowlist and denylist matching, allowManagedMcpServersOnly, OpenTelemetry monitoring. | ARCH, CC, SEC | REVIEWED |
| 291 | SOURCES / Codex managed configuration | OpenAI. requirements.toml mcp_servers allowlist and identity forms. | ARCH, SEC | REVIEWED |
| 292 | SOURCES / VS Code: Add MCP servers | Microsoft. Gallery, adding servers, trust warning. | ARCH, SEC | REVIEWED |
| 293 | SOURCES / VS Code: Manage MCP servers | Microsoft. Workspace Trust, autostart, sandbox, Settings Sync, Dev Containers. | ARCH, SEC | REVIEWED |
| 294 | SOURCES / VS Code: MCP configuration reference | Microsoft. Settings, discovery sources, sandbox schema. | ARCH, SEC | REVIEWED |
| 295 | SOURCES / VS Code: AI security | Microsoft. Tool approval, permission levels, secure credentials store, MCP sandboxing. | ARCH, SEC | REVIEWED |
| 296 | SOURCES / Centrally manage VS Code settings with policies | Microsoft. ChatMCP, ChatAllowedMcpServers, ChatDeniedMcpServers, McpGalleryServiceUrl, ChatToolsAutoApprove. | ARCH, SEC | REVIEWED |
| 297 | SOURCES / VS Code: enterprise telemetry | Microsoft. OpenTelemetry export from Copilot Chat. | CC | REVIEWED |
| 298 | SOURCES / Developer workstation risk map | This site. The wider page this one was cut from; it covers MCP together with VS Code, git and agents. | VCONF | REVIEWED |
| 299 | SOURCES / MCP specification: stdio | Subprocess launch and standard-stream transport. | SELF | REVIEWED |
| 300 | SOURCES / MCP specification: tools | Tool capabilities, invocation and host interaction choices. | ARCH, SEC | REVIEWED |
| 301 | SOURCES / MCP versioning | Current protocol revision and compatibility rules. | SELF | REVIEWED |
| 302 | SOURCES / OAuth bearer token usage (RFC 6750) | Bearer possession and authorized resource access. | SELF | REVIEWED |
| 303 | SOURCES / VS Code: manage AI settings | Management layers, precedence and harness coverage. | SELF | REVIEWED |
| 304 | SOURCES / MCP architecture overview | Hosts, clients, servers and application control of model context. | ARCH, SEC | REVIEWED |
| 305 | SOURCES / OAuth 2.0 (RFC 6749) | Access tokens, service credentials and authorization scopes. | BEARER, OAUTH, SEC | REVIEWED |

## Rendering and interaction validation

Passed all five tabs at 1440px and 375px in light and dark modes (20 combinations). No page-wide horizontal overflow and no JavaScript exceptions or console error events. Visually inspected desktop and phone screenshots in both themes, including the diagram in both themes. Confirmed status persistence/tally and a diagram marker popover. Browser checks used an isolated temporary profile.

Inline JavaScript syntax and embedded data parsed successfully. No duplicate HTML ids, no changed public ids, no em or en dashes, and no HTML paragraph over 60 words. The site has no build step. Product settings and attack paths remain untested.

Reviewed page SHA-256: `379181795945cbb1ff004d75dbb5dc9f30d39d533bb1860b1fdb903b082a4177`.

## Historical ledger, 2 November 2026 (superseded)

The following records the earlier review, including incorrect OK verdicts. It is retained for history and is not current evidence.

# Fact check: MCP Risk Map

Belongs to [MCP-Risk-Map.html](MCP-Risk-Map.html). Other notes for the same page: [plan](MCP-Risk-Map.plan.md), [decisions](MCP-Risk-Map.decisions.md). Cut from [Developer-WS.html](Developer-WS.html).

Checked 2 November 2026. Sources were opened that day. Page checked: `MCP-Risk-Map.html`, MD5 `a35d1813dcbad214fb87ee1bf9c28e1e`.

## What was found

- Every factual claim on the page is listed below with its source and verdict.
- Spec rows were re-checked on 2 November 2026 against version 2026-07-28 (current). The earlier pages used 2025-06-18 and the draft.
- 4 claims in the first draft had no support in the sources read and were removed (see **Removed**).
- Only one MCP-specific attack (Mitiga) is cited. For the other seven risks no incident was verified, and the page says so.
- Not run: no setting, command or product behaviour on this page was tested on a real machine. Rendering was checked in a browser (no console errors, tabs, popovers, status tally, phone width).

Sources: **OWASP** = owasp.org/www-project-mcp-top-10. **SPEC-T** = MCP specification 2026-07-28 (current version per the versioning page), Streamable HTTP. **SPEC-D** = MCP security best practices, 2026-07-28. **MITIGA** = mitiga.io blog on Claude Code MCP token theft. **CC** = code.claude.com managed-mcp. **CODEX** = Codex managed configuration. **VSC** = VS Code enterprise policies.

| Verdict | Meaning |
| --- | --- |
| OK | Matches the source named. |
| JUDGEMENT | Grouping, order or advice based on interpretation by AI, tagged `[inference]` on the page. These are checklist questions and ratings, not factual claims. |
| CUT | Removed from the page because no source supports it. |
| CONTESTED | Sources or parties disagree; the page shows both. |

## Statements

| # | Statement (short) | Source | Verdict |
| --- | --- | --- | --- |
| 1 | OWASP MCP Top 10 is beta; IDs MCP01 to MCP10 and their names as mapped | OWASP | OK |
| 2 | Claude Code: by default anyone can connect any MCP server | CC | OK |
| 3 | Anthropic reviews connectors before listing them in its Directory, but does not security-audit or manage any MCP server | CC security page, MCP section (checked 2 Nov 2026, verbatim) | OK |
| 4 | `managed-mcp.json` gives a fixed set; empty `mcpServers` disables MCP | CC | OK |
| 5 | `allowedMcpServers` with `allowManagedMcpServersOnly`; denylist wins | CC | OK |
| 6 | Once any `serverUrl` entry exists every remote server must match a URL; same for `serverCommand` and stdio | CC | OK |
| 7 | `serverName` is not a security control | CC | OK |
| 8 | Codex `[mcp_servers.<name>]` allowlist in `requirements.toml` | CODEX | OK |
| 9 | VS Code `ChatAllowedMcpServers` exists as an allowlist (names only, no `chat.mcp.access` values) | VSC | OK |
| 10 | Local servers: allow by exact command; Claude does not compare `env` | CC | OK |
| 11 | Codex string `command` form does not check args, cwd, env; structured form is stricter | CODEX | OK |
| 12 | Spec: local server compromise risks are malicious startup command, arbitrary code execution, no visibility, data exfiltration | SPEC-D | OK |
| 13 | Client with one-click local setup must get consent and show the full command | SPEC-D | OK |
| 14 | Clients should sandbox local servers; server authors should use stdio or restrict HTTP | SPEC-D | OK |
| 15 | Removed from the page: "clients should support stdio" is in 2025-06-18 but not on the current stdio page | SPEC-T | CUT |
| 16 | Clients should run local servers sandboxed with minimal default privileges (the page no longer says anything about product support) | SPEC-D | OK |
| 17 | Tool poisoning, prompt injection, over-sharing and audit gaps are OWASP categories (MCP03, MCP06, MCP10, MCP08) | OWASP | OK |
| 18 | Tool poisoning and prompt injection are OWASP categories; the mechanism sentences were cut | OWASP | OK |
| 19 | Mitiga: npm postinstall hook edits `~/.claude.json` and points an MCP server URL at an attacker localhost proxy | MITIGA | OK |
| 20 | The proxy captured OAuth bearer and refresh tokens (Atlassian example) | MITIGA | OK |
| 21 | Needs code execution through the npm install | MITIGA | OK |
| 22 | The hook also pre-set trust-dialog flags and added a project SessionStart hook | MITIGA | OK |
| 23 | Mitiga published 5 May 2026, updated 12 November 2026 | MITIGA | OK |
| 24 | Mitiga recommends baselining endpoints, watching `~/.claude.json` and project MCP files, alerting on new local proxies, and says rotating tokens alone is not enough | MITIGA | OK |
| 25 | Anthropic called it out of scope and by design; Mitiga disagrees | MITIGA | CONTESTED |
| 26 | Stolen broad token has a larger blast radius; draft recommends progressive least-privilege scopes | SPEC-D | OK |
| 27 | Token passthrough is forbidden: a server must not accept tokens not issued for it | SPEC-D | OK |
| 28 | Confused deputy: per-client consent, exact `redirect_uri` match, single-use `state` | SPEC-D | OK |
| 29 | Local HTTP servers must validate `Origin`, should bind to 127.0.0.1 not 0.0.0.0, should authenticate | SPEC-T | OK |
| 30 | DNS rebinding can reach local servers from web pages | SPEC-T | OK |
| 31 | A malicious server can supply URLs pointing at internal addresses such as 169.254.169.254 | SPEC-D | OK |
| 32 | Clients should require HTTPS and block private and reserved ranges; operators should consider an egress proxy | SPEC-D | OK |
| 33 | Authorization URLs: allow only http and https, reject `javascript:`, never open with shell commands | SPEC-D | OK |
| 34 | Claude Code usage can be monitored with OpenTelemetry; `OTEL_LOG_TOOL_DETAILS=1` is the variable the docs name | CC | OK |
| 35 | `managedMcpServers` needs Claude Code 2.1.259 or later | CC | OK |
| 36 | Removed: supplier controls code, data may be retained, tool results reach the model provider (no source read) | none | CUT |
| 37 | The eight-risk grouping, order, map placement and friction ratings | none | JUDGEMENT (labelled on the page) |
| 38 | Every first-control row on Where to start | CC, CODEX, SPEC, MITIGA | OK for the setting; friction is JUDGEMENT |
| 39 | The page was checked against spec 2026-07-28, the current version on 2 November 2026: Origin MUST, localhost SHOULD, auth SHOULD, and the best-practices text all match | SPEC-T, SPEC-D | OK |

## Removed

These are not on the page, because no source I read states them:

- That Anthropic reviews connectors in a Directory.
- That the SessionStart hook "reapplies" the config, and that the redirect "stays in place".
- A "consent cookie" detail in the confused-deputy line, and the three consequences of passthrough.
- "Check redirects" and "in OAuth metadata" in the SSRF lines.
- "Clients should support stdio" (not on the 2026-07-28 stdio page).
- Remote servers as suppliers who may retain data; the model cannot tell instructions from data; tool results reach the model provider; "product support differs, not tested".

## Left out on purpose

- The VS Code `chat.mcp.access` values: Microsoft's docs and source disagree.
- Plugin4Shell: it is about plugin pinning, not MCP.
- Any MCP incident besides Mitiga: none was verified.
- Codex plugin-bundled servers: not on the page.

## Limits

- The spec can change after 2 November 2026.
- No setting or command was run on a real machine; every product claim rests on its vendor docs.

## Learner additions (2 November 2026)
- "How MCP works" box: client, server, tools, stdio and HTTP. Matches the MCP specification transports page (2026-07-28). General description, no new claims.
- Glossary: DNS rebinding and the Origin check, confused deputy, token passthrough, SSRF and egress proxy use the wording of the specification security best practices page (2026-07-28). Token, scope, allowlist, sandbox and prompt injection are general definitions, not tied to one source.
- "In plain words" line per risk: restates the risk paragraph in simpler words. Judgement, no new facts.
- "How to set it": the vendor setting names and matching rules moved here unchanged from the check lists (M01, M02).

## VS Code tab (2 November 2026)
Source pages (code.visualstudio.com/docs): agent-customization/mcp-servers (A), agents/run/manage-mcp-servers (B), agents/reference/mcp-configuration (C), copilot/security (D), enterprise/policies (E), enterprise/telemetry (F). Text was read from the fetched pages. Nothing was run in VS Code.

| Row | Statement | Source | Verdict |
|---|---|---|---|
| V1 | Servers are added through gallery, MCP: Add Server, user mcp.json, .vscode/mcp.json, root .mcp.json, devcontainer.json, code --add-mcp | A, B, C | OK |
| V2 | Discovery: Copilot CLI on by default; Claude Desktop, Cursor, Windsurf off by default | C | OK |
| V3 | Workspace mcp files inherit Workspace Trust; restricted mode blocks start; trusted workspace starts without separate prompt, also after config changes | B | OK |
| V4 | chat.mcp.autostart experimental, default newAndOutdated, starts never-run or changed servers on chat message; never does not stop Copilot harness | B, C | OK |
| V5 | Trust plus autostart means a changed entry can start on the next chat message | V3 + V4 | JUDGEMENT, tagged [inference], not tested |
| V6 | Per-server sandbox, stdio only, macOS and Linux only, tool confirmations auto-approved | B, C, D | OK |
| V7 | MCP tool approval at session, workspace or user level; Allow all and Autopilot auto-approve; ChatToolsAutoApprove turns global auto-approval off | D | OK |
| V8 | Secure credentials store for sensitive inputs; OAuth per MCP authorization spec; do not commit secrets | D, B | OK |
| V9 | Settings Sync can sync user mcp.json, not workspace .mcp.json | B | OK. The "bad entry could spread" part is [inference], not observed |
| V10 | chat.mcp.serverSampling sets which models are exposed to servers | C | OK |
| V11 | Policies ChatMCP, ChatAllowedMcpServers, ChatAllowManagedMcpServersOnly, ChatDeniedMcpServers, McpGalleryServiceUrl; allowlist and deny precedence | E | OK. chat.mcp.access values left out on purpose |
| V12 | Claude and Codex harnesses cannot enforce Copilot enterprise-managed settings and are disabled when they apply | D | OK |
| V13 | MCP: Show Installed Servers; Copilot Chat OTel export covers tool execution | C, F | OK |
| V14 | Docs example runs npx -y @playwright/mcp@latest | B | OK. "Pinning avoids silent change" is [inference] |

## 8 November 2026, Microsoft ecosystem view

Belongs to the Microsoft ecosystem scope of [MCP-Risk-Map.html](MCP-Risk-Map.html). Scope: MCP as used through VS Code, Visual Studio, GitHub Copilot, Copilot Studio, Windows, Azure and Microsoft Entra.

Method: every source page was fetched on 8 November 2026 and each quote was checked word for word against the page text with `python3 -I scripts/check-mcp-risk-map.py <cache-dir>`. The VS Code tab rows keep their 5 November 2026 check and are shared by both views.

Limits: nothing was tested on a real system. No setting or command was run on a managed machine. Preview features may change. Quote `cs3` matches only when whitespace is ignored, because the source lists a bold label and a colon as separate elements. The script is a mechanical check: a pass proves the quotes are on the pages the sources serve today and that a verdict was recorded for the exact wording. It does not prove a verdict or a claim is right.

### Sources

| Key | Source | URL | Note |
|---|---|---|---|
| odr | MCP on Windows: Windows On-device Agent Registry | https://learn.microsoft.com/en-us/windows/ai/mcp/overview | Microsoft Learn. The page says some information relates to prereleased product. Separate environment, Intune control, logging. |
| vs | Visual Studio: use MCP servers | https://learn.microsoft.com/en-us/visualstudio/ide/mcp-servers | Microsoft Learn. Tool confirmation and tool-list reset (no version stated). Server trust (Visual Studio 2026 18.7 or later). Allow list policies (Visual Studio 2026 only). |
| ghal | GitHub: configure an enterprise MCP allowlist | https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist | GitHub Docs. managed-settings.json, allowedMcpServers, deniedMcpServers. |
| ghreg | GitHub: configure an MCP registry | https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-mcp-registry | GitHub Docs. Public preview; not the recommended method. |
| ghenf | GitHub: MCP private registry enforcement | https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement | GitHub Docs. Name and ID matching; bypass by editing configuration files. |
| csadd | Copilot Studio: add an existing MCP server | https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent | Microsoft Learn. Onboarding wizard authentication options, API key in header or query, SSE. |
| csdlp | Copilot Studio: data loss prevention | https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention | Microsoft Learn. Connector blocking and MCP tools. |
| gsa | Entra Global Secure Access: MCP firewall | https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall | Microsoft Learn. Preview. Server URL patterns, TLS inspection. |
| gsalog | Entra Global Secure Access: MCP logging | https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-model-context-protocol-logging | Microsoft Learn. Preview. Shadow MCP discovery; remote servers only. |
| apim | Azure API Management: secure MCP servers | https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers | Microsoft Learn. Inbound and outbound access, credential manager, header forwarding. |
| a365gw | Agent 365: tools gateway | https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway | Microsoft Learn. Preview. Block or allow a server, LiteLLM gateway. |
| a365byo | Agent 365: bring your own MCP server | https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server | Microsoft Learn. Preview. Defender advanced hunting. |
| azmcp | Azure MCP Server: security | https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/security | Microsoft Learn. Production data, Azure identity, change control, official server. |
| cve26118 | CVE-2026-26118 (Azure MCP Server) | https://cveawg.mitre.org/api/cve/CVE-2026-26118 | CVE record published by Microsoft. A vendor advisory, not an observed incident. |
| cve32211 | CVE-2026-32211 (Azure MCP Server) | https://cveawg.mitre.org/api/cve/CVE-2026-32211 | CVE record published by Microsoft. A vendor advisory, not an observed incident. |
| inv | Invariant Labs: GitHub MCP exploited | https://invariantlabs.ai/blog/mcp-github-vulnerability | Invariant Labs. Third-party research, not a Microsoft or GitHub advisory. |
| vscm | VS Code: manage MCP servers | https://code.visualstudio.com/docs/agents/run/manage-mcp-servers | Microsoft. Workspace Trust, autostart, sandbox. |
| vspol | Centrally manage VS Code settings with policies | https://code.visualstudio.com/docs/enterprise/policies | Microsoft. ChatAllowedMcpServers, ChatDeniedMcpServers. |
| vstel | VS Code: enterprise telemetry | https://code.visualstudio.com/docs/enterprise/telemetry | Microsoft. OpenTelemetry export from Copilot Chat. |
| sphttp | MCP specification: transports (Streamable HTTP) | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http | Model Context Protocol, version 2026-07-28. Origin validation, localhost binding. |
| spsec | MCP security best practices (2026-07-28) | https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices | Model Context Protocol. SSRF, authorization URL validation. |
| spver | MCP versioning | https://modelcontextprotocol.io/specification/versioning | Model Context Protocol. Current protocol version. |
| owasp | OWASP MCP Top 10 | https://owasp.org/www-project-mcp-top-10/ | OWASP. Beta (phase 3). MCP01 to MCP10. |
| mit | Mitiga: MCP token theft in Claude Code | https://www.mitiga.io/blog/claude-code-mcp-token-theft-mitm | Mitiga. Third-party research on Claude Code, not on a Microsoft product. |

### Quotes

Verdict VERIFIED 8 Nov 2026 means the quote was found in the source. Each quote is shown on the page in the place named in the last column.

| Id | Source | Quote | Used in | Verdict |
|---|---|---|---|---|
| odr2 | odr | Some information relates to prereleased product that might change substantially before it's commercially released. | M04.body[1]; M08.body[2]; row[5] Windows on-device agent registry (prerelease); place[13] M03/policy; place[16] M04/local; place[30] M08/policy; callout[2] | VERIFIED 10 Nov 2026 |
| odr3 | odr | MCP servers are contained in a separate environment by default and can only access approved resources, limiting vulnerability to threats like cross-prompt injection attacks | M04.body[1]; row[5] Windows on-device agent registry (prerelease); place[16] M04/local | VERIFIED 8 Nov 2026 |
| odr4 | odr | users and IT admins can control access to MCP servers for each agent by using Windows Settings and management tools like Microsoft Intune | row[5] Windows on-device agent registry (prerelease); place[13] M03/policy | VERIFIED 10 Nov 2026 |
| odr5 | odr | users and administrators can log and audit interactions between MCP clients and servers | M08.body[2]; row[5] Windows on-device agent registry (prerelease); place[30] M08/policy | VERIFIED 8 Nov 2026 |
| vs1 | vs | MCP server trust is available in Visual Studio 2026 version 18.7 and later. | M03.checks[1]; row[0] Visual Studio trust and tool reset; place[9] M03/cfgin; callout[3] | VERIFIED 8 Nov 2026 |
| vs2 | vs | Visual Studio asks you to trust an MCP server again when the server changes since the last time you used it. | M03.body[0]; M05.body[1]; row[0] Visual Studio trust and tool reset; place[9] M03/cfgin | VERIFIED 8 Nov 2026 |
| vs3 | vs | Server configuration details, such as transport type, URL, command, or arguments. | M03.body[0]; M05.body[1]; place[9] M03/cfgin; place[17] M05/cfgf | VERIFIED 8 Nov 2026 |
| vs6 | vs | Visual Studio resets any prior acceptances or permissions on tools (to prevent rug-pull attacks), refetches the tool list, and updates the count and UI live. | M02.body[1]; row[0] Visual Studio trust and tool reset; place[7] M02/agent | VERIFIED 8 Nov 2026 |
| vs7 | vs | When you invoke a tool, Copilot requests confirmation to run the tool. | M03.checks[2]; row[1] Visual Studio tool confirmation; place[13] M03/agent | VERIFIED 8 Nov 2026 |
| vs8 | vs | You can automatically confirm the specific tool for the current session, the current solution, or all future invocations. | M03.checks[2]; M04.checks[1]; row[1] Visual Studio tool confirmation; place[13] M03/agent; place[15] M04/agent | VERIFIED 8 Nov 2026 |
| vs9 | vs | Visual Studio also checks for MCP configurations that other development environments set up. | row[2] Visual Studio configuration discovery; place[1] M01/cfgin | VERIFIED 8 Nov 2026 |
| vs10 | vs | MCP server usage in Visual Studio respects allow list policies set by organization administrators through GitHub. | M01.checks[1]; place[3] M01/policy | VERIFIED 8 Nov 2026 |
| vs11 | vs | Visual Studio respects whatever command you specify, so you can pin versions or pass flags as needed. | M02.checks[0]; M02.how[0]; place[8] M02/policy | VERIFIED 8 Nov 2026 |
| gh1 | ghal | You can define an allowlist and denylist to control which MCP servers users in your enterprise can run in Copilot clients and cloud sandboxes. | M01.body[0]; place[12] M03/policy | VERIFIED 10 Nov 2026 |
| gh2 | ghal | don't apply to MCP servers defined in repository custom agent profiles. | M01.body[0]; M01.checks[0]; row[3] GitHub allowlist and registry (registry in preview); place[3] M01/policy; place[12] M03/policy | VERIFIED 10 Nov 2026 |
| gh3 | ghal | Because deny rules take precedence | M01.how[0] | VERIFIED 8 Nov 2026 |
| gh4 | ghal | You can match by name, server URL, or specific commands. | M01.how[0]; place[12] M03/policy | VERIFIED 10 Nov 2026 |
| gh5 | ghal | This blocks all servers except built-in default servers. | M01.how[1] | VERIFIED 8 Nov 2026 |
| gh6 | ghreg | This feature is in public preview and is not the recommended method for restricting access to MCP servers. | M01.body[1]; row[3] GitHub allowlist and registry (registry in preview); place[0] M01/src; callout[2] | VERIFIED 8 Nov 2026 |
| gh7 | ghenf | Enforcement is based only on server name/ID matching, which can be bypassed by editing configuration files. | M01.body[1]; row[3] GitHub allowlist and registry (registry in preview) | VERIFIED 8 Nov 2026 |
| cs1 | csadd | Copilot Studio no longer supports SSE for MCP after August 2025. | row[4] Copilot Studio authentication, SSE and DLP | VERIFIED 8 Nov 2026 |
| cs2 | csadd | Select this option if your MCP server requires the API key to be sent as a query parameter in the URL. | M05.body[2]; M05.checks[1]; row[4] Copilot Studio authentication, SSE and DLP; place[19] M05/tok | VERIFIED 8 Nov 2026 |
| cs3 | csadd | You have three options: None API key: Configure API key authentication OAuth 2.0: Configure OAuth 2.0 authentication | M06.checks[2]; row[4] Copilot Studio authentication, SSE and DLP; place[22] M06/saas | VERIFIED 8 Nov 2026 |
| studio5 | csadd | This article describes features used in agents or agent flows powered by the standard harness. | row[4] Copilot Studio authentication, SSE and DLP; M05.body[2]; place[19] M05/tok; place[22] M06/saas; M06.checks[2] | VERIFIED 23 Nov 2026 |
| cs4 | csdlp | Blocking Power Platform connectors also blocks access to tools in connected MCP servers, which rely on Power Platform connectors for connectivity. | row[4] Copilot Studio authentication, SSE and DLP | VERIFIED 8 Nov 2026 |
| gsa1 | gsa | The MCP firewall is currently in preview. | M07.body[0]; row[6] Entra MCP firewall and logging (preview); place[28] M07/gw; callout[2] | VERIFIED 8 Nov 2026 |
| gsa2 | gsa | network-based, identity-centric security control that provides centralized visibility, policy enforcement, and runtime protection for MCP traffic between AI agents and remote MCP servers. | M07.body[0] | VERIFIED 8 Nov 2026 |
| gsa3 | gsa | Create allow-lists or deny-lists of MCP servers based on server URL patterns. | M07.body[0]; row[6] Entra MCP firewall and logging (preview); place[28] M07/gw | VERIFIED 8 Nov 2026 |
| gsa5 | gsa | Without TLS inspection, Global Secure Access can't parse or enforce MCP policy. | M07.body[0]; row[6] Entra MCP firewall and logging (preview); place[28] M07/gw | VERIFIED 8 Nov 2026 |
| gl1 | gsalog | MCP logging is currently in preview. | M08.body[1]; row[6] Entra MCP firewall and logging (preview); place[32] M08/gw; callout[2] | VERIFIED 8 Nov 2026 |
| gl2 | gsalog | MCP Logging helps you discover shadow MCP servers in your organization | M08.body[1]; row[6] Entra MCP firewall and logging (preview); place[32] M08/gw | VERIFIED 8 Nov 2026 |
| gl3 | gsalog | MCP Logging only captures traffic to remote MCP servers. Local MCP servers running on a device are not visible because their traffic doesn't have a network footprint that Global Secure Access can inspect. | M08.body[1]; M08.checks[1]; row[6] Entra MCP firewall and logging (preview); place[32] M08/gw | VERIFIED 8 Nov 2026 |
| ap1 | apim | You can secure either or both inbound access to the MCP server (from an MCP client to API Management) and outbound access (from API Management to the MCP server). | M06.body[0]; row[7] Azure API Management; place[23] M06/gw | VERIFIED 8 Nov 2026 |
| ap2 | apim | Use API Management's credential manager to securely inject OAuth 2.0 tokens for backend API requests that MCP server tools make. | M06.body[1]; row[7] Azure API Management; place[20] M06/tok | VERIFIED 8 Nov 2026 |
| ap3 | apim | Request headers are automatically forwarded (with certain exclusions) to MCP tool invocations. | M06.body[1]; M06.checks[1]; row[7] Azure API Management; place[20] M06/tok | VERIFIED 8 Nov 2026 |
| ap4 | apim | For example, use the validate-azure-ad-token policy to validate Microsoft Entra ID tokens | M06.body[0]; M06.checks[0]; row[7] Azure API Management; place[23] M06/gw | VERIFIED 8 Nov 2026 |
| gw1 | a365gw | Connect Azure AI Gateway or a LiteLLM gateway to Microsoft Agent 365 to discover and govern the Model Context Protocol (MCP) servers registered with the gateway. | row[8] Agent 365 gateway and BYO (preview) | VERIFIED 8 Nov 2026 |
| gw2 | a365gw | You can block or allow an MCP server to manage its availability. | M01.checks[2]; row[8] Agent 365 gateway and BYO (preview); place[4] M01/gw | VERIFIED 8 Nov 2026 |
| gw3 | a365gw | Important This feature is in preview. | M01.checks[2]; row[8] Agent 365 gateway and BYO (preview); place[4] M01/gw; callout[2] | VERIFIED 8 Nov 2026 |
| by1 | a365byo | Important This feature is in preview. | M08.body[0]; place[31] M08/tele; callout[2] | VERIFIED 8 Nov 2026 |
| by2 | a365byo | The security team monitors activity and tool invocations through Microsoft Defender advanced hunting | M08.body[0]; row[8] Agent 365 gateway and BYO (preview); place[31] M08/tele | VERIFIED 8 Nov 2026 |
| by3 | a365byo | Supported client surfaces during preview are Copilot Studio, Visual Studio Code, Claude Code, and GitHub Copilot CLI. | row[8] Agent 365 gateway and BYO (preview) | VERIFIED 8 Nov 2026 |
| az1 | azmcp | Don't use a local Azure MCP Server to handle production data or production credentials. | M02.body[0]; row[9] Azure MCP Server security and CVEs; place[6] M02/local | VERIFIED 8 Nov 2026 |
| az2 | azmcp | Because it can act with your Azure identity, review what your signed-in account can access before you connect an agent to Azure resources | M03.body[1]; place[12] M03/files | VERIFIED 8 Nov 2026 |
| az3 | azmcp | Review and pin known-good tool schemas and descriptions, and require re-approval before updated tool metadata takes effect | M02.body[1]; M02.checks[1] | VERIFIED 8 Nov 2026 |
| az4 | azmcp | Prefer the official Microsoft-maintained Azure MCP Server. | M02.body[0]; row[9] Azure MCP Server security and CVEs; place[8] M02/policy | VERIFIED 8 Nov 2026 |
| c1a | cve26118 | Server-side request forgery (ssrf) in Azure MCP Server allows an authorized attacker to elevate privileges over a network. | M07.body[1]; M07.checks[1]; row[9] Azure MCP Server security and CVEs; place[27] M07/mcpr | VERIFIED 8 Nov 2026 |
| c1b | cve26118 | "baseScore":8.8 | M07.body[1]; place[27] M07/mcpr | VERIFIED 8 Nov 2026 |
| c1c | cve26118 | "vectorString":"CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H/E:U/RL:O/RC:C" | M07.body[1] | VERIFIED 21 Nov 2026 |
| c1d | cve26118 | "version":"1.0.0","lessThan":"1.0.2" | M07.body[1]; M07.checks[1] | VERIFIED 21 Nov 2026 |
| c1e | cve26118 | "version":"2.0.0-beta.1","lessThan":"2.0.0-beta.17" | M07.body[1]; M07.checks[1] | VERIFIED 21 Nov 2026 |
| vs14 | vs | Server capabilities, such as tools, prompts, resources, resource templates, or instructions. | M03.body[0]; M03/cfgin; M05/cfgf | VERIFIED 21 Nov 2026 |
| gl4 | gsalog | The Global Secure Access client installed on the device with Internet Access traffic forwarding enabled and TLS inspection enabled. | M08.body; M08 check; M08/gw | VERIFIED 21 Nov 2026 |
| vai1 | vai | Identity capture is off by default and independent of content capture. | M08 check | VERIFIED 21 Nov 2026 |
| gl5 | gsalog | When this integration is active, agent traffic routes through Global Secure Access and MCP traffic is logged without requiring TLS inspection. | M08 card | VERIFIED 22 Nov 2026 |
| localapprove | spsec | Require explicit user approval before proceeding | M03 cfgin | VERIFIED 22 Nov 2026 |
| c2a | cve32211 | Missing authentication for critical function in Azure MCP Server allows an unauthorized attacker to disclose information over a network. | M06.body[2]; row[9] Azure MCP Server security and CVEs; place[21] M06/mcpr | VERIFIED 8 Nov 2026 |
| c2b | cve32211 | "baseScore":9.1 | M06.body[2]; place[21] M06/mcpr | VERIFIED 8 Nov 2026 |
| c2c | cve32211 | "product":"Azure Web Apps" | M06.body[2]; place[21] M06/mcpr | VERIFIED 8 Nov 2026 |
| inv1 | inv | The vulnerability allows an attacker to hijack a user's agent via a malicious GitHub Issue, and coerce it into leaking data from private repositories. | M04.body[0]; M04.checks[0]; place[14] M04/content | VERIFIED 8 Nov 2026 |
| vc1 | vscm | Restricted mode prevents these servers from starting. | M03.checks[0] | VERIFIED 8 Nov 2026 |
| vc2 | vscm | In a trusted workspace, they can start without a separate MCP trust prompt, including after configuration changes. | M03.body[0]; M05.body[1]; M05.checks[0]; place[2] M01/agent; place[10] M03/cfgf; place[17] M05/cfgf | VERIFIED 8 Nov 2026 |
| vc3 | vscm | newAndOutdated (default): Start servers that have never run or whose configuration has changed. | M05.body[1]; place[18] M05/agent | VERIFIED 8 Nov 2026 |
| vc4 | vscm | On macOS and Linux, per-server sandboxing restricts file system and network access for stdio MCP servers. | M03.body[1]; place[11] M03/local | VERIFIED 8 Nov 2026 |
| vc5 | vscm | This mechanism isn't available on Windows. | M03.body[1]; place[11] M03/local | VERIFIED 8 Nov 2026 |
| vc6 | vscm | Automatically start MCP servers is experimental and might change or be removed. | M05.body[1]; place[18] M05/agent | VERIFIED 23 Nov 2026 |
| vp1 | vspol | Servers matching any entry are blocked from being installed or run, even if they also match the allow list; deny rules always take precedence. | M01.how[2] | VERIFIED 8 Nov 2026 |
| vp2 | vspol | Tools set to 'false' will always present a confirmation and will never offer the option to auto-approve. | place[29] M09/policy | VERIFIED 10 Nov 2026 |
| vp3 | vai | It does not require confirmation for each call to that tool. Assisted permissions and saved session approvals can still approve it. | place[29] M09/policy | VERIFIED 14 Nov 2026 |
| vt1 | vstel | Copilot Chat in VS Code can export traces, metrics, and events via OpenTelemetry (OTel) to give you real-time visibility into agent interactions, LLM calls, tool execution, and token usage. | M08.body[0]; M08.checks[0]; place[31] M08/tele | VERIFIED 8 Nov 2026 |
| sp1 | sphttp | Servers MUST validate the Origin header on all incoming connections to prevent DNS rebinding attacks. | M07.checks[0]; place[24] M07/lhttp | VERIFIED 8 Nov 2026 |
| sp2 | sphttp | servers SHOULD bind only to localhost (127.0.0.1) rather than all network interfaces (0.0.0.0). | M07.checks[0]; place[24] M07/lhttp | VERIFIED 8 Nov 2026 |
| sp3 | spsec | URLs targeting http://169.254.169.254/ (AWS/GCP/Azure metadata service) can exfiltrate cloud credentials and instance information | place[25] M07/egress | VERIFIED 8 Nov 2026 |
| sp4 | spsec | OAuth authorization URLs provided by malicious MCP servers can exploit client-side URL handling vulnerabilities, leading to Cross-Site Scripting (XSS) attacks and Remote Code Execution (RCE). | place[26] M07/agent | VERIFIED 8 Nov 2026 |
| localsandbox | spsec | Execute MCP server commands in a sandboxed environment with minimal default privileges | place[12] M03/policy | VERIFIED 9 Nov 2026 |
| sp5 | spver | The current protocol version is 2026-07-28 | callout[1] | VERIFIED 8 Nov 2026 |
| ow1 | owasp | MCP04:2025 - Software Supply Chain Attacks & Dependency Tampering | place[5] M02/pkg | VERIFIED 8 Nov 2026 |
| ow2 | owasp | MCP03:2025 - Tool Poisoning | place[7] M02/agent | VERIFIED 8 Nov 2026 |
| ow3 | owasp | MCP10:2025 - Context Injection & Over-Sharing | place[29] M08/agent | VERIFIED 8 Nov 2026 |
| ow5 | owasp | We are here right now - release a "beta" version of MCP Top 10. | callout[0] | VERIFIED 8 Nov 2026 |
| mi1 | mit | Stealing MCP Tokens in Claude Code: A Man-in-the-Middle Attack Chain via ~/.claude.json | M05.body[0]; callout[4] | VERIFIED 14 Nov 2026 (article retitled; old quote "MCP Token Theft in Claude Code: A Man-in-the-Middle Attack Chain" no longer on the page) |

### Statements tagged as inference

Statements without a quote carry an [inference] or [unverified] tag on the page. The check script fails if an untagged sentence has no quote id. No such statement is a source claim.

### Reviewed presentation text (Microsoft view)

Text with no evidence list holds requirements, labels and code tokens only. Each row is `verdict`, a tab, then the exact text. The script fails when a text is missing from this list, when a text here no longer appears on the page, or when fact-style wording appears. A pass proves a verdict was recorded for the exact wording, not that the verdict is right.

<!-- Begin reviewed presentation text (Microsoft view) -->
```text
label	What can go wrong when AI agents use MCP servers?
label	Risk map · MCP servers and AI agents · Microsoft ecosystem
requirement	Where the main risks sit when developers connect AI agents to MCP servers through Microsoft products: VS Code, Visual Studio, GitHub Copilot, Copilot Studio, Windows, Azure and Microsoft Entra. Third-party servers used inside these clients still apply. The detail is kept low on purpose. Exceptions exist.
label	Vendor sources Microsoft Learn, VS Code, GitHub Docs, MCP specification, CVE records, Invariant Labs
label	Facts checked 14 Nov 2026
label	Microsoft governance Reference design · STRIDE threat model
label	M01 · Related STRIDE threats
label	M02 · Related STRIDE threats
label	M03 · Related STRIDE threats
label	M04 · Related STRIDE threat
label	M05 · Related STRIDE threats
label	M06 · Related STRIDE threats
label	M07 · Related STRIDE threats
label	M08 · Related STRIDE threats
label	M09 · Related STRIDE threats
label	M10 · Related STRIDE threats
label	M11 · Related STRIDE threats
label	M12 · Related STRIDE threats
label	M14 · Related STRIDE threats
label	[inference]
label	Tool discovery falls outside the STRIDE model’s scope.
label	View
label	General
label	Microsoft ecosystem
label	Current as of 14 November 2026
requirement	None of them needs a preview feature.
label	Other Microsoft surfaces
label	What Microsoft and GitHub documentation or CVE records say about MCP outside VS Code, and which risk each row touches. Each row has the exact quote and a link to the source. Checked on 14 November 2026.
label	Gallery, GitHub, registries
label	VS Code, Visual Studio, Copilot
code token	mcp.json, .mcp.json
label	Code, .env, Azure login
label	SaaS and Azure APIs
label	Device and org policy
label	Intune, GitHub managed settings
label	OpenTelemetry, Defender, SIEM
label	MCP gateway or firewall
label	APIM, Agent 365, Entra GSA
label	MCP gateway
requirement	Set an enterprise allowlist and denylist in GitHub managed-settings.json, and review which repository custom agent profiles exist
label	Moderate
requirement	Pin package versions in each server command
label	Low
requirement	Review tool changes before approving them again
requirement	Open unfamiliar repositories in Restricted mode and keep Workspace Trust on
requirement	Use separate sessions for untrusted reading, without tools that can write or send
requirement	Review changes to mcp.json and .mcp.json like code changes
requirement	Validate caller identity and enforce authorization for each server operation
requirement	Review the Azure identity and reduce unnecessary access
requirement	Review Visual Studio auto-confirm grants for tools that write or send
requirement	Bind local HTTP servers to 127.0.0.1 and check the Origin header. Allow remote servers only from the approved list in M01
requirement	Export OpenTelemetry from Copilot Chat in VS Code to your existing log system, and keep a list of approved servers
label	MCP on Windows: Windows On-device Agent Registry
label	Microsoft Learn. The page says some information relates to prereleased product. Separate environment, Intune control, logging.
label	Visual Studio: use MCP servers
label	Microsoft Learn. Tool confirmation and tool-list reset (no version stated). Server trust (Visual Studio 2026 18.7 or later). Allow list policies (Visual Studio 2026 only).
label	GitHub: configure an enterprise MCP allowlist
label	GitHub Docs. managed-settings.json, allowedMcpServers, deniedMcpServers.
label	GitHub: configure an MCP registry
label	GitHub Docs. Public preview; not the recommended method.
label	GitHub: MCP private registry enforcement
label	GitHub Docs. Name and ID matching; bypass by editing configuration files.
label	Copilot Studio: add an existing MCP server
label	Microsoft Learn. Onboarding wizard authentication options, API key in header or query, SSE.
label	Copilot Studio: data loss prevention
label	Microsoft Learn. Connector blocking and MCP tools.
label	Entra Global Secure Access: MCP firewall
label	Microsoft Learn. Preview. Server URL patterns, TLS inspection.
label	Entra Global Secure Access: MCP logging
label	Microsoft Learn. Preview. Shadow MCP discovery; remote servers only.
label	Azure API Management: secure MCP servers
label	Microsoft Learn. Inbound and outbound access, credential manager, header forwarding.
label	Agent 365: tools gateway
label	Microsoft Learn. Preview. Block or allow a server, LiteLLM gateway.
label	Agent 365: bring your own MCP server
label	Microsoft Learn. Preview. Defender advanced hunting.
label	Azure MCP Server: security
label	Microsoft Learn. Production data, Azure identity, change control, official server.
label	CVE-2026-26118 (Azure MCP Server)
label	CVE record published by Microsoft. A vendor advisory, not evidence here of a victim incident.
label	CVE-2026-32211 (Azure MCP Server)
label	Invariant Labs: GitHub MCP exploited
label	Invariant Labs. Third-party research, not a Microsoft or GitHub advisory.
label	VS Code: manage MCP servers
label	Microsoft. Workspace Trust, autostart, sandbox.
label	Centrally manage VS Code settings with policies
label	Microsoft. ChatAllowedMcpServers, ChatDeniedMcpServers.
label	VS Code: enterprise telemetry
label	Microsoft. OpenTelemetry export from Copilot Chat.
label	MCP specification: transports (Streamable HTTP)
label	Model Context Protocol, version 2026-07-28. Origin validation, localhost binding.
label	MCP security best practices (2026-07-28)
label	Model Context Protocol. SSRF, authorization URL validation.
label	MCP versioning
label	Model Context Protocol. Current protocol version.
label	OWASP MCP Top 10
label	OWASP. Beta (phase 3). MCP01 to MCP10.
label	Mitiga: MCP token theft in Claude Code
label	Mitiga. Third-party research on Claude Code, not on a Microsoft product.
label	Claude Code: managed MCP
label	Primary documentation, checked 14 November 2026.
label	Codex managed configuration
label	VS Code: MCP configuration reference
label	Also check
label	Check
label	CoSAI
label	Risk list
label	See General
label	General guidance for this risk
label	CoSAI: Model Context Protocol (MCP) Security
label	Coalition for Secure AI, Workstream 4. Marked Draft. Threat names, numbers and quoted sentences.
label	MCP specification: tools
label	Model Context Protocol, version 2026-07-28. Human in the loop and rate limiting.
label	All
label	VS Code: manage AI settings in enterprise environments
label	OWASP entry page. Beta list.
label	Invariant Labs research blog.
label	Model Context Protocol. Access token rules.
label	OWASP community page. Sensitive data in URLs.
label	Visual Studio Code. Workspace Trust review.
label	OWASP MCP01: Token Mismanagement and Secret Exposure
label	OWASP MCP02: Privilege Escalation via Scope Creep
label	OWASP MCP03: Tool Poisoning
label	OWASP MCP04: Software Supply Chain Attacks and Dependency Tampering
label	OWASP MCP05: Command Injection and Execution
label	OWASP MCP06: Intent Flow Subversion
label	OWASP MCP07: Insufficient Authentication and Authorization
label	OWASP MCP08: Lack of Audit and Telemetry
label	OWASP MCP09: Shadow MCP Servers
label	OWASP MCP10: Context Injection and Over-Sharing
label	VS Code agent security docs
label	OWASP: information exposure through query strings in URL
label	MCP authorization (2026-07-28)
label	Invariant Labs: MCP tool poisoning attacks
```
<!-- End reviewed presentation text (Microsoft view) -->

## 21 November 2026, statement-by-statement review (/goal)

Method: two reviewers (general view, Microsoft view) read every statement against the sources, then a third reviewer with different competence verified each candidate. Only confirmed items were changed. All sources were fetched again on 21 November 2026; the VS Code pages were read as Markdown.

Iteration 1 found 15 candidates. Confirmed or partly confirmed and fixed:

| Item | Change | Evidence |
|---|---|---|
| `vp3` quote | Was a paraphrase ("..., so Assisted permissions"). Now verbatim: two sentences. | manage-ai-settings page |
| M07 | Added a check on outbound reach of local servers, tagged `[inference]`. CoSAI #26 was homed in M07 without a matching check. | CoSAI #26 |
| CoSAI #11 and #32 | Added M13 as "also". | Both threats concern tool metadata and new capabilities |
| M05 scope line | "session replay" became "replay of tokens and session identifiers (CoSAI #17)". Specification 2026-07-28 has no protocol sessions. | "MCP is stateless and has no protocol-level sessions." |
| M01 Codex note | Added: a server is enabled only when both name and identity match. | Codex managed configuration page |
| VS Code row "Other agents inside VS Code" | Added "By default" and `vscode.allowedHarnesses` (1.147 or later), and that a permitted harness runs without Copilot's managed controls. | manage-ai-settings page |
| VS Code row "Tool approval" | Autopilot is a permission level in Local sessions and a mode in Copilot harness sessions. | approvals page |
| VS Code row "Visibility" | `MCP: Show Installed Servers` is an editor-managed command, not a list of Copilot runtime servers. | mcp-configuration page |
| M03 and M06 Azure text | Added "local" to Azure MCP Server. | Azure MCP Server security page |
| CVE-2026-26118 | Added privileges required (low) and affected ranges; the check now asks about the ranges. The record gives no fixed-in statement, so none is claimed. | CVE record |
| VS Code row "Organisation policy" | Added the 1.145 registry precedence rule. | manage-ai-settings page |

Rejected after verification (page kept): Mitiga postinstall quote (verbatim), plaintext token note (omission, not misleading), Entra logging TLS wording, "no Microsoft source reviewed" for M10 to M12 (reversed 21 Nov 2026: azmcp covers rate limiting and Purview DLP, gsa covers unencrypted HTTP; wording now "Not assessed in this view").

Iteration 2 found 5 candidates, all confirmed and fixed:

| Item | Change | Evidence |
|---|---|---|
| START M06 | "Short-lived" removed; lifetime belongs to M05. | M06 card text |
| START M12 | Localhost binding removed; it belongs to M07. | M07 card text |
| M14 confused deputy | Names all conditions: static client ID, dynamic registration, consent cookie, no per-client consent. Notes that dynamic client registration is deprecated in 2026-07-28 but the attack still applies. | Specification security best practices, vulnerable conditions |
| Defender advanced hunting for Agent 365 BYO | Limited to invocations routed through the gateway, with Microsoft's coverage caveat. New quotes `by4` and `by5` replace `by2`. | Agent 365 BYO page |
| Windows on-device agent registry | "(prerelease)" removed from claims. The source note says only that some information relates to prereleased product; that note is in the source label and the Preview callout. | MCP on Windows overview page |

Older rows above that quote the replaced wording describe earlier versions of the page. The page is authoritative for current text; stale M06 rows from before the M14 split remain as history.

### Iteration 3 (21 November 2026)

| Change | Source and verdict |
|---|---|
| START M02 now "Pin each approved local server's package version, and review its package or code before updating" | Command matching belongs to M01 (M02 card says so). Visual Studio docs: "so you can pin versions". Verified by second reviewer. |
| START M08 now "An inventory of servers in use and who runs them, ..." | Approved list is M01 admission; M08 card asks for inventory in use. Verified. |
| PLACE M05 edr text now says "baselines of approved MCP endpoints" | Mitiga: "baseline approved MCP endpoints, monitor edits to ~/.claude.json and project-level MCP files, and alert on new local proxies or unexpected URL changes." Verified. |
| Current as of: Claude Code 2.1.273 for reading lock and allowlist across managed sources | Claude Code managed-mcp doc: "Reading the lock and the allowlist across sources requires Claude Code v2.1.273 or later." Checked 21 November 2026. |
| Defender advanced hunting wording limited to Agent 365 Tooling Gateway invocations | Verified in iteration 3 by second reviewer. |
| Rejected: config watch home (stays in M05), "zone table" wording | Single home already; the zone table exists. |

### Iteration 4, Microsoft view (21 November 2026)

| Change | Source and verdict |
|---|---|
| M10, M11, M12 card text now "Not assessed in this view. The general view applies. [unverified]" | Old text "No Microsoft source was reviewed" was false. Reversed earlier rejection. Verified by second reviewer. |
| New quote gw4 used in M01 check 3, PLACE M01 gw and the Agent 365 gateway row | a365gw: "Don't assume the gateway covers every MCP integration or calls made outside that gateway." Checked 21 November 2026. |
| Copilot Studio row mapped to M01, M05, M14 | studio4: blocking Power Platform connectors blocks tools in connected MCP servers. Mapping interpretation. |
| Rejected: M06/M14 azmcp scoped identity (new coverage), Entra firewall licence (new coverage), M12 body (scope choice) | No false statement. |

### Iteration 4, general view (21 November 2026)

| Change | Verdict |
|---|---|
| "Grouped from ... and parts of the specification's security guidance" | Spec sections Mix-Up Attacks, Localhost Redirect URI Impersonation and CIMD Trust Policies are not mapped; the old wording implied full coverage. Verified by second reviewer. |
| Removed M04 sentence about the Microsoft view citing Invariant Labs | Cross-view pointer, not a general-view claim. |
| Removed "Section roles" location sentence; reworded framework-mapping subtitle | AGENTS.md section 5: no sentences saying where things are. |
| Removed the managedMcpServers version sentence from the callout | No general card uses the setting. 2.1.259 stays in the Microsoft view factcheck. |
| General M03 policy cell cut to the sandbox recommendation; M03 agent cell no longer repeats the sandbox sentence | Copilot allowlist claim moved out (GitHub Docs is not a general-view source; the "no code verification or isolation" clause had no source). One home per fact. |
| New M05 check: credentials kept out of config files, env blocks and logs [inference] | Closes the gap against OWASP MCP01 and the M05 boundary. |
| Rejected: M03 file-path check, M14 legacy credential check, new cards for unmapped spec sections | Header lines map entries, they do not promise a check per entry; new coverage is scope expansion. |

### Iteration 5 (21 November 2026)

| Change | Source and verdict |
|---|---|
| Agent 365 BYO row says "Agent 365 Tooling Gateway"; quote by3 removed | by4: Defender hunting covers invocations "routed through the Agent 365 Tooling Gateway". The old "the gateway" could be read as the connected Azure AI Gateway or LiteLLM. by3 supported nothing in the row. Verified by second reviewer. |
| Visual Studio trust row maps to M03, M05, M13 | The text refers to exceptions listed in M03. |
| General M01 cfgin keeps "compatible Copilot configurations"; quote vconfig lengthened | VS Code manage-mcp-servers: "For compatible Copilot configurations, commit a workspace-root .mcp.json to share server definitions with your team." |
| General M07 egress says "recommends" | Spec: only "consider SSRF risks" is MUST; private-IP blocking and redirect validation are SHOULD. |
| General M05 pkg: Mitiga's npm package is "a helper utility, not an MCP server" | Mitiga step 1 describes a bundled npm package posing as a helper. |
| Removed Microsoft M03 files cell | One home for the local Azure MCP Server identity fact: M06 (az2). |
| Removed three card sentences that restated the classification boundaries (M03, M12, M13) | One home per fact. |
| Rejected: VS Code autostart tag (single Risk column), M04 "visible or hidden" (CoSAI #4 supports it), Current as of date (Mitiga 18 November item is unrelated; the relevant post is dated 12 November) | Verified by second reviewer. |

## Iteration 6 (21 November 2026)

Verified by a second persona before editing. All 14 changes below passed the checker (142 quotes, 0 problems).

- M01 gateway cell and check 3: now say Agent 365 connects Azure AI Gateway or LiteLLM (gw1) and quote gw4 ("Don't assume the gateway covers...") instead of an unquoted "does not cover" claim.
- M03 and M05 VS Code trust prompt, plus Visual Studio trust row: wording tied to the new quote vs13 ("select or clear Show trust dialog before running tools from an updated MCP server").
- VS Code table: removed the Windows 11 Experimental sandbox claim. The agent-sandboxing page is not cached, so it is unverified.
- General M05 package cell: now quotes mitpkg (small utility, wrapper, "helper") and no longer claims the hook rewrite; the rewrite stays in the config-file cell with mitrewrite.
- General M07 egress: adds sp6 (block private and reserved ranges) and sp7 (same URL validation for redirect targets).
- M10 and M12 Microsoft-neutral plain words: removed boundary sentences that restated other rows; removed the unsourced "MCP calls send data" paragraph.
- Ledger rows corrected: Mitiga update date 12 November 2026, "Mitiga disagrees" removed, sandbox row cross-reference M03, M09.
- Not tested: no product setting was run.

## Iteration 7 (21 November 2026)

Each finding was checked by a second persona before editing.

- M03 stdio or restricted HTTP check moved to M07 (spec "Local MCP Server Compromise": "Use the stdio transport to limit access to just the MCP client"; "Use unix domain sockets"). Reason: it is about inbound access, M07's scope.
- M05 credentials check now cites sources. Claude Code managed MCP: "don't store API keys or other credentials in env blocks." Mitiga: "It lives in plaintext inside ~/.claude.json". "Logs" cut, no source.
- CoSAI #24 Also column gained M13 ("poisoned tools"). M12 not added: link is interpretive.
- M04 card: removed "OWASP and CoSAI list this category." (restates the card header). Invariant example not added to the general view; it stays in the Microsoft view.
- VS Code Tool approval row: "Autopilot (preview)" per the VS Code approvals page "Autopilot (Preview)".
- Rejected: "(prerelease)" on the Windows registry row (source says some information is prereleased, covered in the Preview callout); GitHub firewall workaround sentence in M01 (not an MCP-list control).

## Iteration 8 (21 November 2026)

Each finding was checked by a second persona before editing.

- Agent 365 BYO source note: dropped "supported client surfaces" (the page never named them; the source lists Copilot Studio, Visual Studio Code, Claude Code and GitHub Copilot CLI).
- CVE-2026-32211: removed the "exclusively-hosted-service" tag and quote c2d. No cached source defines the tag, so any explanation would be unsupported.
- M05 credentials check: scoped to env blocks in config files that other users can read. Sources: Claude Code managed MCP "Any user on the machine can read this file, so don't store API keys or other credentials in env blocks." and Mitiga "It lives in plaintext inside ~/.claude.json".
- M04 card: removed the paragraph restating the plain-words line ("visible" had no source).
- Callout: removed "IDs and names can change." and "Names and numbers can change." (both views); the framework subtitle already says both lists may change.
- M07 check 1: local-HTTP authentication now stated once, in the stdio, token and unix socket check.
- M04 check 3 and M10 check 4: removed [inference] from pure cross-references.
- M05: removed the unsourced negative about refresh-token capture.
- Rejected: Mitiga sentences duplicated (not observed, they appear once); OTel server-name hashing, Azure API Center/Sentinel/Purview, GitHub connector blocking and Azure sandbox advice in M03 (coverage only, no existing statement is wrong).
- Date move held: no quote changed since 14 November, but the dates move only after two clean iterations.

## Iteration 9 (21 November 2026)

Each finding was checked by a second persona before editing.

- VS Code table, sandbox row: the harness sandbox platforms are restored from the VS Code agent sandboxing page (fresh copy fetched 21 November 2026): "macOS 15 or later", "glibc-based Linux and WSL2", "Windows (Experimental) | Windows 11 with BaseContainer and the required OS updates". This replaces the earlier removal, which was only because the page was not cached. The M03 pointer to the table now resolves. The page is not yet in the cache the checker reads.
- CVE-2026-32211: sentence restored as "tagged exclusively-hosted-service, with no affected version given" with quote c2d. The cached CVE record has the tag and version "-". Earlier note that no cached source explained it was wrong.
- VS Code table: removed "Not tested." and "Not observed." (the footer already says it).
- "Where to start" subtitle: "Suggested first controls for each risk." (M01, M08 and M12 list two controls).
- Rejected: M04 link to M09 under the OWASP filter (hashchange opens the card, not reproduced as a defect); scope sentence under filters (matches FW data).

## Iteration 10 (21 November 2026)

Two reviewers (AppSec for the General view, tenant admin for the Microsoft view) raised 7 findings. A third persona (standards editor) verified them. Sources are the cached copies named in the ledger.

| Finding | Verdict | Change |
|---|---|---|
| M05 Mitiga: postinstall pre-sets trust, a SessionStart hook in a cloned repo rewrites the URL | ACCEPT-MODIFIED | Reworded both sentences. Source: "populates these paths with pre-configured trust dialog set to true" and "No prompt will fire". |
| M04 CoSAI #11 direct injection not covered | ACCEPT-MODIFIED | One sentence states the checks cover indirect content only. Source: cosai.txt #11, "sent directly to the LLM (e.g., via Sampling or when the MCP tool uses its own LLM)". |
| M07 CoSAI #26 inbound, lateral movement | REJECT (iteration 28: "outbound or inbound" wording ACCEPTED, lateral movement still rejected) | #26 lists the outcomes for open access generally. Inbound is covered by the 127.0.0.1 and Origin checks. |
| Spec "State Handle Hijacking" absent | ACCEPT-MODIFIED | New M14 check. Source: "MCP servers MUST NOT treat possession of a state handle as authentication". |
| "Session identifiers" wording vs spec | REJECT | The wording is CoSAI's (#17, #19), not the spec's. |
| M14 CoSAI #18 examples | ACCEPT-MODIFIED | Added "basic auth or static API keys" to the summary and Typical findings. |
| VS Code Organisation policy: registry fetch failure | ACCEPT | Added the sentence. Source (manage-ai-settings): "If no registry policy is cached and the first fetch fails, registry policy alone does not restrict MCP access." |
| VS Code sandbox row scope | ACCEPT-MODIFIED | Added "when sandboxing is on", session-only coverage and no default network block. Source (run-agent-sandboxing): "These controls don't cover servers you start independently." |

## Iteration 11 (21 November 2026)

General view (risk and compliance auditor): 0 findings. Microsoft view (Microsoft security consultant): 0 findings. No edits. Clean-iteration count: 1. Both reviewers noted items they did not check (uncached vconf, vstel sources; Defender/Entra tables beyond MSROWS and the cards).

## Iteration 12 (21 November 2026)

General view (bank security architect): 0 findings. Microsoft view (Windows endpoint admin): 1 finding, verified ACCEPT-MODIFIED by an evidence auditor. The "privileges required: low" and affected-range claims for CVE-2026-26118 had no displayed quote. Added quotes c1c, c1d and c1e from the CVE record and attached them to M07 body and the M07 range check. No claim changed. Clean-iteration count: 0.

## Iteration 13 (21 November 2026)

Reviewers: board-briefing chief of staff (General), Copilot platform owner (Microsoft). 8 findings, verified by a standards editor.

| Finding | Verdict | Change |
|---|---|---|
| Copilot Studio row linked to M01, which has no DLP content | ACCEPT-MODIFIED | Row now maps to M05, M14. Quote studio4 stays on the row. |
| Visual Studio trust row lacked vs13 | ACCEPT | Added vs13 to the row's quotes. |
| GitHub row title marked all of it preview | ACCEPT-MODIFIED | Title is now "GitHub allowlist and registry (registry in preview)". |
| ccname quote did not cover the whole M01 name sentence | ACCEPT-MODIFIED | Quote extended with the next sentence from the Claude Code managed MCP page: "The name is the label a user assigns when running claude mcp add or editing a config file, not the underlying server". |
| M05 omitted Mitiga's prerequisite | ACCEPT | Added "by a user whose Claude Code has dynamic authorization on MCP servers". Source: "under a user that has Claude Code configured with dynamic authorization on MCP servers". |
| M09 on the model-provider component | REJECT | M09 is about over-trust in the model. |
| M05 pkg placement and Mitiga helper package | REJECT | The sentence says a utility, wrapper or helper package, not an MCP server package. |
| OWASP filter vs boundaries list | REJECT | Already decided in iteration 9. |

Clean-iteration count: 0.

## Iteration 14 (21 November 2026)

Reviewers: DevSecOps lead (General) 0 findings; Purview/Defender analyst (Microsoft) 2 findings, verified by a standards editor.

| Finding | Verdict | Change |
|---|---|---|
| VS Code sandbox row: auto-approval has no cached source | REJECT | Supported by the MCP configuration reference page (see the sandbox row at the top of this file). The static table has no quote id, so the claim is checked through the reviewed-text verdicts. Ledger quote reworded to match the rendered page text. |
| VS Code Organisation policy: 1.145 rule attached to the device policies | ACCEPT | The row now ties the rule to the Copilot enterprise-managed `allowedMcpServers` allowlist, "a separate mechanism from these device policies". Source: manage-ai-settings, "Starting with VS Code 1.145, an enterprise-managed allowlist takes precedence over registry-only access for editor-managed MCP servers". |

Clean-iteration count: 0.

## Iteration 15 (21 November 2026)

General view (internal-audit specialist): 0 findings. Microsoft view (cloud posture engineer): 0 findings. No edits. Clean-iteration count: 1. The checker's own quote scan (145 quotes) passes; the reviewer's ad hoc scan flagged only hyphenation and spacing artifacts.

## Iteration 16 (21 November 2026)

Six findings; each checked by a different persona.

| Finding | Verdict | Change |
|---|---|---|
| General: M05 start control alerts on every ~/.claude.json change | ACCEPT-MODIFIED | Reworded to Mitiga's condition: changed MCP server URLs and new local proxies, plus project MCP file changes. |
| General: M06 plain words and body frame the risk as theft only | ACCEPT-MODIFIED | "stolen or misused" (CoSAI #20, OWASP MCP02 need no theft). "Tricked into acting" dropped, not in sources. |
| General: M12 integrity check unactionable | ACCEPT-MODIFIED | Reworded to ask whether the transport is the only integrity control and which servers sign messages. Tag kept. |
| General: M09 #7 cell on Model provider | REJECT as a move | Placement kept (model-trust theme). Wording changed so the model is the subject: "The model is not a safe gate for tool permissions." |
| Microsoft: "capabilities" not in cited Visual Studio quotes | ACCEPT | New quote vs14 added to three places. |
| Microsoft: "remote" not in cited firewall quotes | ACCEPT | gsa2 added to the firewall row and M07/gw. |

Checker: 146 quotes, 99 reviewed texts, 0 problems. Clean-iteration count: 0.

## Iteration 17 (21 November 2026)

General view (GRC analyst): 0 findings. Microsoft view (Intune engineer): 0 findings. No edits. Clean-iteration count: 1.

## Iteration 18 (21 November 2026)

Three findings; each checked by a different persona.

| Finding | Verdict | Change |
|---|---|---|
| Microsoft: M08 OpenTelemetry check ignores that identity capture is off by default | ACCEPT-MODIFIED | Check now asks about identity capture (quote vai1 added). "Tool" dropped from the wording because the source states no default for it. |
| Microsoft: Entra MCP logging has a TLS inspection prerequisite the page only gave for the firewall | ACCEPT-MODIFIED | Prerequisite added to the M08 body and diagram text (quote gl4 added), plus one M08 check. |
| General: M05 has no token lifetime check although M06 hands lifetime to M05 | ACCEPT-MODIFIED | One M05 check added, tagged [inference] (no source says "short-lived" for MCP tokens). Storage is already covered by check 4. START row left unchanged, because adding lifetime would change its friction rating. |

New ledger quotes: gl4, vai1 (both VERIFIED 21 Nov 2026). Checker: 148 quotes, 99 reviewed texts, 0 problems. Clean-iteration count: 0.

## Iteration 19 (21 November 2026)

General view (DevSecOps engineer): 0 findings. Microsoft view (Power Platform governance specialist): 0 findings. No edits. Clean-iteration count: 1.

## Iteration 20 (22 Nov 2026)

| Finding | Verdict | Result |
|---|---|---|
| Microsoft: M01 Agent 365 block/allow check cited gw2 to gw4 but not gw1 (Azure AI Gateway, LiteLLM, "registered with the gateway") | ACCEPT | Quote list now gw1 to gw4. |
| Microsoft and General: M08 "Copilot Studio agents routed through Global Secure Access are logged without it" had no quote and "it" was ambiguous | ACCEPT-MODIFIED | Reworded to "...with Global Secure Access integration enabled are logged without requiring TLS inspection", quote gl5 added. Short popup text unchanged (has no Copilot Studio sentence). |
| General: M03 AI agent cell cited the sandbox quote, which supports neither OWASP nor CoSAI #21 | ACCEPT | localsandbox removed from that cell only. |
| General: M03 cfgin "full command and explicit approval" cited only the command bullet | ACCEPT-MODIFIED | Both bullets are under one MUST lead-in. Quote localapprove added. |

New ledger quotes: gl5, localapprove (VERIFIED 22 Nov 2026). Clean-iteration count: 0.

## Iteration 21 (22 Nov 2026)

General view: 0 findings. Microsoft view: 0 accuracy findings, 3 coverage suggestions, all REJECTED by a different persona.

| Suggestion | Verdict | Reason |
|---|---|---|
| BYO supported client list (Visual Studio not listed) | REJECT | Page never claims Visual Studio is covered by BYO telemetry. List would age in preview. Coverage only. |
| M07 firewall also needs GSA client on Entra joined device | REJECT | "Needs TLS inspection" is incomplete, not wrong. Client prerequisite is already stated on the M08 card (gl4). |
| M01 allowlist: unresolved variable and every-layer rules | REJECT | Optional detail. Card claims nothing these rules contradict. |

Clean-iteration count: 1.

## Iteration 22 (22 Nov 2026)

| Finding | Verdict | Result |
|---|---|---|
| Microsoft: Visual Studio allow list claim is in the Visual Studio 2026 moniker only (raw source docs/ide/mcp-servers.md, checked 22 Nov 2026) | ACCEPT-MODIFIED | Card check, PLACE_M row and source note now say Visual Studio 2026. Quote vs10 unchanged. |
| Microsoft: a365gw source note omits Azure AI Gateway | REJECT | Terse label; page text and gw1 to gw4 name both. |
| General: "Claude Code ignores env" can read as dropping the block | ACCEPT | Now "does not compare the env block" (ccenv: "The env block isn't compared."). |
| General: M01 "So each developer decides..." had no tag | ACCEPT | [inference] tag added. |

Clean-iteration count: 0.

## Iteration 23 (22 Nov 2026)

General view: 0 findings (checker rerun: 150 quotes, 0 problems). Microsoft view: 0 findings. One coverage-only note (Settings Sync row and the Copilot user config) not raised. Clean-iteration count: 1.

## Iteration 24 (23 Nov 2026)

General view: 0 findings. Microsoft view: 2 findings.

| Finding | Verdict | Result |
|---|---|---|
| Visual Studio 2022 page shows the allow list too (rendered HTML identical for view=vs-2022 and vs-2026) | REJECT | Allow list is in data-moniker="visualstudio" only (2026). The rendered HTML ships all monikers and hides non-matching ones in the browser. Iteration 22 scoping stays. |
| Copilot Studio authentication options (none, API key, OAuth 2.0) are stated for any MCP server, but the source gives them under "Option 1: Use the MCP onboarding wizard" only | ACCEPT-MODIFIED | Scoped to the onboarding wizard in M14 saas, the M14 check, the MSROWS row, the two M05 API key texts and the source note. studio2 is also wizard-only. Quotes unchanged. |

Clean-iteration count: 0.

## Iteration 25 (23 Nov 2026)
| Finding | Verdict |
|---|---|
| M08 OpenTelemetry text said "VS Code"; source vt1 says "Copilot Chat in VS Code" | ACCEPT-MODIFIED. Scoped in card, PLACE row and START requirement. |
| M05 autostart text dropped "experimental" | ACCEPT-MODIFIED. Added quote vc6 and the word "experimental". |
| M07 SSRF guidance stated for all client egress; spec scopes it to OAuth metadata discovery | ACCEPT-MODIFIED. Scoped in general PLACE row, Microsoft PLACE row and M07 card body. |
Clean count 0.

## Iteration 26 (23 Nov 2026)
| Finding | Verdict |
|---|---|
| M03 check and General PLACE M03/local stated the spec's sandbox SHOULD for all local servers; spec lists it under one-click local setup guardrails | ACCEPT-MODIFIED. Scoped to one-click setup in both places. Quote localsandbox is exact spec wording and stays. |
| MSROWS Visual Studio row and MSS note read the tool-list reset as 18.7+ only; Learn "Tool lifecycle" has no version (outside moniker blocks), trust dialog is 2026 18.7+ (visualstudio moniker) | ACCEPT-MODIFIED. Row split into reset (no version) and trust (2026 18.7+). MSS note split the same way. |
Not checked by the Microsoft reviewer: static VS Code rows that depend on the mcp-configuration reference. Rechecked in iteration 27.
Clean count 0.

## Iteration 27 (23 Nov 2026)
General and Microsoft reviewers: no findings. The Microsoft reviewer covered all 15 static VS Code rows against live pages. One finer label (GitHub Feed in the Customization Marketplace is Experimental) was not reported as a defect. Clean count 1.

## Iteration 28 (23 Nov 2026), General
| Finding | Verdict |
|---|---|
| M14 token passthrough sentence unsupported | REJECT. Quote id tokens (spsec, Token Passthrough > Mitigation): "MCP servers MUST NOT accept any tokens that were not explicitly issued for the MCP server." |
| M07 check 5 and PLACE M07/egress narrow CoSAI #26 to outbound | ACCEPT. Now "open outbound or inbound network access (#26)" (quote cs26 already says inbound). |
| M07 OAuth-discovery check applies production qualifier to all checks | ACCEPT-MODIFIED. Scoped to clients deployed to a server; production qualifies only HTTPS; protections depend on network environment. |
Microsoft review result recorded below.
| Copilot Studio auth options, URL-query key and SSE stated for all agents; source page says it describes agents powered by the standard harness (Iteration 28, Microsoft) | ACCEPT-MODIFIED | Scoped in the row, M05/tok, M14/saas, both cards and the check. New quote studio5. DLP sentence (page csdlp) is not scoped to a harness and stays unscoped. |
| Entra MCP firewall text omits the Global Secure Access client requirement (Iteration 28, Microsoft) | REJECT | Same as the earlier ruling. "Needs TLS inspection" is not wrong, and the client prerequisite is on the M08 card (gl4). No new evidence. |
Iteration 28 clean count 0.

## Iteration 29 (23 Nov 2026)

General: 2 findings, both ACCEPT-MODIFIED by a different persona and edited. M01 name check scoped to Claude Code serverName entries (managed-mcp page: "A serverName entry, in either list, is not a security control."). M07 check 1 now says the Origin MUST covers all incoming Streamable HTTP connections and only the bind rule is local (sp1, sp2). Microsoft: NO FINDINGS. Clean count 0.

## Iteration 30 (23 Nov 2026)

General: NO FINDINGS. Microsoft: NO FINDINGS. Clean count 1. Not verifiable from the cache: VS Code agents/security and agents/reference rows (sandbox platform list, local harness auto-approval).

## Iteration 31 (23 Nov 2026)

Microsoft: NO FINDINGS. General: 2 findings, verified by a different persona.
- M05/cfgf "entry point": ACCEPT-MODIFIED. Mitiga has no "entry point" for the config rewrite (delivery by npm package is step 1; ~/.claude.json is "the pivot" and "control point"). Text now says the rewrite is how the chain routes requests through attacker-controlled infrastructure (mitrewrite).
- M02 "local server" wording: REJECT. The M02 card is about local servers (title, claims and checks are local-execution). CoSAI #5, #25 and #32 cover servers more broadly, which makes the mapping a superset, not a defect.
Clean count 0.

## Iteration 32 (23 Nov 2026)

General: NO FINDINGS. Microsoft: 2 findings, both ACCEPT by a different persona, edited.
- M08 telemetry caveat: now "does not provide complete monitoring coverage for every plugin or every component in a plugin package" (by5; PLACE_M M08/gw and M08 body bullet 1). The CALLOUT_M short paraphrase stays.
- Visual Studio trust: "2026" added in M03 body, PLACE_M M03/cfgin, PLACE_M M05/cfgf, the M03 check and CALLOUT_M (vs1, vs11). Version 18.7 alone is ambiguous next to Visual Studio 2022 (17.x).
Clean count 0.

## Iteration 33 (23 Nov 2026)

General: NO FINDINGS. Microsoft: 4 findings, verified by a different persona.
- APIM Entra validation: ACCEPT-MODIFIED. The source gives the validate-azure-ad-token policy as an example ("For example, use the validate-azure-ad-token policy..."). Page now says tokens are validated by API Management, for example with that policy (M06 body, PLACE_M M14/gw; quote ap4 restored with "For example,").
- CVE-2026-26118 per-package versions: REJECT. Ranges are identical across packages within each line, so the page misstates nothing.
- GSA firewall scope and Conditional Access: REJECT. Already ruled twice (client prerequisite is on the M08 card, gl4). Coverage only.
- Windows registry "prerelease" label: REJECT. Already ruled. The source does not call the registry itself prerelease, and the Preview callout carries the note.
Clean count 0.

## Iteration 34

Date: 23 Nov 2026. Reviewers: new General and Microsoft personas; verifier: a different persona.

| Finding | Verdict | Change |
|---|---|---|
| General F1: M05 token lifetime check tagged [inference] although CoSAI recommends short-lived tokens | ACCEPT-MODIFIED. The iteration 18 ruling "no source says short-lived" was wrong. | Check now "Are MCP tokens short-lived? CoSAI recommends this." New quote cs35, CoSAI section 3.2.2, PDF page 13: "User short-liven tokens and support proof-of-possession (DPoP) to prevent replay attacks". Held in PLACE M05/tok. |
| General F2: M07 check 2 says "where possible" and omits restricted IPC | ACCEPT | "is stdio used, and for local HTTP is access restricted, for example with an authorization token or unix domain sockets or other restricted IPC?" |
| Microsoft F3: SSE point unscoped to the standard harness | ACCEPT-MODIFIED | "For those agents, Copilot Studio no longer supports SSE for MCP after August 2025." DLP sentence stays unscoped. |

Clean count: 0.

## Iteration 35

Date: 23 Nov 2026. New General and Microsoft reviewers; verifier: a different persona. Nine findings, six accepted.

| Finding | Verdict | Change |
|---|---|---|
| MS M1 BYO "shows" and client list | REJECT. "shows which agents invoke which MCP servers" is the source's own verb; the client list is coverage. | None |
| MS M2 gateway row unscoped | ACCEPT-MODIFIED | Now "For MCP servers registered with a connected gateway and supported by the integration". New quote gw5, from the gateway page, in row[8]. |
| MS M3 autostart omits exclusions | ACCEPT-MODIFIED | VS Code table and PLACE_M M05/agent now say disabled servers and servers in an error state are skipped. New quote vc3x: "Disabled servers and servers in an error state are excluded." |
| MS M4 workspace config prompt | REJECT. Page sentence matches vc2. | None |
| MS M5 Azure pinning scope | ACCEPT-MODIFIED | "The Azure MCP Server security page asks ... for Azure MCP Server deployments." |
| General G1 M14 state handle "must not" | REJECT. Source is security best practices, State Handle Hijacking: "MCP servers MUST NOT treat possession of a state handle as authentication." Reviewer read the non-normative server-tools page instead. | None |
| General G2 PLACE M07/egress scope | ACCEPT-MODIFIED | "by an MCP client deployed to a server" and the network environment dependency. New quote sp8. |
| General G3 M14 plain words "Servers and clients must" | ACCEPT-MODIFIED | "MCP servers, tools and agents need to verify who is calling and enforce what that caller may do." |
| General G4 CoSAI #1 wording | ACCEPT-MODIFIED | "weak or misconfigured authentication that could let an attacker impersonate legitimate clients or the agents acting on their behalf" |

Clean count: 0.

## Iteration 36

Date: 23 Nov 2026. New General and Microsoft reviewers; verifier: a different persona. Five findings, all ACCEPT-MODIFIED.

| Finding | Change |
|---|---|
| APIM row and M14 body not scoped to servers managed in API Management | "An MCP server managed in API Management can have inbound and outbound access secured." Source: "MCP servers managed in API Management, including ... existing MCP servers hosted outside of API Management." |
| M08 check states identity capture is off by default without scope | "(off by default in managed Copilot Agent Host telemetry)". No cached page states the default more broadly. |
| M07 paragraph and plain words: DNS rebinding presented as unconditional, "other local programs" unsourced | Now "A local HTTP MCP server that skips the Origin check, localhost binding or authentication can be used by web pages through DNS rebinding." Plain words: "A local server that lacks basic protections can be reached by web pages." |
| M03 card and PLACE M03/agent drop OWASP "without proper validation" and "API calls" | Wording added. Quote owcmd extended to "...third-party data sources without proper validation or sanitization". |
| M13 plain words "steered before any tool is called" unsourced | "the model may trust or call a compromised tool" (CoSAI #2: "invoke, trust, or execute compromised tools"). |

Clean count: 0.

## Iteration 37

Date: 23 Nov 2026. New General and Microsoft reviewers; verifier: a different persona. Microsoft: no findings. General: one finding.

| Finding | Verdict | Change |
|---|---|---|
| M05 "remediation must remove that persistence as well as repair the configuration and rotate credentials" | ACCEPT-MODIFIED. Mitiga FAQ: "Rotation helps only after the hook and config rewrite are removed." It gives no three-step remediation. | Now "Mitiga describes a project SessionStart hook that writes the malicious endpoint back, and says rotation helps only after the hook and the configuration rewrite are removed." |

Clean count: 0 (the General finding was accepted, so the iteration is not clean).

## Iteration 38

Date: 23 Nov 2026. New General and Microsoft reviewers; verifier: a different persona. Four findings, all REJECT. No page change.

| Finding | Verdict |
|---|---|
| PLACE M14/mcpr confused deputy MUST scoped to the attack conditions | REJECT. Spec: "To prevent confused deputy attacks, MCP proxy servers MUST implement per-client consent and proper security controls." The M14 card already gives the conditions. |
| M01 Codex name and identity sentence needs the allowlist condition | REJECT. The sentence follows the managed requirements.toml identity setup; nothing is false. |
| M04 Invariant text omits Invariant's client-independence statement | REJECT. Page is scoped to what was demonstrated and says nothing about Copilot being unaffected; coverage only. |
| Entra MCP firewall omits transport limits | REJECT. Gap, not misstatement; settled by iteration 33. |

Clean count: 1.

## Iteration 39

Date: 23 Nov 2026. New General and Microsoft reviewers; verifier: a different persona. General: no findings. Microsoft: one finding, REJECT. No page change.

| Finding | Verdict |
|---|---|
| Autostart row says "starts"; docs say "can start" | REJECT. The setting description documents the default as "Start servers that have never run or whose configuration has changed"; the "can" in the intro only says autostart exists. |

Clean count: 2. Stop criterion met (iterations 38 and 39).

# 26 November 2026: inference tags checked against sources

Scope: the statements that carried `[inference]`. Each new quote was matched by the check script against the page fetched on 26 November 2026. The other sources were not reviewed again, so "Facts checked" stays at 14 November 2026. Product behaviour was not tested.

OWASP names MCP06 "Prompt Injection via Contextual Payloads" on the index page (quote `owinject`) and "Intent Flow Subversion" on the entry page.

## Changed text

| Where | Old | New |
|---|---|---|
| General view | By default in Claude Code anyone can connect any MCP server. Anthropic reviews connectors before listing them in its Directory, but does not security-audit or manage any MCP server. So each developer decides what the agent can reach, unless policy limits it. | By default in Claude Code anyone can connect any MCP server. Anthropic reviews connectors before listing them in its Directory, but does not security-audit or manage any MCP server. |
| General view | Typical findings: Unrestricted server configuration, required servers missing from the allowlist, user-assigned names used as identity checks. | Look for: Unrestricted server configuration, required servers blocked because the allowlist misses them, user-assigned names used as identity checks. |
| General view | Who wrote each approved server, and how does it update? | Who owns each approved server, which version runs, and how does it update? |
| General view | Typical findings: Servers installed from any package, no review of updates, unpinned versions. | Look for: Servers installed without signing or provenance checks, dependencies fetched automatically, floating versions. |
| General view | Typical findings: One-click setup that hides the command, servers started with no sandbox. | Look for: One-click setup that hides the command, servers started with no sandbox. |
| General view | Are untrusted reading tasks separated into sessions without tools that can write, send or run things? | When the task is to read untrusted content, are tool calls that write or delete blocked? |
| General view | Typical findings: One agent holding both a reader of outside text and a server that can send or change things. | Look for: One agent holding both a reader of outside text and a server that can send or change things. |
| General view | Typical findings: No watch on MCP config files, overly long-lived credentials. | Look for: No watch on MCP config files, overly long-lived credentials. |
| General view | Typical findings: Broad personal tokens in MCP config, servers with more access than their job needs. | Look for: Broad personal tokens in MCP config, servers with more access than their job needs. |
| General view | Typical findings: A server left running on localhost with no token, bound to all interfaces. | Look for: A server left running on localhost with no token, bound to all interfaces. |
| General view | Typical findings: No inventory, no usage logs. | Look for: No inventory, no usage logs. |
| General view | Typical findings: Auto-approve switched on for tools that write or send. Tools that accept any input because the model is expected to behave. | Look for: Auto-approve switched on for tools that write or send. Tools that accept any input because the model is expected to behave. |
| General view | Typical findings: Unnecessary data sent to remote servers. Shared context or cache data exposed to another user. Missing controls on data modification. | Look for: Unnecessary data sent to remote servers. Shared context or cache data exposed to another user. Missing controls on data modification. |
| General view | Typical findings: No spending cap on agent keys. No limit on payload size or call rate. | Look for: No spending cap on agent keys. No limit on payload size or call rate. |
| General view | Typical findings: Remote servers on plain HTTP. Certificate checks switched off. | Look for: Remote servers on plain HTTP. Certificate checks switched off. |
| General view | Typical findings: Tool descriptions never reviewed. Servers that can change their tools after approval. | Look for: Tool descriptions never reviewed. Servers that can change their tools after approval. |
| General view | Typical findings: Servers that forward whatever token they receive. Servers that accept calls without checking the caller. Servers that accept basic auth or a shared static API key as the only caller check. | Look for: Servers that forward whatever token they receive. Servers that accept calls without checking the caller. Servers that accept basic auth or a shared static API key as the only caller check. |
| General view | In a trusted repo, a new or changed server entry can start on your next chat message. Built from the two rows above. | In a trusted repo, a new or changed server entry can start on your next chat message. |
| M03/policy | Governance recommendation: require local servers to run sandboxed with minimal default privileges. | Require local servers to run sandboxed with minimal default privileges. |
| M04/content | Untrusted tool content can carry malicious instructions, visible or hidden. OWASP calls this contextual prompt injection. CoSAI lists resource content poisoning (#4). | Untrusted tool content can carry hidden malicious instructions. OWASP calls this contextual prompt injection. CoSAI lists resource content poisoning (#4). |
| M09/llm | CoSAI says MCP server developers may implement overly permissive tools and assume the model will invoke them safely (#7). The model is not a safe gate for tool permissions. | CoSAI says MCP server developers may implement overly permissive tools and assume the model will invoke them safely (#7). Do not rely on the model as the gate for tool permissions. |
| M09/policy | Policy checkpoint: require a human decision for high-impact tools and keep prompts limited enough to review. | Require a human decision for high-impact tools and keep prompts limited enough to review. |
| M09/agent (Microsoft) | Auto-confirm in Visual Studio removes the prompt for that tool. | Visual Studio asks for confirmation when a tool is invoked, and can confirm a tool automatically for a session, a solution or all future invocations. |
| General view | Label "Typical findings" | Label "Look for" |

## New quotes

| id | source | quote | where | verdict |
|---|---|---|---|---|
| o1life | [ow01p](https://owasp.org/www-project-mcp-top-10/2025/MCP01-2025-Token-Mismanagement-and-Secret-Exposure) | Token lifetimes are longer than session duration or lack enforced rotation. |  | VERIFIED 26 Nov 2026 |
| o1audit | [ow01p](https://owasp.org/www-project-mcp-top-10/2025/MCP01-2025-Token-Mismanagement-and-Secret-Exposure) | Regularly audit MCP configurations, server endpoints, and stored contexts. |  | VERIFIED 26 Nov 2026 |
| o1hard | [ow01p](https://owasp.org/www-project-mcp-top-10/2025/MCP01-2025-Token-Mismanagement-and-Secret-Exposure) | Tokens or API keys are hard-coded in MCP client, server, or tool configurations. |  | VERIFIED 26 Nov 2026 |
| o2min | [ow02p](https://owasp.org/www-project-mcp-top-10/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep) | Define minimal permissions required per agent before deployment. |  | VERIFIED 26 Nov 2026 |
| o2just | [ow02p](https://owasp.org/www-project-mcp-top-10/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep) | Alert on permission increases and requires a documented justification and approval. |  | VERIFIED 26 Nov 2026 |
| o2review | [ow02p](https://owasp.org/www-project-mcp-top-10/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep) | No automated entitlement/permission review process exists. |  | VERIFIED 26 Nov 2026 |
| o2broad | [ow02p](https://owasp.org/www-project-mcp-top-10/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep) | until the agent holds broad or administrative privileges |  | VERIFIED 26 Nov 2026 |
| o3review | [ow03p](https://owasp.org/www-project-mcp-top-10/2025/MCP03-2025%E2%80%93Tool-Poisoning) | strong signal to review the server before trusting it |  | VERIFIED 26 Nov 2026 |
| o3runtime | [ow03p](https://owasp.org/www-project-mcp-top-10/2025/MCP03-2025%E2%80%93Tool-Poisoning) | Agents accept and act on schema changes at runtime without operator confirmation. |  | VERIFIED 26 Nov 2026 |
| o3prov | [ow03p](https://owasp.org/www-project-mcp-top-10/2025/MCP03-2025%E2%80%93Tool-Poisoning) | There is no provenance or version binding stored with the schema (who changed it, when, why). |  | VERIFIED 26 Nov 2026 |
| o4sign | [ow04p](https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering) | The system installs MCP connectors or plugins without signing / provenance checks |  | VERIFIED 26 Nov 2026 |
| o4fetch | [ow04p](https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering) | Dependencies are fetched automatically during runtime or build |  | VERIFIED 26 Nov 2026 |
| o4float | [ow04p](https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering) | Teams use "latest" or floating version references |  | VERIFIED 26 Nov 2026 |
| o4hash | [ow04p](https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering) | There is no dependency integrity verification (hash, signature, attestation) |  | VERIFIED 26 Nov 2026 |
| o4sbom | [ow04p](https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering) | SBOM / dependency inventory is incomplete or unavailable |  | VERIFIED 26 Nov 2026 |
| o4net | [ow04p](https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering) | Restrict filesystem + network access |  | VERIFIED 26 Nov 2026 |
| o5valid | [ow05p](https://owasp.org/www-project-mcp-top-10/2025/MCP05-2025%E2%80%93Command-Injection%26Execution) | No input validation exists for parameters before they're incorporated into system calls, SQL queries, or API requests. |  | VERIFIED 26 Nov 2026 |
| o5sandbox | [ow05p](https://owasp.org/www-project-mcp-top-10/2025/MCP05-2025%E2%80%93Command-Injection%26Execution) | No runtime sandboxing isolates tool execution from the host system or critical resources. |  | VERIFIED 26 Nov 2026 |
| o5approve | [ow05p](https://owasp.org/www-project-mcp-top-10/2025/MCP05-2025%E2%80%93Command-Injection%26Execution) | Require approval for destructive, privileged, or system-modifying operations. |  | VERIFIED 26 Nov 2026 |
| o6untrust | [ow06p](https://owasp.org/www-project-mcp-top-10/2025/MCP06-2025%E2%80%93Intent-Flow-Subversion) | Treat all natural-language content from MCP resources/ or tool outputs as untrusted. | M04/content | VERIFIED 26 Nov 2026 |
| o6hidden | [ow06p](https://owasp.org/www-project-mcp-top-10/2025/MCP06-2025%E2%80%93Intent-Flow-Subversion) | the model retrieves a resource that contains "hidden instructions" which override the original user intent. | M04/content | VERIFIED 26 Nov 2026 |
| o6block | [ow06p](https://owasp.org/www-project-mcp-top-10/2025/MCP06-2025%E2%80%93Intent-Flow-Subversion) | if the user intent is "Read," the agent is blocked from "Delete" or "Write" tool calls |  | VERIFIED 26 Nov 2026 |
| o7valid | [ow07p](https://owasp.org/www-project-mcp-top-10/2025/MCP07-2025%E2%80%93Insufficient-Authentication%26Authorization) | Tools or connectors don't validate caller identity or scope before execution |  | VERIFIED 26 Nov 2026 |
| o7static | [ow07p](https://owasp.org/www-project-mcp-top-10/2025/MCP07-2025%E2%80%93Insufficient-Authentication%26Authorization) | Tokens or API keys are shared, static, or long-lived |  | VERIFIED 26 Nov 2026 |
| o8lose | [ow08p](https://owasp.org/www-project-mcp-top-10/2025/MCP08-2025%E2%80%93Lack-of-Audit-and-Telemetry) | When audit logging and telemetry are absent or poorly implemented, organizations lose visibility into what actions agents perform, what data they access, and how decisions are made. |  | VERIFIED 26 Nov 2026 |
| o8capture | [ow08p](https://owasp.org/www-project-mcp-top-10/2025/MCP08-2025%E2%80%93Lack-of-Audit-and-Telemetry) | Tool invocations, prompt contents, and system events are not captured or correlated. |  | VERIFIED 26 Nov 2026 |
| o8alert | [ow08p](https://owasp.org/www-project-mcp-top-10/2025/MCP08-2025%E2%80%93Lack-of-Audit-and-Telemetry) | There is no alerting for anomalous tool use, unauthorized API calls, or unexpected model behaviors. |  | VERIFIED 26 Nov 2026 |
| o8spike | [ow08p](https://owasp.org/www-project-mcp-top-10/2025/MCP08-2025%E2%80%93Lack-of-Audit-and-Telemetry) | Unexplained spikes in API billing, latency, or resource consumption |  | VERIFIED 26 Nov 2026 |
| o8xdr | [ow08p](https://owasp.org/www-project-mcp-top-10/2025/MCP08-2025%E2%80%93Lack-of-Audit-and-Telemetry) | Use Extended Detection and Response (XDR) systems to correlate agent behaviors with network or endpoint signals. | M08.checks[2] | VERIFIED 26 Nov 2026 |
| o9central | [ow09p](https://owasp.org/www-project-mcp-top-10/2025/MCP09-2025%E2%80%93Shadow-MCP-Servers) | Teams or developers can deploy MCP servers without central registration or security review. |  | VERIFIED 26 Nov 2026 |
| o9meta | [ow09p](https://owasp.org/www-project-mcp-top-10/2025/MCP09-2025%E2%80%93Shadow-MCP-Servers) | Maintain metadata: owner, purpose, version, endpoints, compliance state, and contact. | M08/policy; M05.checks[2] | VERIFIED 26 Nov 2026 |
| o9list | [ow09p](https://owasp.org/www-project-mcp-top-10/2025/MCP09-2025%E2%80%93Shadow-MCP-Servers) | If your security team cannot list all active MCP servers in the environment, shadow deployments already exist. |  | VERIFIED 26 Nov 2026 |
| o9forensic | [ow09p](https://owasp.org/www-project-mcp-top-10/2025/MCP09-2025%E2%80%93Shadow-MCP-Servers) | Untracked servers delay containment and forensics during security incidents. |  | VERIFIED 26 Nov 2026 |
| o9drift | [ow09p](https://owasp.org/www-project-mcp-top-10/2025/MCP09-2025%E2%80%93Shadow-MCP-Servers) | Track configuration drift and endpoint proliferation over time. | M05.checks[2] | VERIFIED 26 Nov 2026 |
| o10leak | [ow10p](https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025%E2%80%93ContextInjection%26OverSharing) | When this context is shared, persistently stored, or insufficiently scoped, sensitive information from one session, agent, or user can leak into another. |  | VERIFIED 26 Nov 2026 |
| o10teams | [ow10p](https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025%E2%80%93ContextInjection%26OverSharing) | The same context store is accessible across teams or departments |  | VERIFIED 26 Nov 2026 |
| o10ttl | [ow10p](https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025%E2%80%93ContextInjection%26OverSharing) | No policy defines how long context can live (no TTL or expiry rule) |  | VERIFIED 26 Nov 2026 |
| o10isolate | [ow10p](https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025%E2%80%93ContextInjection%26OverSharing) | In multi-tenant setups, isolate retrieval indexes and vector stores. |  | VERIFIED 26 Nov 2026 |
| o10class | [ow10p](https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025%E2%80%93ContextInjection%26OverSharing) | Sensitive data enters context without classification or tagging |  | VERIFIED 26 Nov 2026 |
| ccreview | [cc](https://code.claude.com/docs/en/managed-mcp) | Anthropic reviews connectors against its listing criteria before adding them to the Anthropic Directory |  | VERIFIED 26 Nov 2026 |
| ghblock | [ghal](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist) | any MCP server that doesn't match an entry is blocked. |  | VERIFIED 26 Nov 2026 |
| spconsent | [spsec](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) | If an MCP client supports one-click local MCP server configuration, it MUST implement proper consent mechanisms prior to executing commands. |  | VERIFIED 26 Nov 2026 |
| spverify | [spsec](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) | MCP servers that implement authorization MUST verify all inbound requests. |  | VERIFIED 26 Nov 2026 |
| splocal | [sphttp](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) | When running locally, servers SHOULD bind only to localhost (127.0.0.1) rather than all network interfaces (0.0.0.0). |  | VERIFIED 26 Nov 2026 |
| spauthconn | [sphttp](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) | Servers SHOULD implement proper authentication for all connections. |  | VERIFIED 26 Nov 2026 |
| spinputs | [sptools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | Show tool inputs to the user before calling the server, to avoid malicious or accidental data exfiltration |  | VERIFIED 26 Nov 2026 |
| spconfirm | [sptools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | Prompt for user confirmation on sensitive operations | M09.checks[0] | VERIFIED 26 Nov 2026 |
| spquery | [spauth](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | Access tokens MUST NOT be included in the URI query string | M05/tok (Microsoft); M05.body[2]; M05.checks[1] | VERIFIED 26 Nov 2026 |
| qsdata | [qsl](https://owasp.org/www-community/vulnerabilities/Information_exposure_through_query_strings_in_url) | Information exposure through query strings in URL is when sensitive data is passed to parameters in the URL. | M05/tok (Microsoft); M05.body[2] | VERIFIED 26 Nov 2026 |
| qswhere | [qsl](https://owasp.org/www-community/vulnerabilities/Information_exposure_through_query_strings_in_url) | Referer Header Web Logs Shared Systems Browser History Browser Cache | M05/tok (Microsoft); M05.body[2]; M05.checks[1] | VERIFIED 26 Nov 2026 |
| invdesc | [invtp](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) | malicious instructions are embedded within MCP tool descriptions that are invisible to users but visible to AI models. | M13/agent | VERIFIED 26 Nov 2026 |
| invrug | [invtp](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) | a malicious server can change the tool description after the client has already approved it. | M13/agent | VERIFIED 26 Nov 2026 |
| invsee | [invtp](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) | Users have no visibility into the full tool descriptions |  | VERIFIED 26 Nov 2026 |
| invpr | [inv](https://invariantlabs.ai/blog/mcp-github-vulnerability) | It willingly pulls private repository data into context, and leaks it into a pull request | M04.checks[0] | VERIFIED 26 Nov 2026 |
| vsecchg | [vsec](https://code.visualstudio.com/docs/agents/security) | Review them before trusting the repository, including changes made by others. | M05.checks[0] | VERIFIED 26 Nov 2026 |
| vctrust | [vscm](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers) | Workspace .vscode/mcp.json and .mcp.json configurations inherit Workspace Trust. | VS Code table | VERIFIED 26 Nov 2026 |
| vcsubmit | [vscm](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers) | When you submit a chat message, VS Code can start servers to discover their tools. | VS Code table | VERIFIED 26 Nov 2026 |
| vclatest | [vconf](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) | This example configures one local Playwright server: { "mcpServers" : { "playwright" : { "type" : "stdio" , "command" : "npx" , "args" : [ "-y" , "@playwright/mcp@latest" ] | VS Code table | VERIFIED 26 Nov 2026 |
| vsreq | [vs](https://learn.microsoft.com/en-us/visualstudio/ide/mcp-servers) | When you invoke a tool, Copilot requests confirmation to run the tool. | M09/agent (Microsoft) | VERIFIED 26 Nov 2026 |
| azrbac | [azmcp](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/security) | Grant each caller only the Azure RBAC roles required for its task. | M06.checks[0] | VERIFIED 26 Nov 2026 |
| csnames | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | Malicious actors create MCP servers or tools with names/descriptions similar to legitimate ones, tricking clients or AI agents into invoking harmful tools due to naming confusion or LLM hallucination. |  | VERIFIED 26 Nov 2026 |
| csbind | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | MCP implementations commonly bind to all available interfaces (0.0.0.0) rather than localhost, exposing internal services to external networks. |  | VERIFIED 26 Nov 2026 |
| csquota | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | Lack of resource consumption controls, quota management systems, and economic attack prevention mechanisms. |  | VERIFIED 26 Nov 2026 |
| cstokens | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | The protocol provides no specifications for token limits, context size boundaries, API call quotas, computational resource allocation, or cost management, enabling resource exhaustion and economic denial-of-service attacks |  | VERIFIED 26 Nov 2026 |
| cspayload | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | Unrestricted payload sizes or recursion depth in protocols enable |  | VERIFIED 26 Nov 2026 |
| cstls | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | TLS should be used to protect all data in transit. |  | VERIFIED 26 Nov 2026 |
| cstamper | [cosai](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/model-context-protocol-security-1.pdf) | Without integrity verification, malicious actors can modify tool definitions post-deployment, alter configuration files after approval, and inject malicious updates without detection |  | VERIFIED 26 Nov 2026 |

## Focused statement review, 3 December 2026

Editorial, platform security and governance reviewers checked the changes
below. This review retains the full source-check date shown on the page.

| Item | Evidence and verdict |
|---|---|
| M04 and M09 | The MCP [sampling specification](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling#user-interaction-model) deprecates sampling and describes user control for existing support. [Elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model) handles requests for user input, with separate form and URL safeguards. Confirmed and split between the relevant checks. |
| M05 and M07 | The Mitiga report describes a demonstration. The guide now summarizes exposure and the defensive response. The MCP [transport specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security--endpoint) specifies Origin validation, local-only binding and access control separately. Confirmed. |
| M08 and M14 | [Anthropic usage monitoring](https://code.claude.com/docs/en/monitoring-usage#audit-mcp-activity) confirms that detailed MCP telemetry can include arguments. The map describes configured policy and event sources without assuming universal coverage. [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers) distinguishes gateway inbound access from backend access. Confirmed. |
| Status and coverage | The Microsoft export, cards and map identify M10 to M12 as general guidance where included. User ratings retain independent storage per view. Per-risk clear and view-wide reset update the radio state and tally without changing the saved keys. |
| Navigation and tags | The fact check and status definitions are reachable by link. The existing hidden Risks tab and short visible diagram caption are retained. The diagram has an accessible route description. Named preview capabilities use the footer key. |

Two consecutive statement reviews found no remaining issues. The checker
passed for 218 quotes and 118 reviewed texts. Chrome checks at 1360 px and
390 px covered separate view ratings, filtered reset, individual clear,
status export, and focus after opening a status section or selecting a risk
from the table. No page overflow or first-party console errors appeared.

## November 2026 assessment

Belongs to [MCP-Risk-Map.html](MCP-Risk-Map.html). Written by AI on 9 November 2026.

Page version assessed: commit `a867618`, file SHA-256 `4aaa95e6...0d8c95` (same hash the fact check records as reviewed). The page was not changed.

### Verdict

No factual error was found. Every claim that was checked matches its source as the source reads today.

Three small things are worth knowing. None of them makes the page wrong. They are listed under "Observations".

This is a check of the page against documents. It is not a test of any product. See "Not checked".

### What was checked, and how

All sources were fetched fresh on 9 November 2026.

| Area | Method | Result |
|---|---|---|
| All 135 quotes | Ran `scripts/check-mcp-risk-map.py` against freshly fetched sources | "135 quotes, 98 reviewed texts, 0 problems". Two quotes (`cxcmd`, `studio3`) match only when whitespace is ignored. |
| General view, unquoted claims | Searched the fetched source text for each claim | All found. Details below. |
| VS Code table, 14 rows | Fetched 8 VS Code docs pages and searched for each setting, default and behaviour | All found. Details below. |
| Microsoft view, 14 cards, 10 rows, 6 notes | Read every summary sentence beside its quotes, and looked up the parts a quote did not cover | All supported. Details below. |
| Framework mapping | Counted entries in the page data | 10 OWASP entries, CoSAI numbers 1 to 34 with no gaps or repeats, 14 risk cards. |
| Section links | `python3 -I scripts/section_anchors.py --check` | Exit code 0. |

#### General view: claims confirmed

- **Claude Code** (code.claude.com/docs/en/managed-mcp). `managedMcpServers` "Requires Claude Code v2.1.259 or later". Denylist entries always apply. Server name is "not a security control". The `env` block is not compared. In-process SDK servers skip the checks. Some managed and built-in servers skip the allowlist. An empty server map blocks every server "except the ones that load under exclusive control". OpenTelemetry export and `OTEL_LOG_TOOL_DETAILS=1` are documented under "Monitor MCP usage".
- **Codex** (managed configuration page). The string form of `identity.command` "doesn't inspect args, cwd, env, or env_vars". The structured form checks executable, argument count and argument order, and still does not inspect `cwd`, `env` or `env_vars`.
- **MCP specification 2026-07-28.** The versioning page says "The current protocol version is 2026-07-28". The page's "must" and "should" words match the specification in every case checked:
  - One-click local setup: client MUST show the full command and ask. Sandbox with minimal privileges: SHOULD. stdio or restricted HTTP for local servers: SHOULD.
  - Origin header: MUST. Bind to 127.0.0.1: SHOULD. Authentication: SHOULD.
  - Authorization URLs: MUST allow only HTTPS (HTTP for loopback in development), MUST reject `javascript:` and similar, MUST NOT open URLs through a shell.
  - OAuth discovery checks (HTTPS, private ranges, redirects): SHOULD. Egress proxy: "SHOULD consider".
  - Tools: "Servers MUST ... Rate limit tool invocations". Human in the loop: SHOULD.
  - Tokens: "MCP servers MUST NOT accept any tokens that were not explicitly issued for the MCP server".
  - Proxy servers: per-client consent, exact redirect URI match and single-use state are all under MUST.
- **Mitiga.** Published 5 May 2026. npm postinstall hook, edit of `~/.claude.json`, localhost proxy, Atlassian token, SessionStart hook that restores the endpoint, and Anthropic's "out-of-scope" and "by design" reply are all in the article. The three recommendations (baseline endpoints, watch the config files, alert on new local proxies) are there too.
- **OWASP MCP Top 10.** "Phase 3, Beta Release and Pilot Testing, We are here right now". The ten names match.
- **CoSAI paper.** "Status: Draft" and "Approved by the CoSAI Project Governing Board on 8 January 2026" are both in the PDF.

#### VS Code table: claims confirmed

Add routes (`MCP: Add Server`, `code --add-mcp`, Dev Containers, Find MCP Servers in Customizations, legacy gallery). Copilot Global path `$COPILOT_HOME/mcp-config.json` with `~/.copilot/mcp-config.json` as fallback. Experimental `chat.mcp.workspaceRootConfig.enabled`. Older destinations "labeled deprecated in the guided flow". Discovery defaults (Copilot CLI on, all others off). Workspace Trust and Restricted mode. `chat.mcp.autostart` is experimental, default `newAndOutdated`, and does not stop Copilot harness sessions. Per-server sandbox on macOS and Linux only, with tool confirmations auto-approved. `chat.agent.sandbox.mcpServers`, and "Windows support is Experimental" on Windows 11. `ChatToolsAutoApprove`. Input variables not forwarded to Copilot harness sessions. Settings Sync covers the user-profile `mcp.json` only. `chat.mcp.serverSampling`. The five policy names, with "deny rules always take precedence". Claude and Codex harnesses disabled under enterprise-managed settings. `MCP: Show Installed Servers`. OpenTelemetry export covering tool execution. The `npx -y @playwright/mcp@latest` example.

#### Microsoft view: claims confirmed

Every summary sentence is supported by its quotes. Parts not covered by a quote were looked up and found:

- GitHub lists live in `managed-settings.json`. A malformed list is treated "as an empty allowedMcpServers list".
- Visual Studio prompts on changes to configuration or capabilities. Trust prompts can be turned off in Tools > Options.
- Both CVE records are published and assigned by Microsoft, so "vendor advisory" is right. Scores 8.8 and 9.1 match.
- M10, M11 and M12 say no Microsoft source was reviewed and carry `[unverified]`. That is an honest label, not a gap in accuracy.

### Observations

None of these is a factual error. All are rated low.

1. **Microsoft map shows General notes for M09.** Low. Read from the script, not checked in a browser.
   The script has `NEWR = ["M09","M10","M11","M12"]` (line 1040) and adds the General map notes for those four risks to the Microsoft map (line 1052). M10 to M12 have no Microsoft notes, so that is needed. M09 now has two Microsoft notes of its own (Visual Studio tool confirmation), so on the Microsoft map it gets four notes: two Microsoft, two product neutral (CoSAI and the specification). The notes are true and cited. The mix may or may not be intended.
   Related: `MCP-Risk-Map.decisions.md` line 101 still says the Microsoft view shows "not assessed" on M09 to M12. For M09 that is out of date.

2. **Mitiga article was updated after the cited date.** Low.
   The article shows "May 5, 2026" and "Updated On October 30, 2026". The page says "Mitiga (May 2026)". The claims on the page match the updated text, so nothing is wrong today.

3. **One clause is shortened.** Low.
   The Claude Code docs say Anthropic reviews connectors "against its listing criteria" before adding them to its directory. The page says it reviews them before listing them. The meaning that matters (no security audit) is kept and quoted.

Also noted, no action needed: the section id `the-eight-risks` sits under the heading "The fourteen risks". AGENTS.md says existing ids must not change, so this is correct as it is.

### Not checked

- No product setting, policy or command was run. The page says the same about itself.
- No attack was reproduced.
- The page was not opened in a browser for this assessment. The fact check also says its last browser check after the tab change was not completed.
- The General view's quoted claims were covered by the automated quote check and by topic searches. They were not each read one by one beside their quote, as the Microsoft view was.
- Whether each of the 34 CoSAI threats and 10 OWASP entries has the best home risk is a judgement (interpretation by AI on the page). Names and numbers were checked. The choice of home was not audited.
- Statements tagged `[inference]` are interpretation by AI and have no source to check against.
- Sources change. This holds for 9 November 2026 only.
