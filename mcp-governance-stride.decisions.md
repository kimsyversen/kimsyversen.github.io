# MCP governance STRIDE and DREAD model: decisions

1. Scope: the architecture on mcp-governance-microsoft-interactive.html only. Reason: the user asked for that page plus SC-500.
2. Method: STRIDE per element. External entities get S and R. Processes get all six. Data stores get T, R, I, D. Data flows get T, I, D. Clarified 2026-11-12: store R is selected for approval/change/audit history, not a universal store rule. Matrix checks establish enumeration only.
3. Elements: EE1 Developer, EE2 M365 Copilot user, EE3 Requester and approver, EE4 Unapproved or malicious server (named E1 to E4 until 2026-11-12), P1 to P6, DS1 to DS3 (named D1 to D3 until 2026-11-12), F1 to F5. Reason: each maps to a box or arrow on the page.
4. Trust boundaries TB0 to TB7 follow the page's zones. F5 (bypass) is drawn as a red dashed edge because blocking it is the page's central control.
5. DREAD: 1 to 10 per factor, mean of five, one decimal. Bands: High 6 or above, Medium 4 or above, Low below 4. Reason: the first bands (7 and 4) gave 1 High, which hid differences. Bands changed once, before reading results by hand.
6. Scores are AI estimates, not observed. Every threat is `[inference]`. Reason: AGENTS.md evidence rules.
7. SC-500: mapped to skill names in the official study guide (page last updated 2026-05-13, read 2026-11-12; an earlier note said 2026-07-31, which the live page does not show), mostly skill 3.1 (AI security). Threats whose fix is a GitHub, VS Code, Intune or Power Platform setting are flagged `outside SC-500` (14 threats on 2026-12-09; an earlier undated note said 7).
8. Output format: .drawio for the diagram, .tsv for the register, .dfd.xml for a single-page import. Reason: tsv opens in a spreadsheet; drawio is what the user asked for.
9. Superseded by the web-page request below: originally not indexed. The page is now index entry 12. Publishing from `master` remains the owner's separate action.

## Evidence levels (2026-11-12)
- Decision: each threat is `exploited`, `disclosed` or `theoretical`. Reason: the goal asked for threats that are not theoretical only, so the page must show which ones have a public record and not hide the rest.
- Decision: only two records count as exploited (CISA KEV entry, vendor-confirmed backdoor). CVEs and researcher demos stay `disclosed`. Reason: a fixed vulnerability is not proof of attacks.
- Decision: records from other products (LiteLLM, Cursor, mcp-remote) are mapped by failure type and say so in the fact check. Reason: they show the failure class is real, not that this architecture is hit.
- Decision: two threats added (T3 package backdoor, E3 local tool runs untrusted input). Reason: real incidents had no matching row. At the time the ids were P2-T and P2-E, split into P2-Ta/P2-Tb and P2-Ea/P2-Eb; since the renumbering they are T2/T3 and E2/E3.
- Superseded by the verification review below: DREAD originally rose by a fixed rule where a record existed. Cross-product evidence does not establish those factors for this design.


## Register box height (2026-11-12)
Chose a height computed from the text in each row over a fixed 30 px per row, because draw.io clips a table in a fixed-height box and hid rows 41 to 73. Flow labels get a white background so lines do not run through them.

## Threat ids by STRIDE letter (2026-11-12)

- Decision: threat ids are the STRIDE letter plus a number, counted in element order (E1 to F5): S1 to S10, T1 to T15, R1 to R13, I1 to I15, D1 to D14, E1 to E7. Reason: the owner asked for it. The old ids (element plus letter, such as P4-S) are gone from the data and notes.
- Superseded 2026-11-12: threat ids D1 to D14 clashed with data stores D1 to D3. The owner had the stores renamed DS1 to DS3.
- Superseded 2026-11-12: threat ids E1 to E7 used the same letters as external entities E1 to E4. The owner had the entities renamed EE1 to EE4, so the clash is gone. Old note: On the diagram, threat ids are only shown as coloured chips and element ids only as bold box titles, and the register puts the element id with its name, so the two do not share a spot.
- Decision: the DREAD register no longer shows SC-500 skills. Reason: owner request. The SC-500 map stays on page 3 and in the tsv.

## Web page (2026-11-12)

