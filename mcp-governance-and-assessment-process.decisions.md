# MCP Governance and Assessment Process decisions

Recorded 27 November 2026.

- **Keep the reader-facing process to five steps.** Keep detailed evidence collection and testing in the separate security assessment methodology and checklist so requesters can follow the process and assessors can use repeatable checks.
- **Use three capability-based risk levels and approval authorities as proposed defaults.** Adapt them to the organization's existing governance. Do not add numerical scores, complex RACI matrices or extra tiers initially.
- **Treat the mandatory controls as the minimum production checklist.** Add platform-specific controls where needed.
- **Treat the scanning applicability matrix as a proposed baseline.** Validate it against available tools and deployment environments. Scanner coverage for the listed checks has not been independently benchmarked.

Recorded 3 December 2026.

- **Keep the mandatory controls under "How to govern MCP servers".** They are one of the three control layers (guardrails, approval gates, evidence checks), not a step of assessment execution. The assessment sequence links to them.
- **Give each local HTTP rule one home.** Per-user isolation on shared hosts belongs to `Workstation HTTP listener`. `Network transport` covers encryption and applies to local HTTP only when policy requires it.
- **Keep the approval authority as it is.** Security defines the risk levels. The people who classify and assess are trusted to apply them, so the approval routing needs no extra separation of duties.
- **Split approval into server baseline (once) and use-case scope (per use) inside the existing five-step workflow.** Keep one workflow and the existing Low/Medium/High tiers instead of adding a second pipeline or traffic-light scale. Reuse server baseline evidence when a cataloged server version or endpoint is requested for a new use case. Allow low-risk self-service only when a managed gateway or host enforces read-only access, user-delegated auth and isolation from untrusted-content/write combinations; otherwise route low-risk reuse to the environment administrator.
