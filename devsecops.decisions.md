# DevSecOps decisions

## 15 November 2026: risks must be documented, not theoretical

The 12 December review supersedes the evidence threshold and the rule for empty cells. The guidance on keeping one home for each consequence still applies.

- Every risk in the table carries one documented case or one statistic beside its standard. Reason: the owner asked for real risks that apply to an enterprise. A standard shows that a control exists; a case shows that the consequence has happened.
- A risk without a documented case is removed, and the cell stays blank. Reason: a blank cell is more honest than a risk that only could happen. Removed for this reason: "Critical service goes unclassified" (Plan, governance) and "Security sign-off lacks test evidence" (Test, governance).
- One consequence has one home. "Security findings go untracked" (Build) and "Open actions lose ownership at handover" (Operate) were removed because the same consequence, a fix that is never made, already sits under Operate (the flaw is not patched) and Monitor (nobody checks that fixes were made).
- Consequences are written as events ("a regulator fines the company"), not as tendencies ("increasing the risk of"). The wording goes no further than the case source does.
- Preferred sources are regulators, courts, government auditors and the affected company's own incident report. Allegations are used only when labeled as allegations (FTC and Uber). A case against Optus was left out because it rested on allegations before a court.
- The US House Oversight Committee report on Equifax is used for four risks. Reason: it is one of few public reports that traces a breach through accountability, data scope, patching and monitoring, and each risk cites a different finding.
- The choice of case for each risk is interpretation by AI and is stated as such on the page.
- Each case link points to the quoted passage: a text fragment for web pages, a page number for PDFs.

## 15 November 2026: one page, two views

- `devsecops.html` holds both versions. A switch at the top selects DevSecOps or Agentic DevSecOps. Reason: the owner asked to see both on one page. The agentic page's design is the base, so the DevSecOps view now uses the same phase boxes and detail panel instead of the three lanes.
- Each view is a `data-view` block. Only one is visible. The address `#view-agentic` or `#view-devsecops` selects a view, and a link to a section in the other view switches to it first. Without scripts both views show.
- DevSecOps ids are unchanged. Agentic ids that collided (`lifecycle`, `map-heading`, the phase ids) got an `agentic-` prefix. The non-colliding ones (`risk-*`, `agent-risks`, `what-changes`, `tag-key`, `h-tag-key`) kept their names. (Corrected 8 Dec 2026: the Review phase ids `review` and `phase-review` also got the prefix in `363d15d`, although the DevSecOps page had no Review phase. No note records why.) Reason: public anchors must not change, and one page cannot have the same id twice.
- `agentic-devsecops.html` stays as a redirect to `devsecops.html#view-agentic`. It maps old anchors to the new ids. Reason: the old address is public. It has no notes of its own.
- (Recorded 8 Dec 2026. Aliases added 28 Nov 2026, `2bfd519`.) The tag key is shared by both views since 24 Nov 2026 (`73de1d5`). Its ids `tag-key` and `h-tag-key` have kept their names since the merge (`363d15d`). Old agentic links to them go through the aliases `agentic-tag-key` and `agentic-h-tag-key`, which open the shared heading with the agentic view selected. Reason: the old standalone page had both ids, and one page cannot have the same id twice.
- (Superseded 15 Nov 2026, `a77c43c`.) Entry 13's number is not reused.
- The index lists one entry (10, DevSecOps). Entry 13 (Agentic DevSecOps) is retired. VS Code agent guardrails took number 13 later on 15 Nov 2026 (`a77c43c`) and keeps it. See the 8 Dec 2026 notes in [index.decisions.md](index.decisions.md).
- The DevSecOps panel lists governance, secure development and a link to that phase's row in the risk table with the count of risks. Reason: the table stays the one home for risks and their evidence.
- Checkpoint phases (governance checkpoints, formerly diamonds) use the accent border and a "Checkpoint" label, as the agentic view does for human gates.
- Both flows have ten boxes in two rows of five. Reason: ten in one row is too narrow at the page width.
- (Superseded 24 Nov 2026, `d0f6b4f`, then `73de1d5`.) The tag key appeared only with the agentic view, the only view that used tags. The DevSecOps view began using tags in `00edc3f` and got its own key in `d0f6b4f`. `73de1d5` merged the two into one shared key.