- Decision: `mcp-governance-stride.html` is built by `scripts/build-mcp-stride-page.py` from the same data module as the drawio, and the diagram is drawn from the drawio's own page 1 geometry. Reason: one source of truth; the page cannot drift from the attached file.
- Decision: one detail panel on the right, shared by diagram chips, register rows and score dots, and not modal. Reason: the reader can keep the diagram in view and step through threats with the arrow buttons.
- Decision: filters (STRIDE letter, rating, public record, element) apply to the diagram, the score dots and the register at once. Reason: one question, one answer in every view.
- Superseded by the verification review below: raised DREAD scores originally showed as hatched cells. Automatic lifts and their UI were removed.
- Decision: the diagram scrolls sideways below 1080 px and the register stacks into cards below 760 px, hiding the five factor columns there. Reason: the diagram is unreadable when shrunk; the factors stay in the detail panel.
- Decision (2026-12-08): public-record titles are paraphrased record summaries, not quotes. They sit in the register and the detail panel, not on the flow diagram, and the fact check's public-record ledger records each check. (Corrected 2026-12-09: the web register shows only the evidence level and record count; titles sit in the detail panel, the TSV and the drawio register.) Reason: the diagram shows only the chip style for "has a public record".
- Decision: V numbers in a threat's basis link to the design page's fact check, and gap or ctrl ids link to the design page. Reason: each claim reaches its quote in one click.
- Decision: selecting a box or flow name opens the detail panel on that element: its threats as cards sorted by score, a STRIDE count that marks letters not checked for its kind as n/a, and a link back from any threat opened there. It also filters the diagram and register to that element until the panel closes. Reason: owner request; the panel was the only place that showed a whole threat, and the old element click only filtered.
- Decision: in the element view the arrow buttons step through elements, and `#el-<id>` links open it. Reason: same controls and shareable links as the threat view.

## Verification review (2026-11-12)

