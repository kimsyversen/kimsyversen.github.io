# MCP Governance and Assessment Process decisions

Recorded 27 November 2026.

- **Keep the reader-facing process to five steps.** Keep detailed evidence collection and testing in the separate security assessment methodology and checklist so requesters can follow the process and assessors can use repeatable checks.
- **Use three capability-based risk levels and approval authorities as proposed defaults.** Adapt them to the organization's existing governance. Do not add numerical scores, complex RACI matrices or extra tiers initially.
- **Treat the mandatory controls as the minimum production checklist.** Add platform-specific controls where needed.
- **Treat the scanning applicability matrix as a proposed baseline.** Validate it against available tools and deployment environments. Scanner coverage for the listed checks has not been independently benchmarked.

Recorded 3 December 2026.

- **Keep the mandatory controls under "How to govern MCP servers".** They are one of the three control layers (guardrails, approval gates, evidence checks), not a step of assessment execution. The assessment sequence links to them.
- **Give each local HTTP rule one home.** Per-user isolation on shared hosts belongs to `Workstation HTTP listener`. `Network transport` covers encryption and applies to local HTTP only when policy requires it.
- **Superseded 6 December 2026: Keep the approval authority as it is.** Security defines the risk levels. The people who classify and assess are trusted to apply them, so the approval routing needs no extra separation of duties.
- **Split approval into server baseline (once) and use-case scope (per use) inside the existing five-step workflow.** Keep one workflow and the existing Low/Medium/High tiers instead of adding a second pipeline or traffic-light scale. Reuse server baseline evidence when a cataloged server version or endpoint is requested for a new use case. Allow low-risk self-service only when a managed gateway or host enforces read-only access, user-delegated auth and isolation from untrusted-content/write combinations; otherwise route low-risk reuse to the environment administrator.
- **Put the catalog-reuse split in the Assess card and the route matrix in the Step 3 detail.** A collapsed note above the map hid the information, and a full matrix above the map pushed the process down. The first Assess action now asks "New server or new use case?" with one line ("Approved servers need use-case checks only."), and links to the matrix of three routes (new server, approved server with a new use case, approved server behind a managed gateway) against the five steps. The matrix cells only restate the page: Assess and Approve cover the use case only on reuse, and self-service needs low risk and is pre-approved per the Low row of the approval table. The `map-reuse` id moved to the matrix heading so old links still land on it.

Recorded 6 December 2026.

- **Clarify Medium-risk approval independence.** Keep the security assessor as the proposed Medium-risk approver, while stating that an independent approver should be used when the organization's policy requires separation of duties. Reason: the assessor otherwise could approve their own assessment.

Recorded 7 December 2026.

- **Keep the Approve overview card focused on routing and outcomes.** Fold `Rejected` (`#map-rejected`) into the `Approve` card instead of showing a separate stop card below it, and leave worksheet status codes (`PASS`, `FAIL`, `UNKNOWN`, `N/A`) to the Step 4 detail and Section 4 evidence guidance.
- **Make client and target environments explicit in Step 1 and enforce reachability-based classification in Step 2.** Split the single `Systems and data accessed` field into three structured intake fields (`Client and runtime environment`, `Target environments and systems`, and `Data classification and untrusted content`, bringing intake to nine fields) so requesters specify where the MCP server runs, which environment tier and systems it accesses, and whether untrusted content is in scope. Add an explicit Step 2 rule to classify at the highest reachable environment when credentials or network access are not technically isolated to the requested environment, bind Step 3 reuse checks, Step 4 approvals and the Approved MCP Catalog to client and target environments, and add a `Scheduled review due` trigger in Step 5 so approvals with review dates are periodically recertified.