---

# Agentic DevSecOps decisions (carried over from the former separate page)


### 15 November 2026: first draft

- Superseded on 15 November 2026 by the ten-phase flow, see below. Eight phases: Plan, Code, Review, Build, Test, Release, Deploy, Operate. `devsecops.html` has ten (it adds Design, Monitor and Retire and has no Review). Reason: the owner approved the eight-phase flow. Review is its own phase because an agent checking another agent's change is a separate handoff with its own gate.
- Superseded on 15 November 2026 by the phase diagram, see below. Lanes are Input, Phase and agent task, Output. Reason: the page's job is to show what moves between phases. Governance and secure development activities stay on `devsecops.html`, which this page links to instead of repeating.
- The phase split and every input and output are tagged `inference`. Reason: no source prescribes this flow.
- A fourth gate (retirement) was added on 15 November 2026, see below. Three human gates (spec, merge, production) are tagged `recommendation` (superseded 26 Nov 2026). Reason: the placement is a design choice. The sources support human approval of high-impact actions in general, not these three points.
- The second section has four rows: untrusted input, agent access, human approval, traceable handoffs. Each row has one risk and one control. Reason: one home per fact. Vendor passages are labelled "One vendor's implementation" so they do not read as a standard.
- The AWS bulletin AWS-2025-015 (Amazon Q Developer for VS Code) is not used. Reason: the bulletin describes an over-scoped token in a build configuration and does not mention prompt injection or agents, so it does not support an agent claim.
- NIST SP 800-218A and the OWASP Top 10 for Agentic Applications 2026 are not quoted. Reason: only their landing pages were read, not the documents. Superseded for the OWASP document on 15 November 2026, see below. Still holds for NIST SP 800-218A.
- The page reuses the CSS of `devsecops.html` by copy. Reason: pages on this site are single files. A shared stylesheet would be one more file to keep in step for two pages.

### 15 November 2026: OWASP Top 10 for Agentic Applications 2026 cited

- Eight quotes from the document are added, one in each risk and control cell of the four rows. Reason: the owner asked for it to be read and cited, and it is the one source here written for agents and not for LLM applications in general.
- The four rows stay. No row per ASI entry. Reason: the page's job is the changes that agents bring to delivery, and the ten entries overlap those four changes. A second table would give the same fact two homes.
- Quotes link to the landing page with the printed page number in the label. Reason: the PDF is served as a download, so a `#page=` link cannot open it at the passage.
- ASI04 to ASI07, ASI09 and ASI10 are not quoted. Reason: supply chain, code execution, memory, agent-to-agent messages, human trust and rogue agents either belong on `devsecops.html` or do not map to one of the four rows without a new claim.

### 15 November 2026: phase diagram replaces the three lanes

- The three-lane table is replaced by a row of eight phase boxes. Each box shows the phase and the output it hands on. Selecting a box shows that phase's task, input, output, human gate and risks. Reason: the owner asked for the diagram with clickable phases. A handoff is now stated once, as the output of a box, and no longer also as the input of the next row.
- The diagram is HTML boxes, not an SVG drawing. Reason: eight boxes wrap to four columns and then to one column on narrow screens without a second drawing to keep in step.
- (Superseded 15 Nov 2026, `363d15d`.) Phase ids (`#plan`, `#phase-plan` and so on) are kept. A link to a phase selects it first. Without scripts all eight phases are shown.
- Since the merge into `devsecops.html`, the agentic phase ids carry the `agentic-` prefix, and `agentic-devsecops.html` maps the old anchors to them. A link to a phase selects it first. Without scripts all phases are shown.
- Each phase lists two of the four changes with one sentence on how it shows up there, tagged `inference`, and links to the row in the table. Reason: the owner asked for risks per phase. The table stays the one home for risks, controls and source quotes. The phase lines only point to it.
- The four table rows have new ids (`risk-untrusted-input`, `risk-agent-access`, `risk-human-approval`, `risk-traceable-handoffs`) so the phases can link to them.

