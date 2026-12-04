# Local VS Code vs. GitHub Codespaces — Core Security Risk Comparison

Comparison of the main differentiating security risks when running AI coding agents in **Local VS Code (default)**, **Local VS Code + Sandbox**, and **GitHub Codespaces**.

| Core risk | Local VS Code (default) | Local VS Code + Sandbox | GitHub Codespaces |
|---|---|---|---|
| **1. Endpoint compromise & lateral movement**<br>*Host filesystem and internal network reach* | **High**<br>Runs with full host user privileges and corporate network access | **Conditional**<br>Process-level isolation (not a VM); built-in edit tools use separate checks | **Low**<br>Dedicated VM and isolated VNet; inbound and lateral traffic blocked by default |
| **2. Credential & identity blast radius**<br>*Secrets and tokens reachable by the agent (OWASP ASI03)* | **High**<br>Exposes host `~/.ssh`, cloud CLIs, Git credentials, and local sessions | **Conditional**<br>Blocks sensitive host paths, but HTTPS Git and `gh` credentials stay enabled by default | **Scoped**<br>Host credentials isolated; limited to `GITHUB_TOKEN` and injected Codespaces secrets |
| **3. Data exfiltration (egress control)**<br>*Outbound transfer of code or session secrets (OWASP ASI02)* | **Controllable**<br>Governed by corporate proxy, firewall, and EDR | **Controllable (if configured)**<br>Outbound network is open by default in sandbox; requires explicit block/allowlist plus corporate proxy/EDR | **High (residual risk)**<br>Outbound internet egress is unrestricted by default and cannot be blocked natively |
| **4. Control assurance & misconfiguration**<br>*Risk that isolation fails, is unsupported, or is bypassed* | **High**<br>No host-level isolation boundary | **Medium–High**<br>Off by default; Windows is experimental; `Allow Outside Sandbox` removes limits if permitted | **Low**<br>VM and network isolation enforced by platform architecture |
| **5. Persistence & recovery**<br>*Blast-radius containment after compromise (OWASP ASI05)* | **High**<br>Host may retain persistence; requires endpoint remediation or re-imaging | **Medium**<br>Reduced host exposure, but runtime and workspace stay on the endpoint | **Low**<br>Ephemeral VM/container; delete and rebuild |

## Scope note (shared risks)

The following risks apply across **all three** models and are excluded from the table because they do not differentiate the architectures:

- **Prompt injection / goal hijack (OWASP ASI01)**
- **Access to active workspace code and session files**
- **Workspace / supply-chain poisoning** (e.g., malicious git hooks, tasks, or dependencies written inside the repository that execute later)

## Primary sources checked

- Microsoft VS Code documentation: [Agent sandboxing](https://code.visualstudio.com/docs/agents/run/agent-sandboxing), [Trust and safety](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety), and [Approvals](https://code.visualstudio.com/docs/agents/run/approvals) (also cross-checked against `vscode-guardrails.factcheck.md`)
- GitHub documentation: [Security in GitHub Codespaces](https://docs.github.com/en/codespaces/reference/security-in-github-codespaces)
- OWASP: Top 10 for Agentic Applications (`ASI01`, `ASI02`, `ASI03`, `ASI05`)
