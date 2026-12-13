# MCP Governance and Assessment Process

Reviewed 12 December 2026 · [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)

Apply this proposed process to Model Context Protocol (MCP) servers in development, testing, continuous integration (CI) and production. Until approved, limit use to [isolated, authorized assessment](#1-assessment-execution).

<a id="map-reuse"></a>
<a id="catalog-reuse-routes"></a>

## Check the Approved MCP Catalog

- **Active approval covers this exact use.** Reuse the approval, including for a named job or High-risk use. Enforce consent and [action approvals](mcp-governance-and-assessment-process.html#ctrl-human-approval-for-sensitive-actions).
- **Approved server, new scope.** [Request the new use](#step-1-request) and link the catalog entry. Reuse valid server evidence.
- **New or unapproved server.** [Request assessment](#step-1-request) of the server and its intended use together.

Match the [profile catalog](#profile-catalog) first. For new users, check [self-service eligibility](#self-service-catalog-profiles). If the match is uncertain, leave access off and submit a request.

### Profile catalog

Use one profile ID per approved configuration. Match the purpose, group or workload, client, runtime, tools, targets and data against the active decision. Check expiry and suspension before granting access. Never combine separate approvals to cover a new tool set.

[Download the profile catalog template (CSV)](mcp-profile-catalog.csv) · [Check a new combination](#cross-tool-decision-matrix)

**Examples only.** Each entry needs its own approval.

| Profile | Enabled combination | Enforced limits |
|---|---|---|
| DOCS · Low | Developers search and fetch reviewed public manuals. | Allow only the documentation endpoint and public queries. Exclude workspace context and credentials. |
| STAFF · Medium | Employees search the staff handbook and read published internal procedures. | Limit reads to non-sensitive editorial collections under the caller’s permissions. Exclude comments, external search and writes. |
| TEST · Medium | Testers read curated test cases and create issues in a sandbox. | Allow only reversible issue creation in one test project with synthetic data. Deny publishing and production access. Require restricted assignment. |
| CASE · High | Named analysts read confidential cases and search internal policy. | Enforce case assignments and approved recipients. Disable external tools and writes. Require individual authorization. |

Only DOCS and STAFF are candidates for [self-service](#self-service-catalog-profiles). Adding web search to CASE requires a new assessment even if web search has a separate approval.

<a id="self-service-catalog-profiles"></a>

### Self-service requirements and exclusions

Use normal access management for an active Low or Medium read-only profile. Match the approved group, client, runtime, server configuration, targets, permissions, data, sources and combined tools. Block writes and command execution through enforced permissions or policy.

- **Public documentation.** Use a verified HTTPS endpoint for curated public material. Send only public queries and no credentials, even when the endpoint offers several tools. The managed client may require sign-in.
- **Internal read-only.** Require individual sign-in and enforce each user’s downstream permissions. Limit access to approved, non-sensitive internal collections. Exclude content from untrusted contributors, including customer submissions copied into internal systems.

Automation requires its own approval for a named workload, owner, tools, targets and limits. Request assessment for any new use outside these profiles, including writes, execution, High-risk access or a change to the approved tools.

## Process overview

| Step | Activity | Responsible | Outcome |
|---|---|---|---|
| 1 | Request | Requester | Completed intake request |
| 2 | Classify | Environment administrator | Recorded deployment model and risk level |
| 3 | Assess | Security assessor | Completed security assessment |
| 4 | Approve | Designated approver | Documented approval decision |
| 5 | Enable and monitor | Environment administrator and monitoring owner | Approved access under monitoring |

<a id="step-1-request"></a>

## Step 1 - Request

Submit these five fields through your organization’s intake process. Use credential references only. Leave out secrets and customer data.

| Request field | What to include |
|---|---|
| Server and client | Server URL or package and version, client, runtime or CI job |
| Purpose | Task and business need, with a catalog reference for a new use |
| Users and owner | Team or workload identity, any delegated users and an accountable owner |
| Access | Target systems and environments, required permissions and other enabled tools |
| Data | Data classification, recipients and sources of untrusted content |

**Outcome:** A completed intake request.

<a id="step-2-classify"></a>

## Step 2 - Classify

### Deployment model

Record where the server runs, who operates it and how the client reaches it. Two servers on the same workstation can need different connection checks.

| Deployment | How the client connects |
|---|---|
| Local on a device or CI runner | **stdio (direct process input/output).** The client starts the server as a child process and exchanges messages over standard input and output. Record the launch command and the account the process runs under.<br>**Streamable HTTP.** The client connects to a local service through a URL on the loopback interface, which limits network access to the same host but does not by itself isolate users or processes on a shared host. Record the endpoint, how the local process starts and who can connect to it. |
| Internally hosted | The client connects over Streamable HTTP (or a recorded custom network transport) to a service operated internally on company infrastructure or in its cloud account. Record the endpoint, transport and the team responsible. |
| Externally hosted | The client connects over Streamable HTTP (or a recorded custom network transport) to a provider-operated endpoint. Record the endpoint, transport and provider so the assessor knows who must supply evidence for server-side controls. |

Apply the [mandatory controls](#mandatory-controls-for-production-approval) for the recorded deployment and transport: Local (stdio), Local (Streamable HTTP), Internally hosted or Externally hosted. For a local bridge or proxy, assess both the local executable and the hosted server. [Open the combined bridge checklist](mcp-governance-and-assessment-process.html#bridge-checklist).

<a id="risk-level"></a>

### Proposed risk levels

[Self-service catalog profiles](#self-service-catalog-profiles) · [Hosted evidence](#hosted-evidence)

Record deployment, operator, transports and protocol revisions. Assign the highest applicable risk across the running account, inherited credentials and combined tools. Use your organization’s data classification policy.

For each reachable environment, determine what the account can read or change, including through network trust alone. Verify denied operations with scoped credentials, target policy or network isolation. Classify production access by the data and operations available. Reject access that fails the [mandatory limits](mcp-governance-and-assessment-process.html#ctrl-access-limits) at any risk level.

| Risk | Criteria |
|---|---|
| Low | Read-only access to curated public data, or no data access. Require hosted HTTPS or isolated local execution. |
| Medium | Read-only access to non-sensitive internal data or open public content, or bounded, low-impact writes to named non-production targets. Require hosting or isolated local execution. |
| High | Sensitive data, privileged access, broad or production writes, external publishing, destructive actions or unrestricted execution. Include untrusted content that could trigger writes or send data across a trust boundary through any enabled tool. Treat remaining cases outside Low and Medium as High. |

Check who can influence the content, even inside the organization. A customer ticket that can steer an agent to share internal files through another tool is High risk. Treat sources as curated only when an accountable publisher reviews additions. If uncertain, use the highest plausible risk until verified.

**Outcome:** Deployment model, operator, transports, protocol revisions and risk level.

<a id="step-3-assess"></a>

## Step 3 - Assess

For a new server, assess both the server and its use. For a new use, [confirm the server baseline](#assess-new-use) and test what changes.

1. [Prepare an isolated assessment](#1-assessment-execution) and obtain permission before testing.
2. Choose the [deployment checklist](mcp-governance-and-assessment-process.html#detailed-control-descriptions) and collect the [required evidence](#scanning-applicability-matrix).
3. Complete the [tool capability checklist](#tool-capability-checklist) and apply the [cross-tool decision matrix](#cross-tool-decision-matrix).
4. [Record results](#4-evaluate-and-record-evidence) and send the confirmed risk, tested configuration and any restrictions to the [approver](#approval-authority).

### Tool capability checklist

Record one row per enabled operation and permission set in the [capability checklist (CSV)](mcp-tool-capabilities.csv). Include native tools, browsers, shells, inherited credentials and shared context. Use the same profile ID for tools that can share information or trigger one another.

Mark each answer Yes, No or Unknown. Verify effective access with an allowed test and a denied test using synthetic data. Record the enforcement point and evidence for each limit. Treat a tool description or model instruction alone as Unknown.

| Capability | Question | Record |
|---|---|---|
| U · Untrusted input | Can an outside or unreviewed contributor influence the agent? | Who controls descriptions, prompts, files and results, including copied customer text |
| D · Sensitive data | Can the agent read sensitive information? | Highest data class, collections and accessible conversation or workspace data |
| E · External transfer | Can any argument or result reach an external recipient or service? | Recipients and destinations, including query text, URLs and tool arguments |
| W · Write | Can the operation change state or trigger another process? | Targets, side effects, downstream jobs and recovery options |
| P · Privileged action | Can it execute commands, change access or perform high-impact operations? | Execution identity, isolation, production reach and destructive permissions |

### Cross-tool decision matrix

Combine the [capability answers](#tool-capability-checklist) across the profile. Count a Yes anywhere as present. Keep every Unknown open. Trace which inputs can reach each action or destination, including through shared files and later jobs. Accept separation only after testing it.

Apply the first matching row. Record the route separately from the [risk level](#risk-level). Only [Step 4](#step-4-approve) can grant a new approval.

| Route | First matching condition | Next action |
|---|---|---|
| Block | A capability is unknown, a mandatory limit fails, data can reach an unauthorized destination, or untrusted input can direct unrestricted execution or privileged changes. | Keep access off. Remove the path or resolve the evidence gap, then retest. Suspend existing access if its controls no longer hold. |
| Reuse | An active [catalog profile](#profile-catalog) covers this exact use and its restrictions still hold. | Follow its assignment rules. Check self-service eligibility separately. |
| High-risk review | Sensitive data, privileged access, external publishing, untrusted input that can trigger writes (U to W) or send data across a trust boundary, or any other High risk. | Have security and the relevant owner review the reachable paths and tested limits. |
| Restricted review | Remaining Low or Medium uses outside self-service, including bounded test writes, open public content and named automation. | Specify permitted identities, targets and actions. Test that attempts outside those limits fail. |
| Standard review | A new configuration qualifies under the [self-service requirements](#self-service-catalog-profiles). | Obtain approval for the profile before opening routine membership requests. |

**Example.** A confidential case reader (D) and public search (E) both read data. If case text can enter a public query, block the combination. Disable public search and verify the denial. The remaining case access still needs High-risk review unless an active profile covers it.

<a id="assess-new-use"></a>

### Who assesses what and when to reuse evidence

- **Platform team.** Assess a managed client, identity configuration and enforcement policy once per approved version and configuration.
- **Security assessor.** Link the server build or provider review to the platform evidence. Verify the actual deployment, including local overrides and network restrictions.
- **Accountable owner and assessor.** Test the permissions, targets, data flows and combined tools for the intended users or workload. Repeat only the checks affected by a change.
- **Access administrator.** Grant and remove memberships through the existing identity system. For example, 500 developers can share one public documentation assessment if each uses the same enforced profile.

Reuse only current, matching [evidence](#2-scanning-techniques-and-applicability) from an active approval. Record the source of each inherited result. Verify each team’s access to its targets separately.

Use the [verification methods](#3-security-signals-and-verification-methods) to answer one question for each domain. Automate checks where possible and review the evidence manually wherever an automated result is inconclusive.

| Assessment domain | Key question |
|---|---|
| **Identity and authentication** | How do we verify the server’s identity, and how does it authenticate callers? |
| **Permissions and tool surface** | Does each tool and permission serve the intended task, and can the server reach anything beyond it? |
| **Provenance and supply chain** | What evidence ties the running software or hosted service to its claimed source? |
| **Change control** | How will the team detect changes, reassess them and suspend access if needed? |

**Outcome:** A completed security assessment with findings and recommended safeguards.

<a id="step-4-approve"></a>

## Step 4 - Approve

Approve only when every applicable [mandatory control](#mandatory-controls-for-production-approval) passes and the [required evidence](#scanning-applicability-matrix) is complete. Test any restrictions before conditional approval. Keep access off while gathering evidence.

| Decision | Meaning |
|---|---|
| Approved | Approval requirements are met without additional restrictions. |
| Approved with restrictions | Approval requirements are met with tested, enforceable restrictions. |
| Rejected | At decision time, the approver rejects the request if the risk is unacceptable or an applicable mandatory control has failed or still lacks sufficient evidence. Record the reason, including any missing evidence. |

<a id="github-issue-creation-with-restricted-approval"></a>
<a id="playwright-mcp-restricted-approval"></a>

Prefer read-only access for interactive clients. Reject writes that cannot be confined to the approved targets and operations. For example, allow submissions to one test system and verify that publishing and production changes fail.

Record who can release a sensitive action and any limits on unattended runs. Apply the [action approval rules](mcp-governance-and-assessment-process.html#ctrl-human-approval-for-sensitive-actions) even when the integration already has approval.

Review the evidence behind each [control status](#4-evaluate-and-record-evidence) (PASS, FAIL, UNKNOWN or N/A). If a control is marked N/A, check the reason it does not apply.

<a id="approval-authority"></a>

### Proposed approval authority

| Risk level | Approver |
|---|---|
| Low | Environment administrator |
| Medium | Security assessor. Use an independent approver where policy requires separation of duties. |
| High | Security assessor and relevant system or data owner (plus executive escalation if required by policy) |

Record the decision, date, approvers and reasons. Add approved combinations to the [profile catalog](#profile-catalog) with the matrix route and assignment rules. Bind every approval, including a self-service profile, to its owner, tested configuration, users or workloads, targets, data class, combined tools, permissions and restrictions. Link the evidence and set a review deadline based on risk. Approval expires at the review deadline or when any required evidence expires, whichever comes first.

**Outcome:** A documented approval decision with any conditions.

<a id="step-5-enable-and-monitor"></a>

## Step 5 - Enable and monitor

### Release checks

- Compare the deployed configuration and restrictions with the approval record. If approval is missing or a check fails, keep access disabled and send any deviation for reassessment and a new approval decision.
- Link the deployed configuration to its approval and shared assessments. Record the effective expiry, monitoring owner, alerts and escalation path. Confirm a test alert reaches the owner.
- Name the administrator who can suspend access. Record how to disable each affected deployment. Confirm the [revocation test](mcp-governance-and-assessment-process.html#ctrl-revocation) met the agreed time limit and covered all dependent uses.
- Once all checks pass, register or update the integration in the Approved MCP Catalog, enable access and mark it active.

### Monitoring and reassessment

The monitoring owner and environment administrator track [configuration drift](#mcp-client-configuration-scanning), approaching expiry and provider notices. Automate comparisons and alerts where possible. [Block new or changed capabilities](mcp-governance-and-assessment-process.html#ctrl-enforcement-of-restrictions) until approved. Reassess material changes to any of the following.

- The software version or artifact, server operator or hosting environment.
- Client configuration, authentication, accessible credentials, permissions or enforcement controls.
- The intended use, client or target environments, data access, content sources, server instructions, approved prompt wording, available tools, protocol revision, extensions or agent capabilities.
- Known security risks.

### When to reassess, suspend or disable access

| Trigger | Response |
|---|---|
| Planned material change | Revisit [classification](#step-2-classify) if deployment or risk has changed. Repeat the affected checks, obtain [a new approval decision](#step-4-approve) and complete the [release checks](#release-checks) before enabling the change. |
| Scheduled review due | The owner supplies current evidence for the server, users, client, targets and restrictions. Reassess changes. The designated approver renews with a new deadline or revokes approval. |
| Overdue review, expired evidence or unexpected change that puts approval in doubt | The administrator suspends every dependent use and marks affected entries inactive. Keep independently verified uses running. Refresh the evidence, reassess affected controls and obtain a new decision before repeating release checks. |
| Suspected compromise or credential exposure | The administrator immediately blocks affected access, stops pending work, updates the catalog and activates incident response. Credential owners revoke exposed or suspect credentials. Check for completed or ongoing effects. Restore only after containment, reassessment, a new decision and release checks. |
| Approval revoked | The designated approver records the decision and reason. The administrator disables the affected uses, removes access, checks outstanding work and updates the catalog. |

**Outcome:** Approved access, enabled and monitored for material changes.

---

<a id="enterprise-controls-that-put-the-principles-into-practice"></a>

## Governance principles and controls

| Layer | What it covers |
|---|---|
| **1. Platform guardrails** | [Recommended controls](#recommended-controls) that establish platform-wide guardrails and security hygiene across MCP servers. |
| **2. Approval gates** | [Mandatory controls](#mandatory-controls-for-production-approval) that each proposed deployment and use case must meet before routine use. |
| **3. Evidence checks** | [Signals and verification methods](#3-security-signals-and-verification-methods) that assessors use to prove the gates and spot wider risks. |

### Governing principles

| Principle | Requirement |
|---|---|
| Default deny | Keep access disabled unless an active approval covers the deployed configuration and the intended use. |
| **Automation first** | Automate repeatable checks and refer inconclusive results for manual review. |
| **Risk-based** | Match the depth of testing to the integration’s effective access and the impact of misuse. |
| **Least privilege** | Grant only the permissions and capabilities the approved task requires. |
| **Verifiable trust** | Tie each approval to the specific artifact or remote integration covered by the evidence. |
| **Continuous assurance** | Reassess material changes and retain the ability to revoke access. |

### Recommended controls

Manage deployed MCP server packages through your normal dependency management (approved registries, version pinning, scanning) and runtime security controls (isolation, network egress, least-privileged identity).

| Control | Recommendation |
|---|---|
| Package governance | Use approved packages from approved publishers. Before reusing review evidence, verify that the client launches the reviewed executable with its reviewed dependencies. Launch the installed binary directly because `npx` can install a missing package in its cache. |
| Software distribution | Configure deployments to install approved MCP server packages and dependencies only from a controlled internal registry. |
| Version pinning and dependency locking | Pin each server package to its approved version and install dependencies from a reviewed lockfile. Lock direct and transitive versions to reduce the risk of automatically installing a compromised release through a version range. |
| Supply chain security | Automate provenance checks (mandatory gates: [Publisher or operator identity and Artifact integrity](#mandatory-controls-for-production-approval)) and scan the server and its direct and transitive dependencies for known vulnerabilities and malware. Route scanner findings for investigation before approval. |
| Execution isolation | Choose a restricted account, isolated runner, sandbox, container or VM that enforces the [access limits](mcp-governance-and-assessment-process.html#ctrl-access-limits). Verify the effective policy for the process and its children. [Local server guidance](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices#local-mcp-server-compromise) |
| Network security | Deny outbound connections by default and allow only the destinations and ports the MCP server needs for its approved use. |
| Identity | Give each server a dedicated, least-privileged workload identity and prevent it from inheriting unrelated credentials. Where a server acts on behalf of a user, configure user-scoped delegation rather than a shared service identity (mandatory gate: [Downstream user access](#mandatory-controls-for-production-approval)). |
| Tool approval and permissions | Scan server instructions, tool descriptions and prompts for signs of prompt injection, then review them manually. Check that sensitive tools behave as described. When approving servers and tools, [review their combined permissions](#permissions-and-tool-surface) because a malicious description can steer the model into misusing another server’s tool. |
| Change management | Automate baseline comparisons of deployed versions, configuration, server instructions and tool definitions against the approved baseline, and route material changes through [Step 5 reassessment and approval](#step-5-enable-and-monitor). |

<a id="mandatory-controls-for-production-approval"></a>

### Mandatory controls for routine use

Apply these organizational requirements to every target environment. Some exceed the protocol. For instance, require authenticated callers on local HTTP even though the [MCP transport guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-&-endpoint) recommends authentication.

[Download the worksheet from the deployment checklist](mcp-governance-and-assessment-process.html#detailed-control-descriptions). Collect the [required evidence](#scanning-applicability-matrix) for each component. Hosted columns assume Streamable HTTP. For other transports, document which HTTP checks do not apply. For a local bridge, apply both local and hosted controls.

| Control or group | Local (stdio) | Local (Streamable HTTP) | Internally hosted | Externally hosted |
|---|---|---|---|---|
| **Required by deployment** | | | | |
| **Core controls (7)** *(Caller access, Access limits, Resource limits and secure failure, Publisher or operator identity, Enforcement of restrictions, Action traceability, Revocation)* | Required | Required | Required | Required *(See each control for when operator evidence is required)* |
| **Local process launch** | Required | Required | N/A | N/A |
| **Workstation HTTP listener** | N/A | Required | N/A | N/A |
| **Artifact integrity** | Required | Required | Required | N/A |
| **Production administration** | N/A | N/A | Required | Required if *(non-public data, credentials or writes; operator evidence)* |
| **HTTP origin validation** | N/A | Required | Required | Required |
| **Network transport** | N/A | Required if *(policy requires encryption)* | Required | Required |
| **Permitted data use** | Required if *(accessing or sending data)* | Required if *(accessing or sending data)* | Required if *(accessing or sending data)* | Required *(Operator evidence when sending non-public data)* |
| **Required only when a feature or setup applies** | | | | |
| **HTTP header consistency** | N/A | Required if *(MCP 2026-07-28)* | Required if *(MCP 2026-07-28)* | Required if *(MCP 2026-07-28)* |
| **OAuth client and proxy controls (3)** *(Discovery destinations, code and redirect protection, proxy consent)* | N/A | Required if *(using MCP OAuth or proxy)* | Required if *(using MCP OAuth or proxy)* | Required if *(using MCP OAuth or proxy)* |
| **Token handling** | Required if *(using downstream credentials)* | Required if *(using OAuth, API keys or other credentials)* | Required if *(using OAuth, API keys or other credentials)* | Required if *(using OAuth, API keys or other credentials; operator evidence for downstream calls)* |
| **Provider custody of credentials** | N/A | N/A | N/A | Required if *(provider holds downstream credentials; operator evidence)* |
| **Tenant isolation** | N/A | N/A | Required if *(multi-tenant)* | Required if *(multi-tenant; operator evidence)* |
| **User and resource authorization (2)** *(Downstream user access, Resource read authorization)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* |
| **Host consent and human approval (4)** *(User consent and workload authorization, Elicitation, URL elicitation, Human approval)* | Required if *(tool use, user data, elicitation, writes or sensitive actions)* | Required if *(tool use, user data, elicitation, writes or sensitive actions)* | Required if *(tool use, user data, elicitation, writes or sensitive actions)* | Required if *(tool use, user data, elicitation, writes or sensitive actions)* |
| **Schema validation and tool input and output checks** | Required if *(schemas or tools)* | Required if *(schemas or tools)* | Required if *(schemas or tools)* | Required if *(schemas or tools)* |
| **Total applicable (of 28)** | **9 always required** (9 required if applicable · 10 N/A) | **11 always required** (14 required if applicable · 3 N/A) | **11 always required** (14 required if applicable · 3 N/A) | **10 always required** (15 required if applicable · 3 N/A) |

**Detailed control descriptions.**

| Mandatory control | Applies to | How to verify and what to keep |
|---|---|---|
| Publisher or operator identity | All integrations | Verify who published the artifact or operates the service and record the reviewed artifact or endpoint in the proposed baseline.<br>**Keep** the authoritative publisher or operator reference and verified target. |
| Caller access | All integrations | Verify who can discover capabilities and invoke operations, including any approved anonymous access. For unattended jobs, check the workload identity, owner and authorized scope.<br>**Local stdio.** Check which workspaces and agents can invoke the process. Confirm it opens no network listener.<br>**Local HTTP.** Require authentication even on loopback.<br>**Private caches.** If discovery or list results are private, repeat the request with another token or identity and verify cached results cannot cross authorization contexts. [MCP caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching#cache-scope-field)<br>**Keep** the caller policy and allowed and denied test results. |
| Artifact integrity | Local (stdio), local (Streamable HTTP) and internally hosted (executable artifacts under organizational control) | Compare the artifact and every resolved executable dependency with independently approved digests or equivalent integrity evidence. Include anything installed or loaded at launch.<br>Account for the [required scans](#scanning-applicability-matrix). Investigate findings and resolve any that breach the organization’s release policy before approval.<br>**Keep** the approved manifest, comparison report, scans and finding dispositions. |
| Network transport | Internally hosted and externally hosted integrations, and local (Streamable HTTP) services where policy requires transport encryption | Verify the endpoint’s identity and require encrypted connections (HTTPS for HTTP). Check that the client validates the server certificate.<br>**Keep** endpoint and certificate validation results. |
| Local process launch | Local processes on workstations and CI runners | Verify who controls startup, which account runs the server and what credentials and environment variables it inherits. [Local hardening guide](https://nhimg.org/local-mcp-server-security-guide)<br>**Keep** the launch configuration and a redacted inventory of inherited access. |
| Workstation HTTP listener | Local (Streamable HTTP) services intended only for use on the same device | Verify the local service binds only to loopback (`127.0.0.1` or `::1`, the IPv6 loopback address defined by [RFC 4291 §2.5.3](https://www.rfc-editor.org/rfc/rfc4291.html#section-2.5.3)) so other network hosts cannot reach it ([MCP transport guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-&-endpoint)).<br>**Shared multi-user hosts:** isolate the listener by user (OS-ACL IPC, a separate network namespace or mutual TLS (mTLS) with a user-private client key).<br>**Keep** the listener address and a per-user isolation test on shared devices. |
| HTTP origin validation | Local (Streamable HTTP), internally hosted and externally hosted HTTP servers (Streamable HTTP and legacy HTTP+SSE) | Verify that the server validates the `Origin` header on incoming connections and rejects a present, invalid `Origin` header (with HTTP 403 for Streamable HTTP).<br>**Keep** the origin policy and responses for valid and invalid origins. |
| HTTP header consistency | Streamable HTTP clients and servers using MCP 2026-07-28 | Check that clients exclude tools with invalid `x-mcp-header` annotations. Trace mirrored arguments through gateways and logs. Exclude secrets and restrict exposure to approved recipients. [Header rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#schema-extension)<br>For servers processing the body, verify missing or malformed required headers and mismatched values return HTTP 400 with JSON-RPC `-32020` (`HeaderMismatch`). Use requests for this revision and account for [legacy fallback](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#protocol-version-header). [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation)<br>**Keep** a redacted header comparison, rejection results and log sample. |
| OAuth discovery destinations | Clients that fetch OAuth discovery metadata (HTTP transports) | Verify the client restricts metadata and endpoint requests to approved destinations.<br>Verify resolved addresses and each redirect against the same network policy.<br>**Keep** the destination policy and redacted discovery trace. |
| OAuth authorization code protection | Clients using the OAuth authorization code flow (HTTP transports) | Verify that the authorization server accepts only exact registered redirect URIs. Require HTTPS except for localhost redirects. [Redirect protection](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations#open-redirection)<br>Verify Proof Key for Code Exchange (PKCE) with `S256` when technically capable. Stop before authorization if metadata omits usable challenge methods. [PKCE requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations#authorization-code-protection)<br>Bind the validated issuer to the request. Before exchanging a code, reject a mismatched `iss` or a missing `iss` when the issuer advertised support. Verify exact matching, including on error responses. [Response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)<br>**Keep** registration settings, metadata and redacted redirect and response tests. |
| OAuth proxy consent | MCP proxies using a static upstream client ID for multiple or dynamically registered MCP clients (HTTP transports) | Approve one client for a test user, then verify the proxy requires that user’s separate consent for a second client before redirecting to the upstream authorization server.<br>**Keep** the consent records for both clients. |
| Access limits | All integrations | In isolation, test system, file and network limits on the client and components you operate under deployment-equivalent policy. Verify the approved task succeeds. Match deployed settings to tested policy at release.<br>**Local processes.** Confine the server and its children to approved privileges, filesystem paths and network destinations, including necessary runtime dependencies. Use synthetic credentials and test files to verify unrelated secrets, paths, destinations and privileged operations are inaccessible. Any successful out-of-scope access fails this control.<br>**Externally hosted.** Obtain operator evidence when approval depends on server-side access limits.<br>**Keep** the enforced boundaries and traces of allowed and denied access. |
| Production administration | Internally hosted services, and externally hosted services handling non-public data, credentials or state-changing operations | Identify who can deploy or administer the service and verify production privileges are restricted and logged per actor.<br>Review internal access records for an internally hosted service, or obtain operator evidence for an in-scope externally hosted service. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide)<br>**Keep** the administrator access review and a sample audit record. |
| Provider custody of credentials | Externally hosted services that hold downstream credentials | Obtain evidence of how the provider protects and revokes the credentials it holds. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide)<br>**Keep** the operator’s credential protection and revocation records. |
| Downstream user access | Integrations acting on behalf of users | Use two accounts with different permissions. Verify each can act on allowed objects and cannot act on restricted objects. For shared read-only collections, verify the permitted collection boundary and deny an out-of-scope operation.<br>For local deployments, use separate accounts with the planned credential setup. Rule out a shared overprivileged credential.<br>**Keep** the access matrix and both users’ test outcomes. |
| Tenant isolation | Internally or externally hosted integrations shared by multiple tenants | **Internally hosted:** test identities from two tenants (or workload identities for unattended integrations) to confirm own-tenant access succeeds and cross-tenant reads and writes are denied.<br>**Externally hosted:** obtain operator evidence separating tenant data and state, and run the two-tenant test when two authorized test tenants or workspaces are available. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide)<br>**Keep** the tenant boundary test or scoped operator evidence and any test limitations. |
| Resource read authorization | Servers exposing protected MCP resources | Request a protected resource with and without permission. Verify only the authorized read succeeds. Include templates and links returned by tools.<br>Where reads are cached, verify protected results are private and repeat the unauthorized read after the authorized one. Confirm no private data is returned.<br>**Keep** resource identifiers, identity scopes and redacted read results. |
| Permitted data use | All external services and any client, model or server that accesses or transmits data | Document permitted data, recipients and the governing policy. Resolve uncertain cases with the data owner before approval.<br>**Public documentation.** Limit the client to public context or enforce outbound filtering. Use a synthetic private marker in a test workspace. Verify it cannot enter the outbound query and no credential reaches the public endpoint.<br>**Externally hosted.** When non-public data may be sent, obtain operator or contractual evidence covering data retention, secondary use and sub-processors.<br>**Keep** the data flow, policy reference, relevant denial tests and provider terms. |
| Token handling | Integrations using tokens, API keys or other credentials, including downstream access | **All credentials.** Verify protected storage on clients and servers, including downstream credentials. Check access to the secret store and exclude secrets from logs. Test denial of invalid or expired credentials and out-of-scope actions.<br>**Local stdio.** Check the process’s downstream credentials. Apply MCP HTTP authorization tests only to HTTP connections.<br>**MCP OAuth.** Require HTTPS for all authorization server endpoints. Verify the canonical server URI as `resource` in every authorization and token request the flow makes. Send access tokens only in the Authorization header. Reject tokens for another audience or from an untrusted issuer. [Resource indicators](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#resource-parameter-implementation)<br>**OAuth credentials.** Key pre-registered or dynamically issued client credentials by issuer. If the issuer changes, require a matching registration and prevent reuse across issuers. For public clients issued refresh tokens, verify rotation on use. [Issuer binding](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration#authorization-server-binding) · [Storage and rotation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations#token-theft) · [HTTPS](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations#communication-security)<br>**API keys.** Use key restrictions and denial tests to verify the permitted service, account and operations. Apply issuer and audience tests only to OAuth tokens.<br>**Downstream calls.** Never forward an inbound MCP credential. Use a separate, scoped credential for authenticated calls.<br>**Externally hosted.** Obtain operator evidence for downstream credential use that you cannot observe.<br>**Keep** redacted storage and scope checks, applicable OAuth traces and operator evidence. |
| Enforcement of restrictions | All integrations | Allow only approved servers and configurations. Test that workspace settings and user overrides cannot start unapproved processes or connections.<br>**Protocol.** For each component, check representative requests against approved transports, revisions and extensions. Test permitted compatibility paths and block unapproved fallback. [MCP versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)<br>**Discovery and refresh.** Compare capabilities and instructions with the approved baseline for each identity and scope before exposing them to the agent. Withhold new tools, changed descriptions, schemas or instructions until approved. Where live filtering is unavailable, pin reviewed definitions and restrict calls to approved operations. Exempt only predefined cosmetic changes outside model input and permissions. Suspend access if the boundary cannot be enforced. [Tool discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#capabilities)<br>**Combined tools.** Test each restriction under deployment-equivalent policy. Use synthetic untrusted input from internal and external sources to verify that unauthorized writes and disclosures stay blocked and required approvals still trigger. For read-only access, prove writes are unavailable or denied with an authorized test or equivalent evidence.<br>**Multi-round requests.** When `requestState` affects authorization, resource access or business logic, verify integrity checks reject altered state. Check binding to the user and request, expiry and server-side enforcement of any single-use limit. [Request state security](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr#security-considerations)<br>**Keep** the enforced policy, approved baseline and test outcomes for each restriction. |
| User consent and workload authorization | Hosts invoking tools or sharing user data, including unattended jobs | **Interactive use.** Verify explicit user consent covers the tools, operations and data shared. Block calls and disclosures outside that consent.<br>**Delegated automation.** Verify prior explicit consent from the user covers the job and is still valid. Stop when consent is withdrawn or the scope changes.<br>**Workload acting on its own behalf.** Bind the accountable owner’s authorization to the workload, purpose, tools, targets and data. Enforce those limits. For user data, verify permission for that processing and obtain required user consent separately. Block the job if either is missing.<br>**Keep** the consent or workload authorization record and a denied operation. |
| Requests for user input (elicitation) | Integrations with elicitation enabled | Verify the host identifies the requesting server and lets the user decline or cancel.<br>**Forms:** verify users can review and edit replies and the server never requests secrets such as passwords or API keys.<br>**Keep** a redacted request, cancellation and form review result. |
| URL elicitation | Integrations with URL mode enabled | Reject URLs containing sensitive user information or pre-authorized access to a protected resource. Display the full URL without prefetching it or its metadata. Open it only with explicit consent and prevent the client and model from inspecting the page or user input.<br>Verify the server checks the user’s identity before accepting input. For external authorization, require the initiating user to complete it. Never use this flow to authorize access to the MCP server itself. [URL security](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#security-considerations)<br>**Keep** the consent flow and identity check with sensitive values removed. |
| Human approval for sensitive actions | All writes, privilege changes and other actions requiring human confirmation | **Always require individual approval** for destructive or irreversible actions, privilege elevation and external publication, including unattended runs. Apply stricter policy where required.<br>**Other writes.** For production, require a matching change approval or a pre-authorized standard job. For non-production, allow pre-authorization only for bounded, reversible, low-impact writes. Otherwise require individual approval. Enforce the approved identity, operations, targets, parameter bounds, run limits and expiry for every pre-authorized job.<br>**Reads.** Enforce permissions and consent. Require extra confirmation when policy calls for it. [MCP tool guidance](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#security-considerations)<br>**Test the decision.** Bind individual approval to the actor, action, target, parameters and expiry. Test that only an authorized person can release it. Verify no effect while pending, after denial, after expiry or without an approver. Reject altered requests and replayed approvals. Test an out-of-bounds run for any pre-authorized job.<br>**Keep** the approval rule, authorized approver or job limits, and redacted allowed and blocked outcomes. |
| Action traceability | All integrations | Trace a synthetic action from the user or workload identity and its owner to the operation, authorization decision and outcome. Match deployed logging to the tested fields. Exclude secrets and unnecessary sensitive payloads.<br>**Local stdio.** Trace the host or client policy decision and any downstream action. For local-only tools, retain the local outcome.<br>**Externally hosted.** Trace all calls in client or gateway logs. Obtain operator evidence or customer-accessible audit logs for server authorization decisions or writes.<br>**Keep** a redacted correlation trace and the deployed logging configuration. |
| Schema validation and tool input and output checks | Integrations processing schemas or exposing tools | Verify schema validation never fetches network `$ref` targets by default. Reject unresolved schemas. If external resolution is explicitly approved, restrict destinations, time and size. [Schema resolution](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#$ref-resolution)<br>For each enabled tool, record a valid request and an invalid one rejected before any action. Check the schema and allowed values. Verify excluded tools cannot be called.<br>Verify output sanitization for the intended format with a harmless marker in success and error responses. Check client validation before results reach the model. [Tool security](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#security-considerations)<br>**Keep** schema validation results and redacted input, output and error samples. |
| Resource limits and secure failure | All integrations | **Tool calls:** verify server-side rate limiting for every server that exposes tools. For an externally hosted server, use authorized observations or operator evidence. [MCP tool security requirements](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#security-considerations)<br>**Resource limits:** verify that CPU, memory or other configured limits stop excess work on components you control. For a server without tools, verify at least one such limit on the components you control.<br>**Fail closed:** verify operations under your control have no effect when authorization is denied or cannot complete. For writes, simulate a timeout after success. Verify a retry cannot duplicate the effect, or require reconciliation before retrying.<br>**Externally hosted:** test observable denials and client- or gateway-enforced timeouts or throttling directly. When non-public data, credentials or state-changing operations are in scope, obtain operator evidence for server-side resource limits and authorization failure handling where applicable.<br>**Keep** the configured limits, denial and timeout results, plus any provider reports. |
| Revocation | All integrations | Agree a maximum time to block access with the owner under the incident policy before testing. Disable the test integration and measure the delay. Test new calls, active sessions and cached access. Revoke test credentials and verify denial. If issued tokens remain valid, block their use at an enforcement point until expiry.<br>Where applicable, cancel queued jobs, prevent retries and stop or contain running work. Check the target for effects already committed. Fail if access or further effects remain possible beyond the approved response time.<br>**Keep** the disablement record, elapsed time, denied attempts and outstanding job outcomes. |

<a id="assessor-reference-security-assessment-approach"></a>

## Security assessment methods

Agree on [risk levels](#risk-level), [approval authority](#approval-authority) and acceptable evidence before assessment. Adapt the tools and test depth to the risk. The four domains follow the [NHI MCP Server Trust Assessment Guide](https://nhimg.org/mcp-server-trust-assessment-guide), with guidance on endpoints and agent context from [Backslash Security](https://www.backslash.security/learning/how-to-evaluate-an-mcp-server-s-risk-before-employees-install-it).

<a id="3-assessment-execution"></a>

### 1. Assessment execution

Run active tests in an isolated environment with restricted network access, synthetic data, dedicated least-privileged test credentials and mock secrets. Keep unapproved servers off employee workstations and obtain authorization before active testing (including third-party services).

1. **Set the assessment scope.**
   - **Confirm the target.** Identify the publisher or operator, and check effective central, user and workspace settings to confirm which executable and package version or endpoint the client uses.
   - **Select the checks.** Record the applicable [mandatory controls](#mandatory-controls-for-production-approval) and [evidence to collect](#scanning-applicability-matrix). For a server version or endpoint already approved in the catalog, reuse valid server checks and check only what changes for the new use case.
   - **Record the client’s access.** Identify the client, its running account, target environments, available credentials and tools, untrusted content sources and runtime enforcement boundaries.

2. **Inspect artifacts before running code.**
   - Obtain available artifacts without executing them and use the [domain verification methods](#3-security-signals-and-verification-methods) to check provenance, code, dependencies, malware indicators and embedded secrets.
   - Reuse enterprise tools where available, record tool versions and settings, and check data handling before sending code or metadata to an external scanner.

3. **Record what the server exposes.**
   - Connect from the isolated test environment after static checks complete.
   - For each hop, record the permitted revisions, transports, extensions and fallback paths. With MCP 2026-07-28, check the revision in each sampled request’s `_meta` and, for HTTP, the `MCP-Protocol-Version` header. For approved legacy sessions, check the `initialize` handshake. [Version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)
   - Inventory tools, resources, templates, prompts, instructions and authentication for each relevant identity and scope. Distinguish advertised capabilities from those actually available to the agent.

4. **Review combined tool access and untrusted content.**
   - Review the combined access the agent gains when this server’s tools can be used alongside other enabled tools.
   - Inspect tool definitions, resources, prompts and sample responses as untrusted input (even when assisted by an AI tool).
   - Record who controls that content and what actions it could trigger through the agent’s other tools.

5. **Test the applicable controls.**
   - Use the [mandatory pass conditions](#mandatory-controls-for-production-approval) to test authentication, permissions, credential isolation, runtime behavior and proposed restrictions within authorized scope.
   - Keep destructive tests off production systems, and scale indirect prompt injection tests to the assessed risk level whenever the agent reads untrusted input.

6. **Document the proposed approval baseline.**
   - Assign the baseline an ID. Record the tested client, transport and version policy, extensions, target environments, permissions, server instructions, capability fingerprints by scope, runtime restrictions, endpoint and authentication settings. Use credential references only.
   - **Software you deploy:** record the server artifact, resolved dependencies and verified digests or integrity evidence.
   - **Externally hosted service:** identify the endpoint operator and link any required operator evidence for server-side controls.
   - If approved, the environment administrator checks the live deployment against this baseline [before enabling access](#step-5-enable-and-monitor).

7. **Send the assessment to the approver.**
   - Confirm the risk level and [record the result and supporting evidence](#4-evaluate-and-record-evidence) for each selected control.
   - Send the confirmed risk level, proposed baseline and recommendation to the designated approver for that level, highlighting any unresolved controls and required safeguards.

### 2. Scanning techniques and applicability

Collect every item marked Required for the deployment and applicable features. For a bridge, cover both components. Accept a shared test or provider report only for the same control, version or service, configuration and review period. Record its scope and source assessment. Keep deployment and use-specific tests for anything it does not cover.

Attach each required item to its control. Missing evidence makes that control **UNKNOWN** and blocks approval. For example, a matching digest cannot compensate for a missing required vulnerability scan. For items marked “If available”, record any gap and still prove the applicable [pass conditions](#mandatory-controls-for-production-approval).

<a id="hosted-evidence"></a>

#### Hosted evidence

For an externally hosted server, test observable behavior within authorized limits. Attach any available provider scans to [Publisher or operator identity](mcp-governance-and-assessment-process.html#ctrl-publisher-or-operator-identity). When a control calls for operator evidence, verify that the reports, test summaries or documentation cover the service, time period and control under review. See [access limits](mcp-governance-and-assessment-process.html#ctrl-access-limits) and [resource limits and secure failure](mcp-governance-and-assessment-process.html#ctrl-resource-limits-and-secure-failure) for the pass conditions.

<a id="scanning-applicability-matrix"></a>

#### Evidence to collect by deployment model

| Technique | Local (stdio or Streamable HTTP) | Internally hosted (remote) | Externally hosted (remote) |
|---|---|---|---|
| Provenance and identity verification<br>[Publisher or operator identity](mcp-governance-and-assessment-process.html#ctrl-publisher-or-operator-identity) | Required | Required | Required |
| Dependency inventory and vulnerability scanning<br>[Artifact integrity](mcp-governance-and-assessment-process.html#ctrl-artifact-integrity) | Required | Required | If available |
| Static code analysis (SAST)<br>[Artifact integrity](mcp-governance-and-assessment-process.html#ctrl-artifact-integrity) | Required | Required | If available |
| Static malware indicator scanning<br>[Artifact integrity](mcp-governance-and-assessment-process.html#ctrl-artifact-integrity) | Required | Required | If available |
| Secret scanning<br>[Artifact integrity](mcp-governance-and-assessment-process.html#ctrl-artifact-integrity) | Required | Required | If available |
| MCP-specific scanning and capability discovery<br>[Caller access](mcp-governance-and-assessment-process.html#ctrl-caller-access) | Required | Required | Required |
| Client configuration, connection security and caller access<br>[Caller access](mcp-governance-and-assessment-process.html#ctrl-caller-access) | Required for the configured transport | Required for the configured transport | Required for the configured transport |
| Running account and inherited credentials<br>[Access limits](mcp-governance-and-assessment-process.html#ctrl-access-limits) | Required (workstation or runner account) | Required (workload identity and service credentials) | Required for the client or agent. Obtain operator evidence when the server holds credentials or accesses non-public data |
| Untrusted content and cross-tool exposure analysis<br>[Enforcement of restrictions](mcp-governance-and-assessment-process.html#ctrl-enforcement-of-restrictions) | Required | Required | Required |
| Indirect prompt injection testing<br>[Enforcement of restrictions](mcp-governance-and-assessment-process.html#ctrl-enforcement-of-restrictions) | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth |
| Runtime behavioral analysis<br>[Access limits](mcp-governance-and-assessment-process.html#ctrl-access-limits) | Required | Required | Required for observable behavior |
| Third-party operator security assessment<br>[Publisher or operator identity](mcp-governance-and-assessment-process.html#ctrl-publisher-or-operator-identity) | N/A | As applicable (if run on a managed third-party platform) | Required when non-public data, credentials or writes are in scope |
| Update mechanism analysis<br>[Enforcement of restrictions](mcp-governance-and-assessment-process.html#ctrl-enforcement-of-restrictions) | Required (launch command, package manager and auto-updates) | Required (deployment pipeline, image tags and dependencies) | Inspect observable capability changes. Obtain operator evidence when non-public data, credentials or writes are in scope |
| Change baseline and runtime enforcement verification<br>[Enforcement of restrictions](mcp-governance-and-assessment-process.html#ctrl-enforcement-of-restrictions) | Required | Required | Required |
| Action traceability<br>[Action traceability](mcp-governance-and-assessment-process.html#ctrl-action-traceability) | Required (for stdio: host or client decision, local outcome and any downstream logs) | Required | Required (client or gateway logs, plus operator evidence or customer-accessible audit logs for server-side authorization or writes) |

<a id="1-security-signals-and-verification-methods"></a>

### 3. Security signals and verification methods

These tables list the concrete signals to collect and how to verify them when running the [scanning techniques in section 2](#2-scanning-techniques-and-applicability).

#### Identity and authentication

| Signal to collect | Verification method | Automation |
|---|---|---|
| Server identity, URL, domain and operator | Verify publisher affiliation, endpoint identity and encryption where required by the transport control. | Partial |
| Authentication mechanism and OAuth metadata | Identify the authentication method. For OAuth, compare endpoint URLs and registered redirects with the client configuration. Check rejected redirects and applicable refresh token rotation using redacted evidence. | Partial |
| Token audience, issuer and expiration | For OAuth, compare a valid token outcome with denials for a wrong audience, an untrusted issuer and expiry. Check API keys against their configured service and permissions. | Partial |
| Requested and granted scopes | Compare the scopes requested and granted during authorization with the permissions the use case requires. | Partial |
| Credential handling and inherited environment variables | Review secret storage and its access policy. Check the process environment, logs and caches for unintended exposure using synthetic values. | Partial |
| Running account and inherited credentials (SSH keys, Git, cloud and package registry credentials) | Identify the running account, its inherited privileges and the credential stores it can reach. Use synthetic credentials to check isolation. | Partial |
| Token passthrough and downstream credentials | Trace outbound credential use on authenticated and anonymous downstream API calls. | Partial |
| Shared or long-lived credentials | Review configuration and documentation to identify credentials used by multiple workloads or retained for long periods. | Partial |

Fail the affected control if the integration accepts invalid credentials, mishandles secrets, forwards an inbound credential or can use unrelated privileges.

#### Permissions and tool surface

| Signal to collect | Verification method | Automation |
|---|---|---|
| Advertised tools, resources, resource templates and prompts | For each relevant identity and scope set, collect every page of each supported list, including `resources/templates/list`. Record the lists, identities and scopes covered. Tools can return resource links absent from `resources/list`. | Automatable |
| Tool names, descriptions, schemas and annotations | Scan the tool definitions and compare them with the baseline. | Automatable |
| Read, write, delete and administrative capabilities | Classify each operation by its effect, then check the classification against the source and behavior in controlled tests. | Partial |
| Prompt injection and tool poisoning indicators | Use signature checks and AI-assisted analysis to flag suspicious metadata or representative responses for review. | Partial |
| Exposure to untrusted content and indirect prompt injection | Identify who can control retrieved content. Use synthetic content in the intended client or agent to test exposure at the assessed risk level. | Partial |
| Cross-tool attack potential | Review the combined permissions of available tools. Check with representative synthetic inputs that out-of-scope actions stay blocked. | Partial |
| Effective permissions to underlying systems | Inspect the granted permissions and test whether the identity can access systems or actions outside the business need. | Partial |
| Filesystem access, network destinations and child processes | Inspect the code and observe which files, network destinations and child processes the server accesses in the sandbox. | Partial |
| Telemetry, external data recipients and sensitive data disclosure | Use data-flow analysis, source inspection, controlled network monitoring or operator documentation. | Partial |
| Hidden functionality and input validation | Inspect the source and use authorized negative tests to check how the server handles unexpected input. | Partial |
| Tool naming collisions | Verify that the client or gateway distinguishes tools with the same name across approved servers. | Automatable |

Compare observed behavior with the tool’s description and annotations. Investigate excessive privileges, malicious instructions directed at the model, arbitrary command execution or unsafe tool combinations. Trace unexpected destinations and any disclosure of sensitive data.

#### Provenance and supply chain

| Signal to collect | Verification method | Automation |
|---|---|---|
| Publisher, maintainer and vendor affiliation | Check that the registry and repository identify the publisher named in official vendor documentation. | Partial |
| Relationship between repository and distributed artifact | Use available build provenance and attestations to verify that the artifact came from the reviewed repository. | Partial |
| Package version and artifact digest pinning | Compare the version and digest with independently approved values. | Automatable |
| Signatures and attestations | Verify the signature, the identity of the trusted signer and the artifact covered by the attestation. | Automatable |
| Direct and transitive dependencies | Generate a software bill of materials and use software composition analysis to inspect the dependency tree. | Automatable |
| Known vulnerabilities and malware | Check the artifact and its dependencies against vulnerability databases, malware signatures and threat intelligence. | Automatable |
| Suspicious code, obfuscation, installation scripts and dynamic downloads | Use static analysis, malware scanning and AI-assisted review to identify code or downloads that need investigation. | Partial |
| Embedded credentials | Scan available source and artifacts for embedded secrets. | Automatable |
| Maintenance, publisher and release history | Review package age, release activity, maintainer and ownership changes, and changes in signing identity where historical evidence is available. | Partial |
| Package impersonation and typosquatting | Compare names and publisher namespaces against official vendor and registry information. | Partial |
| Externally hosted service security | Review the operator’s documentation and, when non-public data, credentials or writes are in scope, its security assessment for coverage of the service under review. | Manual |

Investigate unverified publishers or executable dependencies, signs of impersonation or compromise, exploitable vulnerabilities and unexplained obfuscation. A verified origin still calls for a software review. Use package age, popularity and ownership changes to guide that review.

#### Change control

| Signal to collect | Verification method | Automation |
|---|---|---|
| Approved artifact and resolved dependency identities | Compare artifact and dependency digests with the approved values to verify integrity. | Automatable |
| Approved endpoints, transports, protocol revisions, extensions and authentication | Compare representative requests on each hop with the approved configuration. Check that an unsupported revision cannot trigger an unapproved fallback. | Partial |
| Server instructions and definitions of tools, resources, resource templates and prompts | Compare normalized definitions and full instructions by identity and scope at discovery and refresh. Test a changed description on an existing tool as well as a new tool. Verify neither reaches the model before approval. | Automatable |
| Prompt wording used for approval | When approval depends on prompt wording, record the messages returned by `prompts/get` for representative fixed inputs. Repeat with the same inputs during change monitoring and review changes to the approved wording. | Partial |
| Changes to code, dependencies and permissions | Compare current scan results and configuration with the approved baseline. | Automatable |
| Update mechanisms, floating versions/tags and runtime code downloads | Inspect startup commands, package configuration and source code. Observe what gets updated or downloaded during controlled execution. | Partial |
| <a id="mcp-client-configuration-scanning"></a>Deployed MCP client configuration and configuration drift | Enumerate configured servers and compare endpoints, commands, arguments, environment and overrides with the approved baseline. | Automatable |
| Enforcement of approved servers, tools and access restrictions | Test that unauthorized connections, execution and tool calls are blocked at the relevant client, endpoint or gateway. | Partial |
| Ability to disable the integration and revoke access | Correlate the disablement time with access logs, outstanding sessions and job history. Verify denial within the approved time and check for later side effects. | Partial |
| Audit logging and action traceability | Correlate a test request with its authorization and execution records. For unattended actions, use the workload identity to look up its accountable owner. Exclude secrets and unnecessary sensitive payloads. | Partial |
| Third-party operator change notification | Check available operator documentation and agreements for which changes are reported and how notice is delivered. | Manual |

Investigate unapproved changes, dependencies that can change at launch, uncontrolled upgrades, unauthorized client settings, bypassable policies, gaps in audit evidence or failed revocation. For an externally hosted server, a capability fingerprint covers only the visible interface. Seek operator evidence for changes to the underlying service when non-public data, credentials or writes are in scope.

### 4. Evaluate and record evidence

Use one record per control and component. Record the assessor, date, scope, test method, expected and observed results, status and an evidence reference or N/A reason. For a bridge, require a passing result for each applicable side. Link each result to the tested baseline and any inherited assessment.

Name an owner for each required item. The assessor sets a validity date based on risk, capped by any earlier test or provider expiry. Track which approvals depend on it. When a result relies on several items, record the earliest expiry in the worksheet.

**PASS** requires evidence for the whole control. Use **FAIL** for a failed test, **UNKNOWN** for incomplete evidence and **N/A** with a reason for an inapplicable control. FAIL and UNKNOWN block approval.

Record gaps in [recommended controls](#recommended-controls) separately as findings or suggested safeguards. They inform the decision and any restrictions, but do not block approval on their own.

| Field | Hypothetical artifact integrity record |
|---|---|
| Domain / control | Provenance and supply chain / Artifact integrity |
| Signal | Executable and all 12 resolved executable dependencies, including one loaded at startup. |
| Verification method | Compare the files with an independently approved SHA-256 manifest and review the required scans. |
| Expected result | Every digest matches. Required scans cover the build and dependencies. No unresolved finding breaches release policy. |
| Observed result | All 13 digests matched. Dependency, vulnerability, code, malware and secret checks were complete. No release blockers remained. |
| Status | PASS |
| Evidence | Signed manifest, comparison report and scan reports with finding dispositions. |
| Owner and validity | Platform security team. Shared assessment A42 covers baseline B42 through 12 March 2027, subject to earlier material change. |
| Assessment context | Example-server v1.2, local stdio, isolated build 42. Assessor A, 12 December 2026. Digest verifier v1.0 in SHA-256 mode. |

Limit each conclusion to what the check examined. A clean scan establishes only that the scanner found nothing in scope. Validate heuristic and AI-generated findings before relying on them.

Keep the supporting evidence with the decision, protect sensitive information and exclude raw credentials from reports. When the integration is reassessed, keep the updated evidence with the new decision.

---

## Supporting documentation

Use your organization’s request system, approved evidence store and catalog. Link the request or profile, assessment, decision and deployed configuration.

| Component | Purpose | Audience |
|---|---|---|
| MCP Governance and Assessment Process | Summarize the [five steps](#process-overview), owners and decisions in one to two pages. | Everyone |
| MCP Request Form | Collect the [five intake fields](#step-1-request). Aim for a form the requester can complete in five minutes. | Requesters |
| MCP Security Assessment Checklist | Use the [deployment worksheet](mcp-governance-and-assessment-process.html#detailed-control-descriptions) to keep the selected controls, verification methods, scan results and [evidence records](#4-evaluate-and-record-evidence) together with the approval decision. | Security assessors and environment administrators |
| Approved MCP Catalog | List approved uses, users or workloads, environments, restrictions, owners and effective expiry. Link each entry to its tested configuration, shared evidence, review deadline and suspension procedure. Restrict access to sensitive records. Update it when the [environment administrator enables, suspends or disables access](#step-5-enable-and-monitor). | Everyone |