### 15 November 2026: Monitor and Retire added to the agentic view

- Ten phases: the eight above plus Monitor (09) and Retire (10). Reason: the owner asked for them. The eight-phase flow folded monitoring into Operate and had nothing on shutting a service down, and with both views on one page the same phase name meant two things.
- The two views still differ in one place each: the agentic view has Review and no Design, the DevSecOps view has Design and no Review. Not changed, because the owner asked only for Monitor and Retire.
- Operate is now "Run and respond" and no longer watches. Monitor takes the logs and the records of what the agents did, and hands on alerts, incident tickets and new issues. Alerts go to Operate. Tickets and issues go back to Plan.
- Retire has a human gate on the shutdown and the data deletion, tagged `recommendation` (superseded 26 Nov 2026). Reason: deletion cannot be undone, and the ASI02 passage already quoted in the Human approval row names "delete" among the actions that need human confirmation.
- Retire's risk lines are Agent access (credentials held by the agents must be revoked too) and Human approval. Monitor's are Untrusted input and Traceable handoffs. No new table rows or quotes. Reason: the table's job is the four changes, and the phase lines only point to them.
- Operate's second risk line is now Traceable handoffs. The Untrusted input line about logs and vulnerability reports moved to Monitor, where those inputs now arrive.
- The agentic flow uses the `flow-10` layout. The `flow-8` styles are removed.
- New ids: `agentic-monitor`, `agentic-phase-monitor`, `agentic-retire`, `agentic-phase-retire`. No existing id changed.

### 15 November 2026: worked example in the agentic view

