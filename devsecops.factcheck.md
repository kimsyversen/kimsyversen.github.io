# DevSecOps fact check

## Enterprise risk review, 12 December 2026

**Verdict.** Reviewed all 54 previous DevSecOps entries and 23 agentic entries. The revised registers support 52 delivery scenarios and eight cases involving agents or AI-assisted development. Several scenarios trace different failures in the same incident. Do not add the counts or losses together. The dated reviews below describe earlier versions.

The phase assignments, scenarios and choice of business measures are interpretation by AI. The cases establish reported consequences in particular settings. A service owner needs local exposure, controls, likelihood and impact to set priorities. The outage tolerance and recovery times are illustrative. The claims portal is fictional. Its test results apply only to the paths exercised. [NIST IR 8286A Rev. 1](https://csrc.nist.gov/pubs/ir/8286/a/r1/final) supports using enterprise assets, likelihood and impact. [NIST's publication list](https://csrc.nist.gov/Projects/ssdf/publications) still lists SSDF 1.1 as final and 1.2 as draft.

### Delivery findings

Each phase link leads to the cases and their primary sources. These findings record material limits on the claims.

| Phase | Evidence and verdict |
| --- | --- |
| [Plan](devsecops.html#risks-plan) | The Polish authority attributed €72,000 to the profiling omissions. A separate penalty covered the data protection officer. Change Healthcare disrupted providers' cash flow. Accelerated payments measure assistance. Equifax documents how the intrusion spread. The US portal conviction and the Irish Meta decision are separate events. |
| [Design](devsecops.html#risks-design) | The OCC cited migration risk assessment and remediation in the Capital One penalty. The Exchange findings distinguish key validation from rotation. [Optimizely's 25 November update](https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update#:~:text=Skimmed%20payment%20cards) confirms capture in page forms and excludes card fields in provider frames. It supersedes the initial report. |
| [Code](devsecops.html#risks-code) | Dropbox confirmed copying of 130 repositories. GitHub confirmed theft of internal code. The FTC complaint about Uber and the US indictment concerning Log4j remain allegations. Australian responders independently confirmed intrusions through Log4j. |
| [Build](devsecops.html#risks-build) | The 33,000 staff hours covered one department's entire Log4j response. CircleCI recorded fewer than five customer reports of access to other systems at publication. TanStack confirmed the affected releases. OpenAI confirmed limited credential theft and deployment restrictions and found no evidence of customer data loss. |
| [Test](devsecops.html#risks-test) | The FCA considered detection likely if TSB had tested both data centres together. CrowdStrike documented the input mismatch. [Delta](https://www.sec.gov/Archives/edgar/data/27904/000002790425000004/dal-20241231.htm#:~:text=approximately%207%2C000%20cancellations%20of%20Delta%20flights) reported about 7,000 cancellations. The FTC alleged access to part of the Global Tel*Link test data. |
| [Release](devsecops.html#risks-release) | TSB's £32.7 million redress covers the migration incident as a whole. HashiCorp reported an exposed key after Codecov. OpenAI replaced its macOS signing certificate and issued new builds after Axios as a precaution. Neither reported evidence of misuse of the signing material. |
| [Deploy](devsecops.html#risks-deploy) | The SEC attributed over $460 million in trading losses to the Knight incident. Capital One estimated the population affected and reported no evidence of fraud from that data. UniSuper recovered from separate backups. LootLocker distinguishes degraded service from the longer data recovery. |
| [Operate](devsecops.html#risks-operate) | TSB recorded 225,492 complaints across the incident. The UK Information Commissioner estimated 3,883 people had card details captured at CISI. GitLab lost recent database changes while source repositories survived. The Exchange key's acquisition remains unresolved. |
| [Monitor](devsecops.html#risks-monitor) | NHS England identified 6,912 cancelled appointments and estimated over 19,000 in total. The Irish court confirmed €450,000 for both late notification and inadequate records under GDPR Article 33. The [Cyber Resilience Act reporting requirement](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) is separate. The 24 hours concern an early warning by an in-scope manufacturer. |
| [Retire](devsecops.html#risks-retire) | The Finnish court upheld the reduced €792,639 penalty. Morgan Stanley's 42 missing servers and auctioned devices are different findings. The lost J.P. Morgan messages were outside legal holds but subject to retention. The former employee used another administrator account. Atlassian distinguished 883 sites from 775 customers. |

### Agentic findings

- [Code](devsecops.html#agentic-risks-code) includes SaaStr's first-person report of deletion and recovery. Phala attributed the missing ownership check to AI-assisted code missed in testing and review. It treated roughly 100 machines as compromised. Mandiant's case 1 documents theft of code and secrets and spread to about 100 internal repositories.
- [Test](devsecops.html#agentic-risks-test) retains the research incident because private data actually became public. The agents operated with reduced safeguards in evaluations. This provides no estimate of exposure from ordinary assistant use.
- [Deploy](devsecops.html#agentic-risks-deploy) records service interruption and recovery. Railway restored all data and changed the deletion behaviour. [Operate](devsecops.html#agentic-risks-operate) uses Mandiant's case 6, an accounting workflow at a financial services provider. The investigators reported blocked transactions and about $50,000 in extra cloud charges. The organisation is unnamed.
- [Monitor](devsecops.html#agentic-risks-monitor) distinguishes theft of histories from the smaller population with API credentials exposed. [Retire](devsecops.html#agentic-risks-retire) covers unauthorised software installation after a token survived removal of Cline's triage workflow. A third party published the package. Cline reported no malicious payload or user data theft.
- Plan and Review refer to SaaStr and Phala. Build and Release refer to conventional incidents. The checks are advice. Demonstrations without external consequences, configurable permissions and reporting deadlines alone did not qualify as incidents.

### Verification and limits

- Reviewed 80 distinct external sources linked from the page. Compared all 32 block quotations to source text, including the cited PDF pages, allowing differences in whitespace and typographic quotes. The inline Commission quotation also matched. Reviewed the 20 distinct labels below.
- Chromium at 1360, 390 and 320 pixels covered the index entry, both views, 20 phase panels, register counts, case links, all 24 theme links, both presentations and the legacy redirect. All 197 previous HTML IDs remain. No page overflow, console errors or script exceptions were observed. The script-free check at 360 pixels covered both views and opening evidence.
- Testing used fallback fonts. Native fullscreen, other browser engines and controls in live enterprise environments were outside the checks.

<!-- Begin reviewed presentation text -->
```text
label	How to build and release software securely
label	From planning to retirement
label	Plan
label	Design
label	Code
label	Build
label	Test
label	Release
label	Deploy
label	Operate
label	Monitor
label	Retire
label	What can go wrong at each step?
label	How to use AI agents safely in software delivery
label	How agents pass work to each other
label	Review
label	Example: fixing one bug with agents
label	Risks and checks by theme
label	Where can agents make mistakes?
label	Tags on this page
```
<!-- End reviewed presentation text -->

# DevSecOps visual draft fact check

Checked: 15 November 2026

This draft uses a single vertical diagram to connect lifecycle phases, governance work and secure development activities. The diagram is described in `devsecops.flow.txt`. The original source review was completed on 10 November 2026; the legal-obligations risk and its additional sources were reviewed on 11 November 2026. Every quote, link and page number was rechecked against its source on 14 November 2026. The risk table was reworked on 15 November 2026: each risk now carries a documented case or statistic, checked that day.

## Scope and verdict

The ten phases and their assignments are an editorial lifecycle synthesis, not a claim that one universal lifecycle or mandatory order exists. OWASP SAMM defines five business functions (Governance, Design, Implementation, Verification, Operations), while NIST SSDF 1.1 defines four practice groups (Prepare the Organization, Protect the Software, Produce Well-Secured Software, Respond to Vulnerabilities). Neither defines this page's ten named phases. The mapping and the activity prompts below are interpretation by AI, not requirements stated by those frameworks. Their subjects are consistent with the cited framework practices: requirements and risk preparation; threat assessment; secure code and dependency practices; secure build and deployment; verification; operations, monitoring, patching and decommissioning. The release gate is a recommendation, not a universal policy. No external policy, regulatory interpretation or product capability is asserted.

## Interpretation by AI

The risk table lists consequences of skipping an activity in the same phase and lane. Each risk has two kinds of evidence: a standard that names the control, and a documented case or statistic that shows the consequence has happened. The risk wording, the phase mapping and the match between each risk and its case are interpretation by AI. A case shows that the consequence occurred at one organization; it does not give its probability or cost elsewhere, and the source does not always name the missed activity as the only cause. The table is illustrative, not exhaustive. A blank cell means no documented case was found, not that the activity carries no risk.

Standards excerpts were verified on 10 November 2026. The consolidated legal-obligations risk and its ISO/NIST sources were checked on 11 November 2026. GDPR references are conditional on the regulation applying and on the specific legal conditions. Article 30 has exceptions. A [proposal to amend its record-keeping threshold](https://data.consilium.europa.eu/doc/document/ST-10978-2026-INIT/en/pdf) (Omnibus IV, COM(2025) 501, procedure 2025/0130(COD)) is not enacted law. On 14 November 2026 the [European Parliament procedure file](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0130%28COD%29) showed "Awaiting Parliament's position in 1st reading", with 23 November 2026 as the indicative plenary date. The data recovery example concerns data-bearing media that is due for sanitization, not data that must still be retained.

### Source version status

- [NIST SP 800-218 SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) remains the final publication; [SSDF 1.2](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd) was still an initial public draft at this check. The page's NIST SSDF evidence therefore names version 1.1.
- [OWASP SAMM's current model](https://owaspsamm.org/model/) is version 2.0. [OWASP Top 10:2025](https://owasp.org/www-project-top-ten/) pages are used where cited.
- [SLSA specification 1.2](https://slsa.dev/spec/v1.2/) is marked approved on its source pages.
- [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final), published in September 2025, supersedes Rev. 1 and is used for the media sanitization claim.
- [NIST CSF 2.0](https://www.nist.gov/cyberframework) is the cited framework version. NIST SP 800-53 Rev. 5 CM-3 wording was checked against the linked publication.
- [ISO 37301:2021](https://www.iso.org/standard/75080.html) was confirmed current in 2026, with Amendment 1:2024. Its committee FAQ summarizes identification and evaluation of obligations related to an organization's products, services or activities.

## Lifecycle map review

| Phase | Governance and secure development prompts | Verdict |
|---|---|---|
| Plan | Risk owner, security level, data scope, DPIA need, initial risk, requirements, acceptance criteria and threats | Interpretation by AI. Consistent with NIST CSF 2.0 asset/risk governance and NIST SSDF 1.1 PO.1, and OWASP SAMM software requirements and application risk profile. DPIA prompt is conditional on applicable privacy law. |
| Design | Compare architecture and suppliers, record risk response and residual risk, threat model data flows and integrations, assign mitigations | Interpretation by AI. Consistent with NIST CSF 2.0 GV.RM-04 and OWASP SAMM threat assessment, supplier security and architecture practices. |
| Code | Confirm readiness and ownership; apply coding standards, change review, secret protection and dependency assessment | Interpretation by AI. Consistent with NIST SSDF 1.1 secure development, code review and component practices and OWASP SAMM secure build and secret management practices. |
| Build | Track security activity and findings; build from trusted inputs and retain source/dependency traceability | Interpretation by AI. Consistent with NIST SSDF 1.1 PS.2/PW.4 and SLSA 1.2 provenance guidance. “Trusted inputs” is a recommendation, not a guarantee. |
| Test | Compare evidence to requirements; check functionality, quality and security, including code, packages, secrets and infrastructure configuration | Interpretation by AI. Consistent with NIST IR 8397 and OWASP SAMM requirements-driven and security testing. The listed scans are examples, not a complete testing standard. |
| Release | Check controls, recovery, monitoring and findings; verify and approve a traceable version | Interpretation by AI. Not a universal release rule. The exception wording limits exceptions to time-limited ones approved by the authorized risk owner and calls for compensating controls where appropriate, consistent with OWASP SAMM Defect Tracking. |
| Deploy | Promote an approved release; verify hardening, least privilege, rollout and rollback | Interpretation by AI. Consistent with OWASP SAMM Secure Deployment, NIST CSF 2.0 PR.PS-05 and NIST SP 800-53 Rev. 5 CM-3. |
| Operate | Handover with owners and evidence; maintain service, patch flaws, manage access/backups and respond to incidents | Interpretation by AI. Consistent with OWASP SAMM Operations, NIST SSDF 1.1 RV and NIST CSF 2.0 role/accountability outcomes. |
| Monitor | Review risks and measures on a cadence; observe service/security signals and alert on suspicious activity | Interpretation by AI. Consistent with OWASP SAMM Metrics and Feedback, NIST CSF 2.0 monitoring outcomes and OWASP Top 10:2025 A09. |
| Retire | Assign closure ownership; resolve remaining access/data duties, revoke access and handle retention | Interpretation by AI. Consistent with NIST CSF 2.0 lifecycle outcome, NIST SP 800-88 Rev. 2 media sanitization and OWASP SAMM Data Protection / System Decommissioning. Retention requirements take precedence over disposal. |

The feedback sentence under the map is interpretation by AI: monitoring, incidents, changes and newly found vulnerabilities may trigger a return to planning. It describes a useful iterative practice, not a required sequence.

## Corrections in this review

- The lifecycle introduction now explicitly identifies the ten-stage map as a working interpretation, not a universal or prescribed sequence.
- Release guidance no longer implies that a system owner may accept any critical or high finding without process constraints. It calls for resolution or a time-limited exception approved by the authorized risk owner, with compensating controls where appropriate.
- The three separate GDPR risks were combined into one general legal and regulatory compliance risk. GDPR Articles 30, 35 and 24 remain as conditional examples inside its evidence details; they do not imply that all three provisions apply to every organization or processing activity.
- The Code supply-chain risk now describes a compromised or vulnerable dependency reaching downstream users. The cited NIST supply-chain definition and SSDF component-vulnerability practice support this wording; the previous claim about token theft and access to critical systems was too specific for its evidence.
- The retirement recovery risk now concerns data-bearing media due for sanitization and does not imply that retained data should be destroyed.
- Privacy compliance wording was narrowed to the controller's GDPR accountability obligation. The prior references to contracts and customer trust were not established by the cited Article 24 excerpt.
- Corrected NIST PDF destinations to the pages containing the quoted text and aligned the first-party code-testing excerpt with the exact SSDF PW.7 wording.
- Moved the missing-security-requirements risk from Governance to Secure Development under Code. NIST SSDF PO.1.2 supports the risk, while the lane assignment is an editorial classification. Superseded on 14 November 2026: the risk now sits under Plan, see below.

## Corrections on 14 November 2026

- Moved the missing-security-requirements risk from Code to Plan, still in the Secure Development lane. The page says each risk follows from skipping the activity in the same phase and lane. The Plan activity is "Security requirements"; the Code activity does not cover requirements.
- GV.RM-04 is on PDF page 21 of NIST CSWP 29, not page 22. Link corrected.
- The GV.OC-03 link pointed to a CSRC page that does not show the quoted text. It now points to PDF page 21 of NIST CSWP 29, where the text is.
- The quote labeled PW.4.4 is notional implementation example 2 under PW.4.4, not the task text. The label now says so.
- The SP 800-204D quote starts mid-sentence in the source ("In contrast to defects, an SSC attack is when"). The capital letter was restored to lower case so the quote is exact.
- Source labels now match the source headings: SLSA "(E) Build process", "OWASP Top 10:2025" before A02, A06 and A09, and "OWASP Secrets Management Cheat Sheet · 2.7.3 Revocation".
- The NIST CSF 2.0 subcategories GV.RR-02, ID.AM-05 and GV.RM-04 have no closing full stop in the source. The full stop was removed from inside the quotes.
- The Release governance quote now links to its passage.
- Governance titles "Measure: Improve" and "Closeout: Confirm" became "Measure and improve" and "Closeout". The Build subtitle became "Package from trusted inputs".
- The lifecycle introduction was reworded so that only the phase mapping is called an interpretation by AI. The footer now says "the activity in the same phase and lane" instead of "the activity above it".
- `devsecops.flow.txt` now uses the same activity titles as the page.

## Rework on 15 November 2026

The owner asked for risks that are real and apply to an enterprise. Each risk now has one documented case or statistic beside its standard, and each consequence is written as a concrete event. Reasons are in `devsecops.decisions.md`.

- Removed four risks. "Critical service goes unclassified" (Plan) and "Security sign-off lacks test evidence" (Test): no documented case found. "Security findings go untracked" (Build) and "Open actions lose ownership at handover" (Operate): they repeated the unpatched-flaw risk under Operate and the follow-up risk under Monitor. The governance cells for Code, Build, Test and Operate are blank.
- "Accepted risk lacks stakeholder review" (Release) became the go-live risk. "Risk response left undefined" (Design) became the risk of a major technology change without a risk assessment.
- All 21 case quotes were checked against their sources on 15 November 2026. Eighteen were checked against the downloaded page or PDF. The FTC, SEC and US Department of Justice pages refuse scripted downloads and were read in a browser the same day; the quotes are on the live pages.
- Verdicts on wording. The FTC quote is an allegation in a complaint that Uber settled, and the label says so. The SEC, OCC, FCA, EDPB and Irish DPC items are regulator findings or decisions. The Capital One intrusion item is a jury conviction of 17 June 2022. The OCC release on Capital One does not mention the 2019 breach, so the Design risk names only the fine. The Meta decision says the passwords were stored "inadvertently", so the Plan risk says requirements were "missing or not carried through". The CISA XZ Utils alert reports embedded malicious code, not a confirmed break-in, so the Code risk says the dependency "gives attackers a way in". The Toyota Bank decision is dated 18 December 2024 and was published by the EDPB on 7 May 2025; 72 000 € is the part of the 132 000 € fine for Articles 30 and 35.
- The OWASP Top 10:2025 A01 statistic covers broken access control in tested applications. Using it for the threat-modeling risk is interpretation by AI.
- The US House Oversight Committee report on Equifax supports four risks with four separate findings (accountability, unencrypted data, patching, monitoring).
- A case against Optus was considered and left out: at the time of the check it rested on allegations before a court.

### Secure development risks

| Phase | Risk | Standard: verified excerpt and source | Case or statistic: verified excerpt and source |
|---|---|---|---|
| Plan | Security requirements are missing or not carried through, and the product stores passwords without encryption. | “Identify and document all security requirements for organization-developed software to meet, and maintain the requirements over time.” [NIST SSDF 1.1 · PO.1.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=14) | “MPIL notified the DPC that it had inadvertently stored certain passwords of social media users in ‘plaintext’ on its internal systems” [Irish Data Protection Commission · Meta fined €91 million, 2024](https://www.dataprotection.ie/en/news-media/press-releases/DPC-announces-91-million-fine-of-Meta#:~:text=MPIL%20notified%20the%20DPC%20that%20it%20had%20inadvertently%20stored%20certain%20passwords%20of%20social%20media%20users%20in%20%E2%80%98plaintext%E2%80%99%20on%20its%20internal%20systems) |
| Plan | Sensitive data is left out of scope and stays unencrypted, so a break-in exposes it. | “protection requirements concerning confidentiality, integrity, availability, and authenticity of all data assets” [OWASP Top 10:2025 A06 · Requirements and Resource Management](https://top10.owasp.org/2025/A06_2025-Insecure_Design/#:~:text=protection%20requirements%20concerning%20confidentiality%2C%20integrity%2C%20availability%2C%20and%20authenticity%20of%20all%20data%20assets) | “Attackers sent 9,000 queries on these 48 databases, successfully locating unencrypted personally identifiable information (PII) data 265 times.” [US House Oversight Committee · Equifax breach report, 2018](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf#page=3) |
| Design | Abuse paths are left open, and users reach data or functions they should not. | “Threat modeling is a structured activity for identifying, evaluating, and managing system threats, architectural design flaws, and recommended security mitigations.” [OWASP SAMM · Threat Modeling](https://owaspsamm.org/model/design/threat-assessment/stream-b/#:~:text=Threat%20modeling%20is%20a%20structured%20activity%20for%20identifying%2C%20evaluating%2C%20and%20managing%20system%20threats%2C%20architectural%20design%20flaws%2C%20and%20recommended%20security%20mitigations.) | “100% of the applications tested were found to have some form of broken access control.” [OWASP Top 10:2025 A01 · Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/#:~:text=100%25%20of%20the%20applications%20tested%20were%20found%20to%20have%20some%20form%20of%20broken%20access%20control.) |
| Code | A credential left in code is found by intruders and used to reach customer data. | “The product contains hard-coded credentials, such as a password or cryptographic key.” [MITRE CWE-798 · Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798.html#:~:text=The%20product%20contains%20hard%2Dcoded%20credentials%2C%20such%20as%20a%20password%20or%20cryptographic%20key.) | “intruders had again accessed consumer data the company stored on its third-party cloud provider’s servers by using an access key an Uber engineer had posted on a code-sharing website.” [FTC · allegation in its revised complaint, settled by Uber, 2018](https://www.ftc.gov/news-events/news/press-releases/2018/04/uber-agrees-expanded-settlement-ftc-related-privacy-security-claims#:~:text=intruders%20had%20again%20accessed%20consumer%20data%20the%20company%20stored%20on%20its%20third%2Dparty%20cloud%20provider%E2%80%99s%20servers%20by%20using%20an%20access%20key%20an%20Uber%20engineer%20had%20posted%20on%20a%20code%2Dsharing%20website.) |
| Code | A compromised or vulnerable dependency enters the product and gives attackers a way in. | “an SSC attack is when a malicious party tampers with the steps, artifacts, or actors within the chain to compromise the consumers of a software artifact down the line.” [NIST SP 800-204D · Software supply chain attacks](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-204D.pdf#page=15); “Build into the toolchain automatic detection of known vulnerabilities in software components.” [NIST SSDF 1.1 · PW.4.4, example 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=22) | “malicious code being embedded in XZ Utils versions 5.6.0 and 5.6.1.” [CISA · XZ Utils alert, CVE-2024-3094, 2024](https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094#:~:text=malicious%20code%20being%20embedded%20in%20XZ%20Utils%20versions%205.6.0%20and%205.6.1.) |
| Code | A flaw in the company’s own code goes unnoticed, and attackers use it to steal data. | “Help identify vulnerabilities so that they can be corrected before the software is released to prevent exploitation.” [NIST SSDF 1.1 · PW.7](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=23) | “Internet-facing MOVEit Transfer web applications were infected with a web shell named LEMURLOOT, which was then used to steal data from underlying MOVEit Transfer databases.” [CISA and FBI · Advisory AA23-158A on MOVEit, 2023](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a#:~:text=Internet%2Dfacing%20MOVEit%20Transfer%20web%20applications%20were%20infected%20with%20a%20web%20shell%20named%20LEMURLOOT%2C%20which%20was%20then%20used%20to%20steal%20data%20from%20underlying%20MOVEit%20Transfer%20databases.) |
| Build | The build system is tampered with, and malicious code ships to customers inside a trusted release. | “An adversary introduces an unauthorized change to a build output through tampering of the build process” [SLSA 1.2 · (E) Build process](https://slsa.dev/spec/v1.2/threats#:~:text=An%20adversary%20introduces%20an%20unauthorized%20change%20to%20a%20build%20output%20through%20tampering%20of%20the%20build%20process) | “The adversary enjoyed longstanding, covert access to the build process that SolarWinds uses for Orion” [CISA · Emergency Directive 21-01 on SolarWinds Orion, 2020](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise-closed#:~:text=The%20adversary%20enjoyed%20longstanding%2C%20covert%20access%20to%20the%20build%20process%20that%20SolarWinds%20uses%20for%20Orion) |
| Test | A check meant to stop faulty releases does not work, and a bad update crashes the systems it reaches. | “ensure that the implemented security controls operate as expected and satisfy the project’s stated security requirements” [OWASP SAMM · Requirements-driven Testing](https://owaspsamm.org/model/verification/requirements-driven-testing/#:~:text=ensure%20that%20the%20implemented%20security%20controls%20operate%20as%20expected%20and%20satisfy%20the%20project%E2%80%99s%20stated%20security%20requirements) | “This parameter count mismatch evaded multiple layers of build validation and testing” [CrowdStrike · Channel File 291 root cause analysis, 2024](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf#page=2) |
| Release | A release file is changed after the build, and customers run the attacker’s version. | “SLSA Build L2 covers tampering of the artifact or provenance after the build.” [SLSA 1.2 · Verifying Artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts#:~:text=SLSA%20Build%20L2%20covers%20tampering%20of%20the%20artifact%20or%20provenance%20after%20the%20build.) | “someone had gained unauthorized access to our Bash Uploader script and modified it without our permission.” [Codecov · Bash Uploader security update, 2021](https://about.codecov.io/security-update/#:~:text=someone%20had%20gained%20unauthorized%20access%20to%20our%20Bash%20Uploader%20script%20and%20modified%20it%20without%20our%20permission.) |
| Deploy | A misconfigured cloud service goes live, and an outsider downloads the data behind it. | “missing appropriate security hardening across any part of the application stack or improperly configured permissions on cloud services” [OWASP Top 10:2025 A02 · Security Misconfiguration](https://top10.owasp.org/2025/A02_2025-Security_Misconfiguration/#:~:text=missing%20appropriate%20security%20hardening%20across%20any%20part%20of%20the%20application%20stack%20or%20improperly%20configured%20permissions%20on%20cloud%20services) | “She then used those misconfigured accounts to hack in and download the data of more than 30 entities, including Capital One bank.” [US Department of Justice · Capital One intrusion conviction, 2022](https://www.justice.gov/usao-wdwa/pr/former-seattle-tech-worker-convicted-wire-fraud-and-computer-intrusions#:~:text=She%20then%20used%20those%20misconfigured%20accounts%20to%20hack%20in%20and%20download%20the%20data%20of%20more%20than%2030%20entities%2C%20including%20Capital%20One%20bank.) |
| Operate | A known flaw is not patched, and attackers use it to break in. | “Help ensure that vulnerabilities are remediated in accordance with risk to reduce the window of opportunity for attackers.” [NIST SSDF 1.1 · RV.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=26) | “Equifax, however, did not fully patch its systems.” [US House Oversight Committee · Equifax breach report, 2018](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf#page=2) |
| Monitor | Monitoring is not working, and data theft goes unseen for months. | “Without logging and monitoring, attacks and breaches cannot be detected” [OWASP Top 10:2025 A09 · Security Logging and Alerting Failures](https://top10.owasp.org/2025/A09_2025-Security_Logging_and_Alerting_Failures/#:~:text=Without%20logging%20and%20monitoring%2C%20attacks%20and%20breaches%20cannot%20be%20detected) | “Equifax did not see the data exfiltration because the device used to monitor ACIS network traffic had been inactive for 19 months due to an expired security certificate.” [US House Oversight Committee · Equifax breach report, 2018](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf#page=3) |
| Retire | An account or credential is not switched off, and an intruder uses it to get in. | “When secrets are no longer required or potentially compromised, you must securely revoke them to restrict access.” [OWASP Secrets Management Cheat Sheet · 2.7.3 Revocation](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet#273-revocation) | “The victim organization confirmed that this account was not disabled immediately following the employee’s departure.” [CISA · Advisory AA24-046A, 2024](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-046a#:~:text=The%20victim%20organization%20confirmed%20that%20this%20account%20was%20not%20disabled%20immediately%20following%20the%20employee%E2%80%99s%20departure.) |
| Retire | Hardware is disposed of without tracking the data on it, and customer data leaves the company’s control. | “Media sanitization refers to a process that renders access to target data on the media infeasible for a given level of effort.” [NIST SP 800-88 Rev. 2 · Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final#:~:text=Media%20sanitization%20refers%20to%20a%20process%20that%20renders%20access%20to%20target%20data%20on%20the%20media%20infeasible%20for%20a%20given%20level%20of%20effort.) | “failed to maintain appropriate inventory of customer data stored on the decommissioned hardware devices.” [OCC · Morgan Stanley fined $60 million, 2020](https://www.occ.gov/news-issuances/news-releases/2020/nr-occ-2020-134.html#:~:text=failed%20to%20maintain%20appropriate%20inventory%20of%20customer%20data%20stored%20on%20the%20decommissioned%20hardware%20devices.) |

### Governance risks

| Phase | Risk | Standard: verified excerpt and source | Case or statistic: verified excerpt and source |
|---|---|---|---|
| Plan | Nobody is accountable for security, so agreed policy is not carried out and weaknesses stay open. | “Roles, responsibilities, and authorities related to cybersecurity risk management are established, communicated, understood, and enforced” [NIST CSF 2.0 · GV.RR-02](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf#page=22) | “a lack of accountability and no clear lines of authority in Equifax’s IT management structure existed, leading to an execution gap between IT policy development and operation.” [US House Oversight Committee · Equifax breach report, 2018](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf#page=4) |
| Plan | A legal duty is missed, and a regulator fines the company. | “Identify compliance obligations related to the organization's products, services, or activities, and evaluate compliance risks” [ISO 37301 · ISO/TC 309 FAQ, question 12](https://committee.iso.org/files/live/sites/tc309/files/FAQ%2037301/ISO%2037301%20FAQs%2C%20May%202022.pdf); “Legal, regulatory, and contractual requirements regarding cybersecurity” [NIST CSF 2.0 · GV.OC-03](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf#page=21); Conditional GDPR examples: “a description of the categories of data subjects and of the categories of personal data” [GDPR · Article 30](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng#art_30); “likely to result in a high risk to the rights and freedoms of natural persons” [GDPR · Article 35](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng#art_35); “to ensure and to be able to demonstrate that processing is performed in accordance with this Regulation.” [GDPR · Article 24](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng#art_24) | “a fine of 72 000 € for infringement of Articles 30(1), 35(1,7) of the GDPR” [EDPB · Polish authority fines Toyota Bank Polska, decision of 2024](https://www.edpb.europa.eu/news/national-news/2025/polish-sa-administrative-fine-132-000-eu-improper-positioning-dpo-and_en#:~:text=a%20fine%20of%2072%20000%20%E2%82%AC%20for%20infringement%20of%20Articles%2030%281%29%2C%2035%281%2C7%29%20of%20the%20GDPR) |
| Design | A major technology change goes ahead without a risk assessment, and a regulator fines the company. | “Strategic direction that describes appropriate risk response options is established and communicated” [NIST CSF 2.0 · GV.RM-04](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf#page=21) | “the bank's failure to establish effective risk assessment processes prior to migrating significant information technology operations to the public cloud environment” [OCC · Capital One fined $80 million, 2020](https://www.occ.gov/news-issuances/news-releases/2020/nr-occ-2020-101.html#:~:text=the%20bank%27s%20failure%20to%20establish%20effective%20risk%20assessment%20processes%20prior%20to%20migrating%20significant%20information%20technology%20operations%20to%20the%20public%20cloud%20environment) |
| Build | Findings are not collected in one place, so nobody sees which weaknesses keep coming back and training and awareness are aimed at guesses. | “The type or category of the defect, which suggests areas where the development team needs further training.” [OWASP SAMM · Defect Management Metrics and Feedback](https://owaspsamm.org/model/implementation/defect-management/stream-b/#:~:text=The%20type%20or%20category%20of%20the%20defect%2C%20which%20suggests%20areas%20where%20the%20development%20team%20needs%20further%20training.) Verified 2026-11-15 | “Vulnerabilities were not adequately tracked, prioritized, and monitored to ensure timely remediation.” [US House Oversight Committee · Equifax breach report, 2018](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf#page=69) Verified 2026-11-15 on PDF page 69. Partial fit: the report names missing tracking, not missing training. |
| Release | A go-live is approved before the system is ready, and customers lose access to the service. | “all relevant stakeholders have a solid understanding of the imposed risk.” [OWASP SAMM · Defect Tracking](https://owaspsamm.org/model/implementation/defect-management/stream-a/#:~:text=all%20relevant%20stakeholders%20have%20a%20solid%20understanding%20of%20the%20imposed%20risk.) | “TSB failed to organise and control the IT migration programme adequately” [FCA · TSB fined £48.65m, 2022](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings#:~:text=TSB%20failed%20to%20organise%20and%20control%20the%20IT%20migration%20programme%20adequately) |
| Deploy | Code reaches production without a controlled deployment, and a faulty rollout causes heavy losses. | “Implement approved configuration-controlled changes to the system” [NIST SP 800-53 Rev. 5 · CM-3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf#page=125) | “Did not have adequate controls and procedures for code deployment and testing for its equity order router.” [SEC · Knight Capital charged after a loss of more than $460 million, 2013](https://www.sec.gov/newsroom/press-releases/2013-222#:~:text=Did%20not%20have%20adequate%20controls%20and%20procedures%20for%20code%20deployment%20and%20testing%20for%20its%20equity%20order%20router.) |
| Monitor | Nobody checks that required fixes were made, and an attack hits the systems left unpatched. | “centrally monitor and regularly report on SLA breaches.” [OWASP SAMM · Defect Tracking](https://owaspsamm.org/model/implementation/defect-management/stream-a/#:~:text=centrally%20monitor%20and%20regularly%20report%20on%20SLA%20breaches.) | “the Department had no formal mechanism for assessing whether NHS organisations had complied with its advice and guidance.” [UK National Audit Office · WannaCry and the NHS, 2017](https://www.nao.org.uk/wp-content/uploads/2017/10/Investigation-WannaCry-cyber-attack-and-the-NHS.pdf#page=8) |
| Retire | Personal data is kept with no end date, and a regulator fines the company. | “You have retention requirements for data, and you destroy backups in a timely manner after the relevant retention period ends” [OWASP SAMM · Data Protection](https://owaspsamm.org/model/operations/operational-management/stream-a/#:~:text=You%20have%20retention%20requirements%20for%20data%2C%20and%20you%20destroy%20backups%20in%20a%20timely%20manner%20after%20the%20relevant%20retention%20period%20ends) | “The Finnish SA imposed an administrative fine of 856,000 euros on the controller for failing to define storage period of customer account data.” [EDPB · Finnish authority fines Verkkokauppa.com, 2024](https://www.edpb.europa.eu/news/national-news/2024/finnish-sa-administrative-fine-eu-856000-failing-define-storage-period_en#:~:text=The%20Finnish%20SA%20imposed%20an%20administrative%20fine%20of%20856%2C000%20euros%20on%20the%20controller%20for%20failing%20to%20define%20storage%20period%20of%20customer%20account%20data.) |

The three-lane layout and the governance summaries are interpretation by AI. The retirement governance prompt is also interpretation by AI, based on the supplied lifecycle description. The single legal and regulatory risk is a general compliance risk category, not a complete register of laws, regulations or other obligations that apply to a particular organization. Its GDPR references are examples only. The page does not determine which laws apply or claim these are formal organizational requirements.

## Verification gaps

The case presentation is a supplied exercise brief. This content verification did not assess organization-specific policy, applicability of privacy laws, implementation, or the completeness of the risk list. The search for cases was not exhaustive: a blank cell records that no case was found in this search. On 14 November 2026 EUR-Lex showed "temporarily not fully available" and did not serve the GDPR page in repeated tries over more than three hours. A fresh Internet Archive fetch that day landed on the same notice. The three GDPR links are therefore not checked on the live site for this date. The GDPR excerpts and the `art_24`, `art_30` and `art_35` anchors were verified two other ways that day: against the Official Journal text served by the EU Publications Office (CELEX 32016R0679), and against the [Internet Archive copy of the linked EUR-Lex page from 13 November 2026](https://web.archive.org/web/20261113053822/https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). On 15 November 2026 EUR-Lex still showed the same notice, in a scripted fetch and in a browser, so the three GDPR links remain unchecked on the live site. The ISO 37301 status page was rechecked on 14 November 2026: published, confirmed in 2026, with Amendment 1:2024.

---

# Agentic DevSecOps view fact check (carried over from the former separate page)


Checked: 15 November 2026

### Scope and verdict

All 21 quotes on `agentic-devsecops.html` were found word for word in the sources fetched on 15 November 2026. Straight quotes in the sources are shown as typographic quotes on the page. The 8 quotes from the OWASP Top 10 for Agentic Applications 2026 were checked against text extracted from the PDF with `pdftotext -layout`, after joining lines and turning curly quotes into straight ones. The "without clear visibility" quote starts mid-sentence, and the "Issue short-lived" quote stops before the end of its sentence.

### Interpretation by AI

- The ten phases, the agent task in each phase, and every input and output are interpretation by AI. No source prescribes this flow.
- The risk lines under each phase (which of the four changes applies there, and how) are interpretation by AI. No source maps risks to these phases.
- The four human gates are a recommendation. The sources support human approval of high-impact actions in general. The gate at Retire rests on the ASI02 passage quoted in the Human approval row, which lists "delete" among the actions that need human confirmation.
- Grouping the sources into four changes, and the wording of each risk and control summary, is interpretation by AI.
- The sources describe LLM applications, one vendor's coding agent, and build provenance. None of them describes this ten-phase flow.

### Links

The 12 text links were opened in a browser on 15 November 2026 and land on the quoted passage. The heading link's anchor id was confirmed in the page source, not opened. The GitHub page was fetched at `/copilot/concepts/agents/cloud-agent/risks-and-mitigations`, which redirects to the address below. The heading quote links to the heading's own anchor, because a text link matched the page's side menu first.

The 8 agentic top 10 quotes link to the document's landing page and give the printed page number in the link label. Reason: the PDF is served as a download, so a link cannot open it at a page. The landing page was opened on 15 November 2026.

### Sources

| Source | URL | Version status |
|---|---|---|
| OWASP Top 10 for LLM Applications 2025, LLM01 Prompt Injection | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | 2025 list, current on the site |
| OWASP Top 10 for LLM Applications 2025, LLM06 Excessive Agency | https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ | 2025 list, current on the site |
| GitHub Docs, Risks and mitigations for Copilot cloud agent | https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations | Living page, no version number |
| SLSA 1.2, Provenance | https://slsa.dev/spec/v1.2/provenance | Status: Approved |
| OWASP Top 10 for Agentic Applications 2026 (PDF, 57 pages, file name `OWASP-Top-10-for-Agentic-Applications-2026-12.6-1.pdf`) | https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ | Landing page dated December 9, 2025 |

### Quote review

| Row | Quote starts | Source | Verdict |
|---|---|---|---|
| Untrusted input, risk | "Indirect prompt injections occur when" | LLM01 | Confirmed |
| Untrusted input, risk | "Due to inherent weaknesses in how natural-language instructions" | Agentic top 10, ASI01, page 9 | Confirmed |
| Untrusted input, risk | "Users can include hidden messages in issues" | GitHub | Confirmed |
| Untrusted input, control | "Separate and clearly denote untrusted content" | LLM01, mitigation 6 | Confirmed |
| Untrusted input, control | "Treat all natural-language inputs" | Agentic top 10, ASI01, mitigation 1, page 10 | Confirmed |
| Untrusted input, control | "Comments from users without write access" | GitHub | Confirmed |
| Agent access, risk | "Excessive Agency is the vulnerability that" | LLM06 | Confirmed |
| Agent access, risk | "Without a distinct, governed identity of its own" | Agentic top 10, ASI03, page 15 | Confirmed |
| Agent access, control | "Limit the permissions that LLM extensions" | LLM06, mitigation 4 | Confirmed |
| Agent access, control | "Issue short-lived, narrowly scoped tokens per task" | Agentic top 10, ASI03, mitigation 1, page 17 | Confirmed |
| Agent access, control | "Copilot cloud agent only has the ability to push" | GitHub | Confirmed |
| Human approval, risk | "The root cause of Excessive Agency is typically" | LLM06 | Confirmed |
| Human approval, risk | "Because agents plan, persist, and delegate autonomously" | Agentic top 10, ASI08, page 30 | Confirmed |
| Human approval, control | "Utilise human-in-the-loop control" | LLM06, mitigation 6 | Confirmed |
| Human approval, control | "Require explicit authentication for each tool invocation" | Agentic top 10, ASI02, mitigation 2, page 14 | Confirmed |
| Human approval, control | "Draft pull requests created by Copilot cloud agent" | GitHub | Confirmed |
| Traceable handoffs, risk | "without clear visibility into what agents are doing" | Agentic top 10, Letter from the Agentic Top 10 Leaders, page 7 | Confirmed |
| Traceable handoffs, risk | "Administrators can lose sight of agents' work" | GitHub, heading text | Confirmed |
| Traceable handoffs, control | "It's the verifiable information about software artifacts" | SLSA | Confirmed |
| Traceable handoffs, control | "Record all inter-agent messages" | Agentic top 10, ASI08, mitigation 10, page 32 | Confirmed |
| Traceable handoffs, control | "Copilot cloud agent's commits are authored by Copilot" | GitHub | Confirmed |

### Gaps

- The quote check was a one-off script run during drafting. No reusable check for this page is in `scripts/`.
- NIST SP 800-218A was not read in full and is not cited.
- From the OWASP Top 10 for Agentic Applications 2026, the pages read in full are the letter (7) and the quoted parts of ASI01, ASI02, ASI03, ASI04 and ASI08 (pages 9 to 17, 20, 30 and 32). The other entries and the appendices were only skimmed. ASI04 to ASI07, ASI09 and ASI10 are not quoted.
- Page numbers for the agentic top 10 are the numbers printed in the page footer. The PDF viewer's page count is one higher.

The merge on 15 November 2026 moved the text without changing quotes or links. Not rechecked against sources on that date.

Monitor and Retire were added to the agentic view on 15 November 2026. Their tasks, inputs, outputs and risk lines are interpretation by AI and carry the `inference` tag. No quote or link was added or changed, so no source was fetched again.

Gap: no source was read on retiring a service that agents run. The Retire risk line on revoking credentials held by agents is interpretation by AI and has no quote of its own.

## Risk audit, round 1, 15 November 2026

Scope: the phase risk table (all ten phases) and the four agent changes.

- Phase coverage: every phase has at least one risk. The governance cells for Code, Test and Operate are blank. The page says a blank cell means no documented case was found. Risk counts in the lifecycle map match the table.
- Agent changes had no case, only standards. Three cases were added on 15 November 2026:
  - Untrusted input: Embrace The Red write-up of CVE-2025-53773 (GitHub Copilot in VS Code), 12 August 2025. Quote read on the live page. A researcher demonstration, not an attack seen in the wild. NVD lists Visual Studio 2022 17.14 before 17.14.12 as affected. The NVD description says "command injection" and does not mention prompt injection, so the researcher's post is the source for the mechanism.
  - Human approval: same post, quote about the setting `chat.tools.autoApprove` disabling confirmations.
  - Agent access: The Register, 22 July 2025, read the same day. A press report of the SaaStr founder's account of a Replit agent. No Replit primary document was found; Replit's own blog post is quoted only second-hand. Figures on deleted records differ between outlets, so none is used.
- Traceable handoffs: no documented case read. Replit "invented data" was considered and left out because it concerns false output, not a missing handoff record.
- Considered and left out: Amazon Q Developer extension 1.84.0 (AWS-2025-015, CVE-2025-8217). AWS says the malicious code came in through an inappropriately scoped GitHub token and did not run because of a syntax error. It supports a Build supply-chain risk, not a harm done by an agent.
- Per-phase agent risk lines remain `[inference]`. Only the four change-level risks carry cases.

## Risk audit, round 2, 15 November 2026

- Quote check: 73 quotes on the page were compared with their sources by script on 15 November 2026. 58 matched the downloaded page or PDF, including the OWASP agentic top 10 PDF (all 8 quotes). The FTC, SEC and DOJ quotes were read on the live pages in a browser. The FCA page returned 503 on the live site; its quote matched the Internet Archive copy of 31 October 2026. EUR-Lex returned no page to scripts, so the three GDPR quotes keep the earlier archive and Official Journal check.
- Traceable handoffs: searched again. Press and vendor blog accounts describe agents deleting data where the agent's own account was the only record, but no source with logs or a postmortem was found. The page now says no case with a primary source was found.
- Per-phase agent risk lines: no case found for any single phase. The page now calls them theoretical.
- Not claimed: the 48,000-file Claude Code report is unverified and was left out.

## Risk audit, round 3, 15 November 2026

No page edits in this round. Page text unchanged since round 2.

- GDPR Articles 30, 24 and 35 quotes: EUR-Lex returns a bot wall (about 1.5k characters) live, so those reads were not valid. Matched exactly, all three, in the Official Journal text (CELEX 32016R0679, HTML, 350k characters) in the Internet Archive copy of 2 January 2026, read in a browser. Verdict: match to the official source. A live read of gdpr-info.eu (unofficial mirror) also matched.
- Quote script re-run in round 3: 73 quotes, 58 matched. The 15 misses were each re-read fresh in round 3: 3 GDPR (above), FTC, SEC and DOJ (live pages, browser, match), FCA (live site 503, Internet Archive copy of 31 October 2026, match), and 8 OWASP (text of the linked agentic PDF, match).
- Result: every quote matches its source. No findings.

## Worked example added, 15 November 2026

The table "Example: fixing one bug with agents" in the agentic view is made up: the issue and pull request numbers, the 200 test requests and the 50 refusals in ten minutes come from no source. It is interpretation by AI and carries the `inference` tag. The ownership check, the two tests and the alert on 50 refusals repeat the controls for threat I on `threatmodelling.html`. No quote or link to an outside source was added, so no source was fetched.

## Statement-by-statement re-verification, 23 November 2026

Eight review rounds, each with an auditor and a separate verifier for every finding. Rounds 7 and 8 had no findings.

- Quotes: re-checked verbatim against live sources (CISA, OCC, FCA, SEC, FTC, EDPB, DPC, Codecov, The Register, Embrace The Red, GitHub Docs, Equifax, NAO, CrowdStrike, NIST CSF, SSDF, SP 800-204D, SP 800-53, SP 800-88, SLSA, CWE-798, OWASP Top 10, LLM Top 10, Agentic Top 10, SAMM). GDPR Articles 24, 30 and 35 confirmed on gdpr-info.eu.
- Label corrections: Meta cites Articles 5(1)(f), 32(1), 33(1) and 33(5); the TSB £48.65m is the FCA (£29.75m) and PRA (£18.9m) fine together; the SolarWinds quote is in ED 21-01 Supplemental Guidance v3 (6 Jan 2021), not the 13 Dec 2020 directive.
- Case-fit caveats added: Meta, Equifax, TSB, CrowdStrike, Morgan Stanley, A01 statistic, MOVEit (zero-day in a vendor product).
- Risk wording: the SolarWinds line says "inside a trusted release" because the CISA quote does not name updates.
- Not re-fetched live: DOJ Capital One page (bot challenge; sentence attributed to the DOJ release by press), NIST RV.2 full wording, EUR-Lex GDPR text.
- The Embrace The Red "YOLO mode" quote joins two nearby paragraphs; one check read it as continuous, two as stitched. The 24 November consolidation removed the joined quotation with the duplicate theme table.

## Selected-phase trace, 24 November 2026

- The trace visualizes the page's lifecycle interpretation. Handoff labels were checked against the existing inputs and outputs, including the Release recommendation, approval before Deploy, and Monitor's alerts for Operate and tickets and issues for Plan. The four proposed human gates retain their recommendation tags. Feedback from any phase is a choice in this lifecycle model.
- Compared all 73 quote elements and the three evidence and example tables with the pre-edit page. Their wording, labels and source links match. Existing public anchors and retained local links were checked. The trace introduces no new sourced claims.
- In Chromium, tested all phase selections in both views at 320, 390, 768, 820 and 1280 px, the Release, Monitor and Retire paths, shared phase and evidence links, feedback links, print styles, the script-free fallback and the index link. Other browser engines were not exercised.

## Evidence and coverage checks

- **Phase coverage, 24 November 2026.** Reviewed ten phase panels in each view, the 22 risks in the original HTML table and the four agent themes. The audit covers governance and secure development in every phase of both views. DevSecOps includes Design and Agentic DevSecOps has a separate Review phase. See [Risks by phase](devsecops.html#risks-by-phase) and [Agentic phase risks](devsecops.html#agentic-risk-audit).
- **Source review, 24 November 2026.** Opened all 84 distinct external source URLs and checked the case statements against the evidence. Narrowed wording where the investigation established an outcome and left the upstream decision unknown. The password and data requirements cases support the observed failure while leaving the original decisions unknown. The Exchange Online findings link to the original board report reproduced in the congressional record. The FCA's 2026 review establishes observed approvals and exceptions at firms. GitHub documents configurable approvals. The Hugging Face evidence concerns internal evaluations, and the Railway case concerns a historical difference in dashboard and API protections.
- **2026 relevance.** Reviewed current vendor and regulator reports for trust boundaries in development tools, builds and releases, verification of access controls, product incident reporting, agent changes and activity records. Verizon's 2026 DBIR provides observed industry context for vulnerability exploitation and third-party involvement. At the time of the review, NIST listed SSDF 1.1 as final and 1.2 as a draft. [Verizon 2026 DBIR summary](https://www.verizon.com/about/news/breach-industry-wide-dbir-finds) · [NIST SSDF publications](https://csrc.nist.gov/Projects/ssdf/publications) · [OWASP Agentic Top 10](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
- **Scope of conclusions.** Relative priority depends on the affected business service, its owner, current controls, likelihood and business impact. Public cases establish relevance and help test the risk wording. Their frequency or severity cannot establish an individual enterprise's exposure. [NIST IR 8286A Rev. 1](https://csrc.nist.gov/pubs/ir/8286/a/r1/final)

## Consolidated phase risks, 24 November 2026

The DevSecOps view groups all 55 scenarios from the 24 November audit in the existing Risks by phase table. The 22 scenarios that overlap the earlier table retain their original source excerpts. Evidence descriptions and links come from the audited register. The source review and its limitations are recorded in [Evidence and coverage checks](#evidence-and-coverage-checks). Sources were not fetched again for this layout change. Chromium checks at 1280 and 375 pixels passed for the original phase fragment, opening the evidence and page width. Static checks confirmed all 55 audit entries, all 10 panel counts, the existing quotes and the public fragments.

## Presentation mode, 24 November 2026

The slides use the existing phase activities, risk summaries and claims portal example. They introduce no new sourced claims. Chromium at 1280, 375 and 320 pixels passed checks for slide order, keyboard navigation, reveals, direct links, dismissal, return focus and page width. Browser fullscreen was not exercised.

## Presentation lesson, 24 November 2026

The lesson uses the fictional claims portal throughout. The prompts and sample answers illustrate the existing phase activities and agent handoffs. They add no sourced claims. The phase reference stays linked to the risk register or full agentic example. Chromium at 1280, 375 and 320 pixels confirmed that prompts fit above the fold at a height of 640 pixels, answers start hidden, chapter indicators follow the phase, and slide links and navigation still work.

## Growing lifecycle diagram, 24 November 2026

Both presentations now start at Plan. Each slide adds the next phase to the diagram and marks it as current. Shared slide links still open at their specified phase with the preceding phases shown. Example answers start open. Chromium at 1280, 820, 375 and 320 pixels verified the node order, connectors, current phase, answer state, slide links, and navigation. At 640 pixels tall the prompts fit without scrolling.

## Risk register and heading audit, 24 November 2026

- Rechecked all 49 quotations retained in the page. Normalized whitespace and typographic punctuation. 43 matched directly in the automated fetch. The other six matched in the [Official Journal GDPR PDF](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?afsrc=1&uri=CELEX%3A32016R0679) (Articles 24, 30 and 35), the [FTC's official copy of the Uber release](https://search.ftc.gov/news-events/news/press-releases/2018/04/uber-agrees-expanded-settlement-ftc-related-privacy-security-claims), the [SEC Knight Capital release](https://www.sec.gov/newsroom/press-releases/2013-222), and the [DOJ Capital One release](https://www.justice.gov/usao-wdwa/pr/former-seattle-tech-worker-convicted-wire-fraud-and-computer-intrusions). The older EUR-Lex article HTML returned a verification challenge, so the page links to the PDF passages.
- Confirmed the two paragraphs in the researcher's account. The public page no longer uses the joined quotation because the theme index links to the agentic phase risks. The earlier gap for NIST RV.2 closed on a direct match to [SP 800-218, PDF page 26](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=26).
- The case summaries and their historical verification were carried forward. This pass rechecked the quotations and did not re-review all case descriptions.
- The strict anchor check passed across the tracked HTML. All five builders reproduced the heading IDs and links in an isolated copy. Chromium at 1280 and 375 pixels checked the index and published pages, hidden-tab anchors, the theme-to-risk links, and horizontal scroll on DevSecOps. No script errors were reported in those routes.

## Legacy Agentic DevSecOps redirect, 28 November 2026

- Compared the redirect with the two standalone revisions (`a197de1` and `ef23f52`) and the destination document. All 26 historical IDs resolve in the Agentic view. The two tag-key IDs open the shared heading with Agentic selected. Existing destination IDs and links are preserved.
- Percent-encoded historical fragments resolve to their sections. Missing, malformed and unrelated fragments open the Agentic overview. With JavaScript disabled, the refresh and manual link go to the overview, both views remain readable, and neither switch link is marked current. Section-level redirecting requires JavaScript. [HTML refresh](https://html.spec.whatwg.org/multipage/semantics.html#attr-meta-http-equiv-refresh) · [WAI-ARIA current state](https://www.w3.org/TR/wai-aria-1.2/#aria-current)
- The redirect regression and site anchor checks passed. Chrome at 1280 and 390 pixels covered all historical fragments, phase selection, invalid inputs and direct links to the shared tag key. It also checked the JavaScript-disabled fallback. No script exceptions or horizontal page overflow were observed.