- Preserve all 74 threat IDs, element IDs and public anchors; revise scenarios and preconditions in place. Each row now states a plausible STRIDE consequence rather than treating legitimate administration, a control gap or public reachability alone as an exploit.
- Keep DREAD values as uncalibrated scenario estimates and separate them from public-record evidence. The old automatic lifts and the original threshold-selection rationale do not establish risk calibration. Keep the existing 6/4 bands as explicitly local choices, with no claim of a standard or empirical threshold.
- (Counts superseded 2026-11-28: 13 threat IDs, 2 exploited-class and 11 disclosed-class.) Supersede the earlier public-record mapping where it conflicts with the fact check: 14 threat IDs retain evidence (2 exploited-class and 12 disclosed-class). Exclude mismatched or insufficient associations, move three read-exposure records to I5, and add separately labeled Asana news reporting, IONIX researcher evidence and Pillar Security campaign research (Deadbugz moved to context on 2026-11-28; see the fact check). In particular the exploited LiteLLM command-execution flaw does not establish E5 shared-connection exploitation.
- Show related controls as design references, not proven mitigations. Preview detection remains optional; core authentication, authorization, transport integrity and network controls must work without preview functionality.
- Label the figure as a logical, aggregated model. Remove the untested `direct call: blocked` claim, identify omitted routes and boundaries, and keep an ASCII companion with the flow description. Expand the implementation model separately before claiming completeness. (Narrowed 2026-12-10, round 33: the page's Method gives the aggregation and design-stage scope; the "logical" label and the note that zones are not proof of effective security boundaries live in mcp-governance-stride.dfd.txt, and the page does not repeat them.)
- Keep exact scenario and diagram-label review ledgers in the fact check. `scripts/check-mcp-stride.py` checks them against the generated page/TSV and optionally verifies all 208 source-table quotes, including the six interactive-only Purview additions. (Superseded 2026-12-09: the checker now reads every ev-V row in the interactive fact check, 361 at this date. Its --quotes run currently stops on a duplicate key in scripts/mcp_governance_interactive_evidence.py. Superseded 2026-12-11: the duplicate key is fixed; the --quotes run now stops at V100, the first quote not found on its live page.)
- Follow-up non-CVE search: add the WhatsApp experiment to I3, Supabase ticket experiment to T14 and active AntV malware advisory to T3. Preserve one authoritative scenario home per new record. Keep Smithery hosting compromise, GlassWorm lookalike installation and MCP reconnaissance as context because their mechanisms do not precisely match an existing row; exclude a withdrawn proxy-malware advisory. Do not convert published malware or researcher demonstrations into claims of victim compromise.
- Recheck 2026-11-12: T7 keeps its id, element, STRIDE letter, scores and basis but is reworded so the Tampering consequence is explicit (manipulated inspection input gives a wrong allow verdict). Reason: moving it to another letter would renumber public threat ids. The CVE-2026-33032 title was corrected to match the CVE record.

## Design page audit carried over (2026-11-12)

- I15 (F5, information disclosure) now covers cloud agents and unrestricted egress, and links Windows outbound limits, Foundry network and sandbox and the new design page gap `gap-foundry-prompt-agents` instead of backend isolation. Its basis cites V101. **Why:** the design page audit found that the Foundry Network control does not affect prompt agents outside the Copilot harness, and backend isolation does not stop traffic to another server. Id, element, letter and scores are unchanged, so public anchors and counts stay.
- No other row changed. The other design page fixes (gateway lead, Later deny step, pilot citation, device scope, rollout step) do not change a threat, a control link or a basis on this page.

## Governance alignment (2026-11-12)

Preserve all threat and element IDs, scenarios and scores. Correct related controls and bases for E5, I15 and T9 and the F1 scope instead of inventing new incidents or inferring lower residual risk from design edits. Explicitly exclude direct BYO access to the private backend; a gateway-fronted variant is untested.

- Completion pass: retain T9/T14 scenarios and scores while linking the actual Power Platform mixed-mode requirement and preview tool-evaluation scope. Discovery metadata is excluded from tool-invocation evaluation; no new attack coverage is claimed.

- 2026-11-13: I3 basis changed from V125 to V142 with V125. **Why:** V125 covers email to an unsafe domain, V142 covers secret exfiltration, which is what the row models.

## Statement review (2026-12-08)

- Threat ids come from element order, so no row is removed or moved to another letter. Overlaps are fixed by narrowing text and pointing to the row that owns the case: S8 to S2 (source IP), R7 to R13 (joining records), T4 to T14 (tool results), D3 to D4 and D5 (gateway quota and backend capacity) (D5 part superseded 2026-12-09: D5 covers only a directly reachable backend; overload of the private backend through the gateway has no row, and D3's basis says so.).
- D14 stays as the flow view of D5 and copies D5's scores. Reason: removing it would drop the public anchor `#t-D14`. Method already says related rows' scores are not additive.
- F4 Tampering (T14) holds injected instructions in genuine response content. That stretches flow tampering, and the letter is kept to preserve ids, as with T7.
- T15 keeps its letter. Its root cause is missing backend authorization (E5, S9); the unauthorized write is the tampering consequence. (Superseded 2026-12-09: the root cause is missing backend action authorization; S9 and E5 are related views.)
- D8 now names an actor. The designed block of all MCP servers is the price of `gap-github-builtin`, not a threat by itself.
- T5, I6 and E6 name design gaps in their basis: no control covers Azure role assignments that can write gateway policy, or backend outbound destinations. A real control needs a new id on the design page first. (T5 part superseded 2026-12-09: ctrl-a365-consent covers the Agent 365 grant; the gap is other role assignments.)
- Unnumbered arrows (pull request, on merge, policy delivery, developer and user input, log export, P3 to P6) are not modeled as flows; threats on their end elements still apply. Scope limits states this for all of them, and the DFD text names them, along with gateway-to-Defender inspection and external detection provider boundaries. The STRIDE per element entry no longer repeats it (AGENTS.md section 5).
- P3 and P6 moved 10 and 5 px so the P3 to P6 label "checked" fits. The svg's accessible name no longer explains the chips.

## Statement review, round 2 (2026-12-09)

- Rescored T2 (6,8,7,6,7 to 6,5,5,6,5) and E2 and E3 (to 7,5,3,4,4 and 7,6,5,4,5). Reason: T2 needs repository write access like T1 and T8 and its basis says the attack is not proven for GitHub or VS Code; E2 and E3 end in the same local code execution at user privilege. T2 and E3 move from High to Medium, so the register read 6 High, 62 Medium, 6 Low. Superseded by round 7: R2 moved to Medium, giving 6 High, 63 Medium, 5 Low.
- Bases that state a gap now say "No design control ..." and carry the inference label: T2, T5, D3, D8, I8, I9, I6, E6. Overlapping rows point to the row that owns the case: R8 and R9 to R13, E7 to E5, I5 and S9 to each other, I6 and E6 to each other.
- T14 links ctrl-gateway and ctrl-ai-publish, the released controls that bound what an injected call can do, and no longer links the Foundry tool guardrails, which do not take effect for MCP tools (V105, V132).
- Preview status is stated where a basis or the Method names a preview feature: S10, I7, I3, T7, R6, R10, D6 and tool threat protection.

## Statement review, round 7 (2026-12-09)

- Rescored R2 from (3,5,3,2,4) to (4,6,3,4,5), an AI estimate, moving it from Low to Medium. Reason: the missing approval link repeats for every user with a saved approval, and R2 (3.4) scored below every other repudiation row (3.6 to 5.2). R2 points to R7 for session identity and R7 to R2 for approval scope. The register read 6 High, 63 Medium, 5 Low. Superseded by round 10: T13 moved to Low, giving 6 High, 62 Medium, 6 Low.
- E6 is narrowed to server-side request forgery, which all four attached records show; other server-side authorization flaws are T6 and I5. (Superseded 2026-12-11, round 45: CVE-2026-8355 was removed as a gateway flaw, so three records remain.)
- The masthead kicker stays: the "type · scope · subject" kicker is a site convention. The drawer's failure-class tag stays because the drawer is where the match is claimed and `#t-` links open it directly.
- I15 links ctrl-m365 and ctrl-power-platform: for Microsoft 365 Copilot and Copilot Studio agents, connector allow lists decide which servers are reachable (round 9). (Narrowed 2026-12-09, round 23: the lists cover federated connectors and Copilot Studio MCP servers; declarative agents that carry their own MCP server are gap-m365-manual.) (Wording superseded 2026-12-09, round 24: "available", not "reachable".)
- "Threats and scores" stays before the register's inference tag: it names what the tag covers and keeps the tag off the evidence records (round 9).

## Statement review, round 10 (2026-12-09)

- Rescored T13 from (7,3,3,6,3) to (7,2,2,6,2), an AI estimate, moving it from Medium to Low. Reason: T11, T12 and T13 share the same compromised-intermediary or TLS precondition, and tampering scores below disclosure on the same flow (T11 against I11). F3 is the gateway-only private path, so on-path access is no easier than on F1. The register read 6 High, 62 Medium, 6 Low. Superseded by round 12: D7 moved to Medium, giving 6 High, 63 Medium, 5 Low.
- I3 is narrowed to tools on approved servers; calls to an unapproved server are I15. The scores stay.
- "Architecture updated 19 Nov 2026" stays: it dates the design architecture the model reflects, which has not changed since. Newer evidence cited in bases (V374, V255) is recorded in the fact check.
- Element-view card names carry id, category, score, rating, text and evidence level, not the five DREAD factor values: the factors produce the score already in the name, and listing them would make every card name long (verified in round 9, raised again in round 11).
- Corrected or superseded notes in the fact check keep the old wording and add a dated mark after it; they are not rewritten, so the history stays readable (round 11).

## Statement review, round 12 (2026-12-09)

- Rescored D7 from (4,3,3,5,3) to (4,5,3,5,5), an AI estimate, moving it from Low to Medium. Reason: D7 ends in the same outcome as D1 (automated sync stops, manual paths remain); only the lower damage from easy restoring is kept. The register reads 6 High, 63 Medium, 5 Low.
- T10 and D9 point to each other: T10 deletes or forges chosen records, D9 makes records unavailable through ingestion or retention. I12 and S1 point to each other for developer token reuse.
- The Method no longer says one record can inform more than one scenario: each record has one threat.
- S3 and T9 point to each other (round 13): approving in the Microsoft 365 admin center with a stolen account is S3's cause and T9's manual edit. S3 also points to T8 for skipped branch protection.

## Statement review, round 14 and overlap sweep (2026-12-09)

- A pairwise sweep of all 74 rows, checked by a second reviewer, added mutual basis pointers for every case one event could fit twice (the requirement wording is superseded 2026-12-09 by the round 16 rule; the pointers it added stay): D13 with D3 and D4; T14 with I3 and E2; T2 with E2; S6 with T3; I5 with I14; T1 with E1; S7 with S9; D1 with D10; T8 with R11. Threat text, letters and scores are unchanged.
- T15's basis no longer names E5 as the root cause: the gateway is not on the bypass route. It now reads missing backend action authorization, with S9 for unauthenticated callers and E5 for the same check at the gateway. This supersedes "missing backend authorization (E5, S9)" in the round 2 notes.
- The SC-500 study guide still shows "Last updated on 2026-05-13" (checked 2026-12-09); its newer metadata timestamp is not the displayed date, so the drawio header stays.

## Statement review, round 15 (2026-12-09)

- R5, E1 and T8 bases now carry the interpretation by AI label and name what ctrl-pipeline or ctrl-inventory requires. check-mcp-stride.py now fails a basis with no V number, gap id or label.
- R12's pointer names only Microsoft 365 connector-access changes, which is all R3 covers.
- E2 and E3 point to each other: a server-supplied value that runs a command without approval fits both wordings (theoretical overlap, not observed as a misfiling).

## Statement review, round 16 (2026-12-09)

- Pointer rule: a mutual basis pointer is required when one event fits both rows' threat text with the same outcome at the same place, meaning one element, or a flow and the element its text names. Different elements, different outcomes along one attack chain, or rows whose text excludes each other's case do not require one; STRIDE per element expects one row per element. Pointers already in the data between such related rows (for example S1/I12, S3/T9, S7/S9, I5/I14 and T14/I3) stay as related-view links, and a one-way pointer that marks a scope boundary, such as T4 to T14, needs no reply.
- Under that rule E7/T14, T7/I3, E4/E5 and S10/I7 need no pointer and get none: each pair is one chain with different elements or different harms.

## Statement review, round 17 (2026-12-09)

- The round 16 rule now says when a pointer is required; existing related-view pointers stay, which removes the conflict between the notes and the data.
- R12 links gap-m365-by-hand, which its basis already cites, matching R3 and T9.
- D5 points back to D14, its bypass-flow view.

## Statement review, round 18 (2026-12-09)

- The drawio subtitle, legend and register Evidence header now say a record matches the failure class and label that match as interpretation by AI, as the page does. The page's element view uses the same failure-class wording. (Narrowed 2026-12-10, round 31: the drawio page 1 subtitle no longer carries "(interpretation by AI)"; the legend on the same page gives it.)

## Statement review, round 19 (2026-12-09)

- S5 points back to E1: a shared credential taken from a compromised runner fits both on P1, so E1's in-pipeline versus outside-pipeline line now shows from both rows.
- D7's basis names the "urgent company-gateway block" in the design workflow's later-deny step, which a reviewer missed; the claim was kept.
- The drawio register's theoretical cells read plain "theoretical": the Evidence header already labels failure-class matching as interpretation by AI, as the web register does.

## Statement review, round 20 (2026-12-09)

- R12's basis no longer says no design control requires recording manual Power Platform changes: the design's approve-and-merge step requires administrators to record the remaining manual policy changes, and the denial acceptance test expects recorded administrator changes. The threat now rests on edits made outside that workflow or left unrecorded; text and scores are unchanged.

## Statement review, round 21 (2026-12-09)

- T2's basis now states the other half of V20: the managed lists do apply to repository settings, so a changed repository configuration on a client with the managed allowlist can only select an allowlisted or wildcard-matched server (S4). Clients or environments without that allowlist (V22) are not limited. Text, letter and scores are unchanged. (Corrected 2026-12-10, round 27: V22 only says coverage varies; that some environments lack the allowlist is now labelled interpretation by AI.)

## Statement review, round 22 (2026-12-09)

- T5's basis no longer says no design control covers gateway policy role assignments: ctrl-a365-consent requires an approver, a policy-change reviewer and a withdrawal path for the Agent 365 grant. The gap is other Azure role assignments that can write gateway policy.

## Statement review, round 23 (2026-12-09)

- I15's basis no longer presents the connector allow lists as covering every Microsoft 365 Copilot path: declarative agents that carry their own MCP server were not checked, so I15 now links gap-m365-manual. The Copilot Studio half rests on V27. Text, letter and scores are unchanged.

## Statement review, round 24 (2026-12-09)

- I15's basis now names each path's control separately, so V27 attaches only to Copilot Studio; Microsoft 365 federated connectors rest on V163 and V272. It says "available", as the sources do, rather than "reachable", which reads as network reachability (ctrl-m365-network).
- The two notes that described the quote check as covering 208 quotes carry a dated superseded mark with the current 361 and the known --quotes blocker.

## Statement review, round 25 (2026-12-09)

- D3 no longer points backend saturation to D5, whose text covers only a directly reachable backend. Its basis now labels the gap: no row covers calls within gateway limits that overload the private backend.
- Old notes on I15 wording, public-record title placement and two undated superseded marks now carry dated marks.

## Statement review, round 26 (2026-12-10)

- The fact check gains "Statement review evidence (2026-12-10)", a dated verdict for every source or design claim added to a basis in the 2026-12-08 and 2026-12-09 rounds. The three older I15 notes and the I15 ledger row point to it.

## Statement review, round 28 (2026-12-10)

- The fact check's D3 ledger verdict gains a dated mark: its claim that D5 models backend harm was superseded on 2026-12-09.
- I3 cites V124, V258 and V123 for the blocking-rule requirement and drops "Block mode", which names the gateway tool threat protection mode. (Corrected 2026-12-10, round 29: V258 applies only after the Copilot Studio onboarding retires on 23 December 2026, so I3 now cites V124 for the custom rule and V256 with V258 for the retirement.)
- T15's stale-URL route and I15's Foundry URL bypass are labelled interpretation by AI; V308 and V309 do not state them.

## Statement review, round 29 (2026-12-10)

- I3 states the custom-rule requirement from V124 and dates the Copilot Studio onboarding retirement with V256 and V258, so it is not presented as true before 23 December 2026.
- The 2026-11-19 T15 and I15 fact check rows and the evidence section intro carry dated corrections.

## Statement review, round 30 (2026-12-10)

- R6 attributes the prerelease notice to the one overview article V148 quotes, with its page date, instead of "its Learn articles".
- I14's pointer to I4 is a one-way scope boundary: I14 hands the cache case to I4, and its text names the agent session, not the gateway. I4 needs no reply.
- T14's V260 to V262 had no verdict in the fact check; the evidence section now records one. A scripted comparison found no other cited id above V208 without a verdict (V1 to V208 are covered by the 2026-11-12 quote check).

## Statement review, round 31 (2026-12-10)

- Drawio page 1 subtitle drops "(interpretation by AI)": the legend on the same page gives it (AGENTS.md section 5). Narrows round 18.
- The register's hidden caption stays: it is the table's accessible name, not repeated reader text.
- T14 links ctrl-g-defender-real-time-protection and ctrl-g-defender-on-the-agent-365-path, which evaluate tool responses on Foundry (preview) and Agent 365 tool servers (GA). The basis says customer MCP tools onboarded to Agent 365 are named for invocations only, Copilot Studio evaluates invocations only, and detection of injected instructions is not stated. (Corrected 2026-12-10, round 33: the basis cites V143, which says detected evasion techniques are blocked, and no longer says detection is not stated. The live evasion definition and tool-response scope have no V row yet.)
- S10 and I7 use D6's "provider page is prerelease (V112)"; I12 cites V6 for Entra tokens beside V51 for AI Gateway keys; R7 scopes V208 to Foundry after the Purview setup (V212); T7 attaches GA status to Defender real-time protection, not to the email scenario.

## Statement review, round 32 (2026-12-10)

- T4 links ctrl-g-defender-real-time-protection and ctrl-g-defender-rules-and-scope, I3 adds the Agent 365 path, and R1 links ctrl-inventory for Defender discovery. Each basis says what the control does not establish (detection of a steered call, attribution of who added a server).
- T14 names API Management content safety in its basis but does not link it: its policy page documents no indirect prompt injection check, so a link would suggest coverage that is not there.
- D4 names the product behind each citation; I2 uses VS Code's "Allow all".
- Fact check notes from rounds 30 and 31 were corrected: the preview-status row, the evidence section intro and the round 18 subtitle note.

## Statement review, round 33 (2026-12-10)

- Control mapping was settled in one sweep of every design control against every row, instead of one row per round. The bar: link a control when its requirement or quoted documentation acts on the call, response, credential, record or configuration the threat names; name it without a link when the design says it does not cover the case (round 32). Each new link carries a basis clause, and "not stated" where detection is not documented. The fact check lists every change.
- I6 and E6 link only ctrl-gateway, which enforces tool arguments at the server; no design control validates outbound destinations. D14 drops ctrl-gateway because the direct flood skips the gateway.
- GitHub Copilot cloud agent sessions are outside the modelled elements; Scope limits and the DFD text's Not modeled list say so, and Scope limits links gap-github-cloud-agent (DFD text added in round 34, 2026-12-10).
- T14 cites V143 for blocking detected evasion techniques and labels Copilot Studio protection preview (V119).

## Statement review, round 34 (2026-12-10)

- The DFD text's Not modeled list names GitHub Copilot cloud agent sessions, matching Scope limits.
- I3 and T14 keep GA for Defender protection on Agent 365 tool servers and add that the BYO and gateway routes that onboard a company server are labelled preview (V43, V180, V305) while Azure calls the integration GA (V304). A pointer to T5 was rejected: T5 does not cite V43 or V180 and covers a different element.
- I2 and E2 give endpoint runtime protection's status (GA on Windows announced, V325; support matrix labels Windows preview, V149).
- I3 labels "not for sensitive data" interpretation by AI; R13 scopes Foundry auditing to after the Purview setup (V212), as R7 does.
- T2 no longer says V158 prompts "only" for servers from other sources; D4 ties V301's region count to general availability.

## Statement review, round 35 (2026-12-10)

- T14 says an enabled custom rule blocks matching actions (V124), without "only": older Copilot Studio blocking lasts until 23 December 2026 (I3 owns the date).
- T4 and T7 add the Agent 365 onboarding status, as I3 and T14 do. P6's R row keeps V255 without it: it does not link the Agent 365 path and is about rule administration, not a call to the company server.
- I2 and E2 say GA on Windows (V325). The round 34 fact check row no longer says V122 gives GA.

## Statement review, round 36 (2026-12-10)

- Light-mode Medium text darkens from #946000 to #8A5A00: on its soft fill (4.35:1) and on a hovered or selected register row (4.28:1) it was below WCAG 1.4.3's 4.5:1; it is now 4.82:1 and 4.75:1. The drawio Medium colour darkens from #B7791F to #9B661A (text on fill 4.53:1, white on solid 4.87:1). Ratios were computed with the WCAG 2.x luminance formula. (Corrected 2026-12-11, round 43: no Medium text sits on a register row's background. The row's rating word had no colour class that set `--c`, so it renders in ink; its unused `rt-*` class is removed. The soft-fill ratio still needs the darker colour.)
- E7 states Defender real-time protection status and the onboarding status, as T4 and T7 do: it names Defender's rules and its scenario is a call to the company server.
- T2 cites V19 beside V20 for "only": V20 says where the lists apply, V19 that unmatched servers are blocked. V14 is a separate VS Code policy and is not cited.

## Statement review, round 37 (2026-12-10)

- T14 names content safety's optional user attack check (V342) without saying it runs on response text, which no source states.
- Filtered-out chips leave the tab order and the accessibility tree (tabindex -1, aria-hidden, no pointer events): any dimming of chip text falls below 4.5:1. Quiet elements stay operable, since opening an element lists all its threats, and fade to 0.7 instead of 0.38 so their text and focus ring keep at least 6:1 and 3:1. Checked in Chromium with Playwright.
- A selected chip already shows the red focus outline from the `[tabindex]:focus-visible` rule, so no extra focus rule was added.

## Statement review, round 38 (2026-12-10)

- R1 and R6 state Defender discovery's split status: GA on Windows and macOS, preview in WSL (V361, V362). V360 is left out: its macOS preview note is about VS Code extension inventory entries, not MCP configuration discovery. (Corrected 2026-12-10, round 39: V360 is cited. Its note also covers MCP server configuration discovery, and the support matrix marks macOS VS Code extension entries, including GitHub Copilot, as Preview. EE1 uses VS Code, so R1 and R6 now say preview for macOS VS Code extension entries and in WSL.)
- "Link copied" is also written to a hidden status region, so screen readers announce it (WCAG 4.1.3).
- Small diagram chips and flow labels keep their size: moving the label chips overlaps F3 and F4 and covers the F5 line. Every threat opens from its register row, and the drawer's element button, now at least 24 px tall, opens the element view (WCAG 2.5.8 equivalent route; whether a two-step route counts is interpretation by AI).
- While focus is in the diagram above 700 px, the page scroll padding clears the sticky filter bar (WCAG 2.4.11). Closing the drawer returns focus to its trigger only when that is still focusable; otherwise to the pressed filter or the diagram. (Superseded 2026-12-10, round 39: focus already on a usable control outside the drawer stays there; otherwise it returns to the trigger if focusable, then to the pressed filter or the diagram.) (Superseded 2026-12-10, round 40: if the trigger cannot take focus, focus goes to the threat's register button without scrolling, then to the pressed filter or the diagram.) All four checked in Chromium with Playwright.

## Statement review, round 39 (2026-12-10)

- T6 names the VS Code agent hook and its preview status (V326); V326 does not cover GitHub Copilot command hooks.
- I15 states hosted-agent egress status: GA, with Transform rules, secret-backed headers, Azure Policy governance and the Copilot harness for prompt agents in preview (V229 to V231). The 2026-12-08 removal of the preview exceptions had no recorded reason and conflicted with round 2.
- R1 and R6 cite V360: macOS VS Code extension entries are preview (see the round 38 correction).
- Closing the drawer leaves focus on a usable control outside the drawer instead of pulling it back to the trigger: at 400 px the drawer covers the page, so Escape was the only way to reveal a covered focused control (WCAG 2.4.11). Clear filters and the element pill's close button move focus to a remaining filter control instead of dropping it to the page body (WCAG 2.4.3). Checked in Chromium with Playwright. The sticky filter bar does not reach the register, so the register needs no scroll padding.

## Statement review, round 40 (2026-12-10)

- I3 and T6 keep "harm categories and blocklists" without the user attack check: no source says that check runs on tool-call arguments (V342 gives no direction), and naming it would not change either row's point. T14 and the design page name it.
- The round 38 focus note carries a dated superseded mark for the round 39 change.
- Closing the drawer scrolls back to the control that opened it, so focus is never left off screen after Next or Previous moved the page (WCAG 2.4.7). When that control cannot take focus (a spread-chart dot or a shared link), focus goes to the threat's register button without scrolling: dots are mouse-only, and a long jump on close would disorient.
- The drawer header wraps at 320 px; ten I and R threats had pushed the close button out of view (WCAG 1.4.10).
- The diagram's scroll padding also covers the figure caption links, which the sticky filter bar could hide (WCAG 2.4.11). All three checked in Chromium with Playwright.

## Statement review, round 41 (2026-12-11)

- dfd.txt's egress sentence stays scoped to hosted agents; the Copilot harness is for prompt agents, which I15 covers.
- The figcaption keeps the API Management and Azure AI Gateway VNet status beside the figure with its quotes and links (AGENTS.md section 3); D12's basis keeps it as score support.
- The round 38 focus note carries a round 40 mark; the close() comment and the builder docstring match the code.
- The interactive evidence module takes release quotes only up to V335: the static page added V336 to V342 on 2026-12-03, which collided with the interactive page's own V336 onward and stopped the `--quotes` run.
- Browser sweep (axe-core, full keyboard pass, 400% zoom, 2392 width checks): a focused diagram control is scrolled into the diagram's sideways scroller on keyboard focus (WCAG 2.4.7), and a link or Back/Forward to a #t- or #el- address moves focus into the panel and returns it to the link on close (WCAG 2.4.3). A page load from a shared link still does not take focus. Page controls behind the open non-modal panel stay reachable by Tab: Escape closes it without moving focus (round 39), which meets the 2.4.11 exception for content the user opened. Checked in Chromium with Playwright.

## Statement review, round 42 (2026-12-11)

- Notes that said the `--quotes` run stops on a duplicate key carry dated marks; the source quote row names which checker produced the 354 of 361 count and says `check-mcp-stride.py --quotes` now stops at V100.
- Code comments match the code: the CSS header no longer claims red and rating colours are reserved, the element filter comment names all three ways it ends, and the P6 data comment drops a preview label the bases contradict. The empty `d-lift` element left from the removed lift UI is gone.

## Statement review, round 43 (2026-12-11)

- Dead code left from removed features is gone: `adjust()`, `LABEL_AT`, `FILL`, the unused `off` edge parameter, the `.mini s` hatching rule and the register rows' `rt-*` classes. Generated drawio, dfd.xml, dfd.txt and TSV are byte-identical; the page changes only in those two places.
- The data module's record wording matches Method ("CVE, advisory, incident report or research") and points to the fact check for record check dates.
- Fact check notes that called V195 unavailable, and the note that kept the score-lift marker, carry dated marks.

## Statement review, round 44 (2026-12-11)

- A public record goes on the element that has the flaw. (Narrowed 2026-12-11, round 45: a record goes on a row whose element is the same kind of component as the flawed one, such as an agent or client, a gateway or an MCP server; with no such row, it is context, not evidence. Widened 2026-12-11, round 46: a flow row holds records whose failure shows in what the flow carries, as T14 does for instructions in a tool result and I14 for one user's response reaching another. Clarified 2026-12-11, round 46: P2 includes the local MCP server processes, packages and SDKs the client launches on the device, since the model has no separate element for them, so the records on T3 and E3 stay.) (Superseded 2026-12-11, round 47: records are placed by row text, not by element; see round 47. The CVE-2026-33032 move below stands.) CVE-2026-33032 is nginx-ui's own MCP server missing authentication, so it moved from S8 (gateway) to S9; levels and counts are unchanged.
- The diagram name style is scoped to the diagram (`.dfd .nm`), so STRIDE filter labels use the button font (12.8px, measured in Chromium). Unused `data-cat` and register `data-v` attributes and the unused `w` and `cid` builder parameters are gone. The checker keeps its unavailable-quote branch, since the module has marked quotes unavailable before, and now matches whole ids.

## Statement review, round 45 (2026-12-11)

- CVE-2026-8355 left E6: its request forgery is in IBM ContextForge's gateway, and no gateway row covers request forgery. (Reason restated 2026-12-11, round 47: E6 needs a URL in a caller's tool argument; this address is set at gateway registration.) E6 stays disclosed with three records; 34 records remain.
- The Invariant WhatsApp experiment stays on I3. The agent is the flawed component, and a desktop client and a cloud agent are both agents; the tool result is only how the injected text arrives. (Corrected 2026-12-11, round 46: the injected message does reach the agent in a tool result, so it also fits T14. It stays on I3 because its shown harm is I3's, contacts sent in a send_message argument to an approved server. T14 keeps the GitHub and Supabase demos for the injection step.) (Superseded 2026-12-11, round 47: both reasons are replaced. WhatsApp stays on I3 because I3 is its recorded home and no row describes it more exactly.)
- The register's factor sort buttons carry the factor name as hidden text after the letter, so a column header reads "D Damage" rather than "D" (WCAG 2.4.6; checked in the Chromium accessibility tree). The control id check accepts only `ctrl-` and `gap-`, so a mistyped `n-` page id fails; `forbid_dashes` is named for what it does.

## Statement review, round 46 (2026-12-11)

- The record rule covers flow rows, and the WhatsApp reason names its I3 harm (superseded 2026-12-11, round 47: the record rule is replaced; see round 47); the E6 ledger row and two older 35-record marks carry dated updates.
- Register rows load in the same order the Score sort gives (ties by STRIDE letter, then number), so sorting again or stepping with Next does not reorder tied rows. Checked in Chromium for all 74 rows.
- The Invariant GitHub and Supabase demos stay on T14, the one home for instructions inside a tool result (2026-12-08); WhatsApp stays on I3 for its argument leak. (Superseded 2026-12-11, round 47: T14 is not the only possible home for instructions in a tool result. The demos stay on T14 as their recorded home.)

## Statement review, round 47 (2026-12-11)

- Records are placed by their failure class, as Method says, under one rule that replaces the round 44 record rule and its round 45 and 46 changes. Each record sits on at most one row, decided per record and recorded in the fact check. A record that fits no row is context. A record moves or leaves only when its row's threat text does not describe the failure the record shows, or another row describes it more exactly. CVE-2026-8355 left E6: E6 is a URL in a caller's tool argument sending an MCP server to an internal address, while ContextForge's gateway fetches an address set when a gateway is registered, and no row describes that. CVE-2026-33032 moved from S8 to S9: its unauthenticated endpoint is nginx-ui's own MCP server, which S9 describes, not a gateway in front of servers. Otherwise, where several rows fit, the recorded home stands: WhatsApp on I3, the GitHub and Supabase demos on T14, and the local MCP server, package and SDK records on their P2 rows (T3, E3) and P5 rows.

## Statement review, round 48 (2026-12-11)

- Round 47 names the P2 rows that keep local server, package and SDK records, and the WhatsApp ledger rows count only the contact leak as I3 evidence.