- A table "Example: fixing one bug with agents" (`#agentic-example`, heading `#example-fixing-one-bug-with-agents`) sits between the phases and the four changes. It follows one made-up fix through the ten phases: what the agent does, what it hands on, and the person at each gate. Reason: the owner asked for a simple, concrete example like the one on `threatmodelling.html`, because development with agents is new to most readers.
- The example is threat I from `threatmodelling.html` (a customer reads other customers' documents). Reason: the reader may already know the claims portal, and the tests and the 50-refusals alert match the controls listed there.
- It reuses the risk table styles. One new style, `.walk-gate`, marks the human gate lines.
- The whole example carries one `inference` tag. It adds no risk, control or quote. The four-changes table stays the one home for those.
- Retire is shown as "not part of this change", with what would happen when the portal is replaced. Reason: one fix does not retire a service, but leaving the row out would break the match with the ten phases.

### 23 November 2026: statement-by-statement review

Three reviewers checked every quote against its live source and every claim against its quote. A fourth, independent reviewer confirmed or rejected each finding. All quotes were verbatim. Changes follow the confirmed findings.

- Risk wording narrowed to what the case shows: Meta (plaintext only; the DPC cited Articles 5(1)(f) and 32), Equifax unencrypted data (not "left out of scope"), MOVEit (a zero-day in a vendor product), TSB (poor planning and control; the FCA does not describe a go-live decision). Case labels now say so. "Aimed at guesses" is tagged `inference`.
- Design governance risk now says "risk response options or a risk assessment", because GV.RM-04 covers the first and the OCC case the second.
- The A01 statistic is labelled as not tied to threat modeling.
- Activity text gained items the page's own risks depend on: Build (hardened environment, signing, SBOM, provenance), Design (DPIA completion), Code (repositories), Test (test the running application), Retire (sanitize media, inventory).
- Agentic view: "same lifecycle" sentence now names the Review/Design difference. The unsourced press-report sentence under Traceable handoffs was cut and the line tagged `inference`. The ASI03 identity quote moved from Agent access to Traceable handoffs, where it supports the point. Researcher rows say "VS Code agent mode". The YOLO quote starts at the sentence that names the setting.
- Example: Plan hands on the threat list, the build service (not the agent) signs, the Test requests include bulk downloads, the runbook is an Operate input and the session end needs no approval. Release input lists the signed artifact and risk verdict.
- Rejected: footer sentence on lanes (it is shown only in the DevSecOps view). No change for SAMM/CISA/Verkkokauppa fit points (J, K, L) and for Release, Deploy omissions (N, O): the page claims nothing wrong there.

### 23 November 2026: second review round

- Meta caveat now lists Articles 5(1)(f), 32(1), 33(1) and 33(5), as the DPC press release does.
- XZ risk says "may give attackers a way in": CISA reports code that may allow access, not a realised breach.
- Case labels added for CrowdStrike (a testing gap in a content update, not a security-control test) and Morgan Stanley (missing inventory only).
- Agentic inputs and outputs aligned: Test gets the tests from the pull request, Plan may start from an existing threat register, Retire reads the infrastructure code and change records, and Retire's output says "A shutdown plan. After approval: ..." so the gate comes before the work. The example Test hands on the three test results.
- "Cases for the four changes" became "Cases, where a primary source was found". The agentic intro names the DevSecOps view and says Design is absent.
- Not changed: Code to Review threat-list handoff (Review names its source), Build signing-key risk (generic risk, specific example), vendor-heading rows, the YOLO quote opening, the ASI03 placement.

## 23 November 2026: third review round
Applied 9 of 10 findings after independent verification: standing inputs named in the agentic intro, Test input says tests carry over from Code, Deploy example drops "approver" (Release output has none), Operate containment called a low-impact step, Test verdict limited to this bug, agents' credentials added to Retire input, Test agent-access risk states the consequence, SolarWinds risk says "trusted release" (CISA quote does not name updates), TSB label says the £48.65m is the FCA and PRA fine together (FCA alone £29.75m). Codecov fit left as is: customers ran the altered uploader.

## 23 November 2026: fourth review round
Two confirmed fixes: the standing-inputs sentence is now non-exhaustive and names the agents' credential list; the Retire human gate approves "what happens to the data" because the output is deleted or archived. The auditor fetched only GitHub Docs, The Register and SEC sources in this round; the rest were not re-fetched.

## 23 November 2026: fifth review round
One confirmed fix: the SolarWinds quote sits in CISA's ED 21-01 Supplemental Guidance v3 (6 Jan 2021), not the 13 Dec 2020 directive, so the link label now names that document and year. The auditor fetched nearly all sources; GDPR (EUR-Lex) quotes were not re-fetched live.

## 23 November 2026: sixth review round
Two confirmed fixes in the agentic intro: the DevSecOps view is now described correctly (it has Design and no separate Review; the earlier wording said the reverse), and the cases pointer links to "What changes when agents do the work". GDPR Articles 24, 30 and 35 quotes were confirmed verbatim on gdpr-info.eu.

### 24 November 2026: selected-phase trace

- Both views retain the numbered cards and shared phase anchors. Desktop connectors join Test to Release and show the selected phase's route back to Plan. Phone layouts use a two-column phase index to keep the detail close to the selection.
- The Agentic trace names its handoffs and recommended human gates. Release passes the approved artifact to Deploy only on approval. Monitor sends alerts to Operate and new work to Plan. The decision to retire is an independent input to Retire.
- Superseded by the phase registers below: the dedicated four-change table was the home for agentic risks, controls and evidence. The standard view's risk counts linked to its risk register.

## 24 November 2026: authoritative risk registers

The 12 December review supersedes the counts.

- Keep the 55 DevSecOps risks and 30 Agentic DevSecOps risks in their respective phase registers. The agentic theme index links to existing entries. The Markdown file preserves links without repeating risk text or evidence.
- Keep evidence-review notes in the fact check. The former theme overview remains in Git history. The worked example and presentations illustrate the lifecycle without owning risk entries.

## 26 Nov 2026, recommendation tags removed

- The `recommendation` tags and their tag key row are removed. Reason (owner): a recommendation is implicit, while exceptions such as `unverified`, `inference` and `preview` stay tagged. Advice is worded as advice.
- Superseded: the `recommendation` tag on the human gates. The gates now read "Have a person ...".

## 2 Dec 2026, readability and unified risk table layout

The 12 December review supersedes the agentic column names and panel counts.

- Glossed `DPIA`, `SBOM`, `provenance`, `CI` and `digest` in plain English on first use in the main views.
- Converted `#agentic-risk-audit` from ten separate three-column tables into the same single ten-row `.risk-table` (`Phase | Governance risks | Secure development risks`) with `<details>` disclosures used on the DevSecOps tab. Each `<summary>` leads with a bold plain-English short title (matching `#agent-risks` where indexed), all existing `agent-risk-*` and `agentic-audit-agentic-*` IDs are preserved, targeted `<details>` auto-open on hash navigation, and each Agentic phase panel links to its risk row with counts.
- Removed duplicate case summaries in the DevSecOps `.risk-evidence` blocks while keeping all verbatim quotes, caveats and unique primary-source links.
- Stacked `.risk-table` into single-column cards below `560px` and removed the unused `.risk-audit-table` styles.
- Removed `max-width` from paragraph selectors (`.hero p`, `.ai-note`, `.present-scenario`, `.present-question`, `.present-answer`) to follow `AGENTS.md` full-width text rules.

## 2 Dec 2026, risk register review (54 DevSecOps, 23 Agentic)

The 12 December review supersedes these counts and the use of empty cells.

- Removed 8 weak, duplicate or overly theoretical risks: `risk-m-g5` (ClickUp duplicate-report closure with no reported abuse), `agent-risk-ab-g1` (AWS-2025-015, non-agent build token already in `risk-b-t2`), `agent-risk-ab-t1` and `agent-risk-ar-t1` (unverified agent provenance/release analogues already covered in DevSecOps), `agent-risk-at-t2` and `agent-risk-am-t2` (frontier-eval agent collusion/log falsification run with reduced safeguards), `agent-risk-ao-t1` (non-technical recovery-advice hallucination with no realized harm), and `agent-risk-ax-g1` (inferred shutdown duplicate of `agent-risk-am-g1`). Blank cells stay blank, matching the 15 November 2026 decision.
- Moved 3 risks to match Governance vs. Secure development character: `risk-p-t2` (Plan data scoping → Governance), `risk-o-g1` (key rotation → Secure development), and `agent-risk-ad-g1` (API lacking delayed deletion → Secure development).
- Tightened 24 risk summaries across both views so every risk connects its failure to a concrete business consequence supported by its cited source.

## 12 Dec 2026, enterprise impact

- Keep a scenario when a case connects a failure to a specific consequence for customers, staff or the business. Label allegations, estimates and precautions. Standards explain controls. Only case evidence establishes the reported impact.
- The 52 DevSecOps scenarios distinguish governance decisions from engineering failures. Finding ownership and release exceptions remain advice under Build and Release. Their existing links now open the relevant panel.
- The agentic register pairs business impact with checks. It uses eight cases and links to existing evidence where phases share a case. Build and Release use conventional incidents to explain the consequences of the same permissions. The theme index links to both cases and checks, preserving all 16 former scenario links that now point to advice.
- Use a service's actual exposure, tested recovery time and tolerance to set priorities. A single score across organisations would imply likelihood and loss estimates that the reports cannot establish.
