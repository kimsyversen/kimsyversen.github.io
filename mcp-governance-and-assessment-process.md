# MCP Governance and Assessment Process

A Model Context Protocol (MCP) server can give an AI assistant tools to act on a user’s behalf. This proposed process helps an organization decide which teams may use those tools, where and with what permissions. An organization adopting it supplies its own request form, catalog of approved servers and approvers.

**Scope:** All local, internally hosted and externally hosted MCP servers.

## Process overview

- **Server approval (once):** Approve the server itself once — who built or runs it, how it connects and how it checks identity — and add it to the Approved MCP Catalog.
- **Use-case approval (per use):** Approve the users, client and target environments, data classification, permissions and combined tools for each use case.

| Step | Activity | Responsible | Outcome |
|---|---|---|---|
| 1 | Request | Requester | Completed intake request |
| 2 | Classify | Environment administrator | Recorded deployment model and risk level |
| 3 | Assess | Security assessor | Completed security assessment |
| 4 | Approve | Designated approver | Documented approval decision |
| 5 | Enable and monitor | Environment administrator and monitoring owner | Approved access under monitoring |

<a id="step-1-request"></a>

## Step 1 - Request

Check the Approved MCP Catalog first. If an [active self-service profile](#self-service-catalog-profiles) covers your use, use that configuration directly without submitting a request. For a new server or additional capabilities such as write tools, describe the work the team needs to do, the access it needs and who owns the request. The security assessor handles technical verification during assessment.

In this example, a QA team can already use Playwright MCP to view a staging form. The team now wants to submit it.

| Request field | Example request for Playwright MCP |
|---|---|
| MCP server | Playwright MCP |
| Link to server or package | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| Business justification | Check that a form still works after a release |
| Intended users | QA team |
| Client and runtime environment | VS Code on QA workstations (proposed local deployment) |
| Target environments and systems | QA staging and shared staging test-form apps (non-production) |
| Data classification and untrusted content | Synthetic test data; no external or untrusted content |
| Required permissions | Add permission to submit the test form in both environments |
| Business owner | QA lead |

**Outcome:** A completed intake request.

<a id="step-2-classify"></a>

## Step 2 - Classify

### Deployment model

Record where the server runs, who operates it and how the client reaches it. Two servers on the same workstation can need different connection checks.

| Deployment | How the client connects |
|---|---|
| Local on the user’s device | **stdio (direct process input/output).** The client starts the server as a child process and exchanges messages over standard input and output. Record the launch command and the account the process runs under.<br>**Streamable HTTP.** The client connects to a local service through a URL on the loopback interface, which limits network access to the same host but does not by itself isolate users or processes on a shared host. Record the endpoint, how the local process starts and who can connect to it. |
| Internally hosted | The client connects over Streamable HTTP (or a recorded custom network transport) to a service operated internally on company infrastructure or in its cloud account. Record the endpoint, transport and the team responsible. |
| Externally hosted | The client connects over Streamable HTTP (or a recorded custom network transport) to a provider-operated endpoint. Record the endpoint, transport and provider so the assessor knows who must supply evidence for server-side controls. |

Apply the [mandatory controls](#mandatory-controls-for-production-approval) for the recorded deployment and transport: Local (stdio), Local (Streamable HTTP), Internally hosted or Externally hosted. For a local bridge or proxy, assess both the local executable and the hosted server. [Open the combined bridge checklist](mcp-governance-and-assessment-process.html#bridge-checklist).

<a id="risk-level"></a>

### Proposed risk levels

[Self-service catalog profiles](#self-service-catalog-profiles) · [Hosted evidence](#hosted-evidence)

Check what the running account and tools can read or change, including access through inherited credentials (existing logins or keys already on that machine) and other tools. Assign the highest risk level that applies to that access.

Verify what technically limits the server to the requested target environments (for example, environment-scoped credentials, gateway routing policy or sandbox network rules). If the running account, credentials or network can reach a higher-sensitivity environment such as production without enforceable isolation, classify the use case at that highest reachable environment.

| Risk | Criteria |
|---|---|
| Low | Read-only access to curated public data, or no data access, using a hosted HTTPS endpoint or sandboxed local execution |
| Medium | Read-only access to non-sensitive internal data or open public content, or limited writes technically confined to low-impact non-production targets. Use a hosted endpoint or sandboxed local execution. |
| High | Sensitive data, privileged access, broad writes, production writes, public publishing, destructive operations, open untrusted external content combined with write or outbound tools, or unrestricted local execution. Classify other uses outside the Low and Medium bounds as High. |

In the Playwright MCP example, the client launches the server locally over stdio in a sandbox with a dedicated test identity. Submitting the form creates a test record, so the use case is medium risk if the assessor verifies that execution and writes are limited to the requested test scope.

If access is unclear, plan the assessment at the highest plausible level. The security assessor confirms the level during assessment. If the assessor still lacks enough evidence, keep the request pending and access disabled until the uncertainty is resolved.

**Outcome:** Deployment model, operator, transport and risk level.

<a id="step-3-assess"></a>

## Step 3 - Assess

<a id="map-reuse"></a>

### Catalog reuse routes

| Route | 01 Request | 02 Classify | 03 Assess | 04 Approve | 05 Enable |
|---|---|---|---|---|---|
| New server | Submit a request | Record deployment and risk level | Assess the server and its use | Decide whether to approve both | Check setup, add to catalog and enable |
| Approved server, new use | Describe the new use and link the catalog entry | Record deployment and risk for this use | [Confirm the baseline and assess the new use](#assess-new-use) | Decide whether to approve this use | Check setup, update catalog and enable |
| Approved server, self-service | No request needed | Covered by the catalog profile | No new assessment needed | Existing approval covers this use | Use the active profile’s configuration |

<a id="self-service-catalog-profiles"></a>

### Self-service catalog profiles

Teams can self-serve an active Low- or Medium-risk catalog profile that covers their users, client, target environments, tools and data classification.

- **Public read-only HTTPS endpoint.** Use a verified publisher. Limit sources to curated public data and queries to public information. Send no credentials.
- **Enforced read-only profile.** For an approved internal or multi-tool server, disable write and execution tools through the endpoint, server settings, token scope or gateway. Each user signs in with their own account and keeps their existing downstream permissions. Exclude open external content.

High-risk uses and changes outside the active profile require assessment and use-case approval. Submit a request for write or execution tools, local package changes, open external content, or a new client, target environment or data class.

The Playwright MCP request follows the approved server, new use route. The existing approval covers viewing the staging form. Submitting it writes data and requires assessment and approval. The assessor checks that the browser uses the dedicated test identity and that sandbox network policy limits which environments it can reach.

<a id="assess-new-use"></a>

Reuse server checks only when the catalog approval is active and the evidence still covers the deployed server. Compare the deployment with the approved baseline. If the operator, software, authentication or connection settings have materially changed, repeat the affected checks. Assess the client environment, target environments, permissions, data classification, users and combined tools for the new use. For a new assessment or repeat test, prepare an isolated test environment and obtain authorization for active testing. Follow the [assessment sequence](#1-assessment-execution) to inspect any code or packages you control before running them.

Use the [verification methods](#3-security-signals-and-verification-methods) to answer one question for each domain. Automate checks where possible and review the evidence manually wherever an automated result is inconclusive.

| Assessment domain | Key question |
|---|---|
| **Identity and authentication** | How do we verify the server’s identity, and how does it authenticate callers? |
| **Permissions and tool surface** | Does each tool and permission serve the intended task, and can the server reach anything beyond it? |
| **Provenance and supply chain** | What evidence ties the running software or hosted service to its claimed source? |
| **Change control** | How will the team detect changes, reassess them and suspend access if needed? |

Confirm the risk level, then send the designated approver for that level the [control results and supporting evidence](#4-evaluate-and-record-evidence), the proposed approval baseline and any recommended safeguards.

**Outcome:** A completed security assessment with findings and recommended safeguards.

<a id="step-4-approve"></a>

## Step 4 - Approve

Every applicable [mandatory control](#mandatory-controls-for-production-approval) must pass before production approval, including approval with restrictions. While the assessor gathers missing evidence, the request stays pending and access stays off.

| Decision | Meaning |
|---|---|
| Approved | Production requirements are met without additional restrictions. |
| Approved with restrictions | Production requirements are met with tested, enforceable restrictions. |
| Rejected | At decision time, the approver rejects the request if the risk is unacceptable or an applicable mandatory control has failed or still lacks sufficient evidence. Record the reason, including any missing evidence. |

For multi-tool servers in interactive clients such as VS Code, prefer approving a technically enforced read-only catalog profile first. Approve write tools only when credentials, server settings, network rules or the target environment technically bound the impact (for example, a non-production test environment without public publishing); if write tools can reach production data or publish freely externally without an enforceable boundary, reject the write scope for that client and offer the read-only profile instead.

<a id="github-issue-creation-with-restricted-approval"></a>
<a id="playwright-mcp-restricted-approval"></a>

**Example handoff for restricted Playwright MCP use**

| Record field | Example entry |
|---|---|
| Request | Extend the existing view-only approval to allow form submission in QA staging and shared staging. |
| Test evidence | With the restricted sandbox policy and dedicated test identity, the tester viewed the form and confirmed that submission created one test record in QA staging. The sandbox blocked access to shared staging, and the tester verified that no test record was created there. |
| Assessment and decision | To protect other teams’ tests, the assessor recommended excluding shared staging and recorded PASS for the tested restriction. Once all applicable controls passed, the approver authorized the QA team to view and submit the test form with synthetic data in QA staging only. |

Review the evidence behind each [control status](#4-evaluate-and-record-evidence) (PASS, FAIL, UNKNOWN or N/A). If a control is marked N/A, check the reason it does not apply.

<a id="approval-authority"></a>

### Proposed approval authority

| Risk level | Approver |
|---|---|
| Low | Environment administrator |
| Medium | Security assessor; use an independent approver where policy requires separation of duties. |
| High | Security assessor and relevant system or data owner (plus executive escalation if required by policy) |

Once the designated approver for that risk level authorizes a [self-service catalog profile](#self-service-catalog-profiles), the environment administrator completes the release checks before activating it. When the approvers reach a decision, record it with the date, their names, their rationale and any scheduled review date. An approval covers both the approved server (version or endpoint) and the specific use case or catalog profile (users, client and target environments, tools, data classification and any restrictions).

**Outcome:** A documented approval decision with any conditions.

<a id="step-5-enable-and-monitor"></a>

## Step 5 - Enable and monitor

For Playwright MCP, register form submission for QA staging only. If the browser gains access to shared staging, suspend the integration and reassess it.

### Release checks

- Compare the deployed configuration and restrictions with the approval record. If approval is missing or a check fails, keep access disabled and send any deviation for reassessment and a new approval decision.
- Record which events to monitor, the monitoring owner (for example, the owning development team or environment administrator) and when to escalate to the environment administrator or security assessor. Send a test event through the normal channel and confirm the monitoring owner receives it.
- Once all checks pass, register or update the integration in the Approved MCP Catalog, enable access and mark it active.

### Monitoring and reassessment

The monitoring owner and environment administrator watch for [configuration drift](#mcp-client-configuration-scanning) (unapproved changes to live settings), notices from the publisher or operator, and new security risks. They escalate to the environment administrator or security assessor when needed. Reassess any material change to:

- The software version or artifact, server operator or hosting environment.
- Client configuration, authentication, accessible credentials, permissions or enforcement controls.
- The intended use, client or target environments, data access, content sources, server instructions, approved prompt wording, available tools or agent capabilities.
- Known security risks.

### When to reassess, suspend or disable access

| Trigger | Response |
|---|---|
| Planned material change | Revisit [classification](#step-2-classify) if deployment or risk has changed. Repeat the affected checks, obtain [a new approval decision](#step-4-approve) and complete the [release checks](#release-checks) before enabling the change. |
| Scheduled review due | Confirm the server, client and target environments, any required operator evidence and restrictions still match the approval record. Revisit classification and assessment for any change, then renew or revoke approval. |
| Unexpected change that invalidates a mandatory control or approval condition | Suspend affected access and update the catalog. Revisit classification if needed, repeat the affected checks and restore access only after a new approval and successful release checks. |
| Suspected compromise or credential exposure | The environment administrator suspends affected access immediately, updates the catalog and alerts the security assessor or incident process. Credential owners revoke any credentials that may be exposed. After containment and reassessment, the designated approver authorizes restoration and the environment administrator repeats the release checks. |
| Approval revoked | The designated approver may revoke approval at any time and records the decision and reason. The environment administrator disables the integration, removes its access and updates the catalog. |

**Outcome:** Approved access, enabled and monitored for material changes.

---

<a id="enterprise-controls-that-put-the-principles-into-practice"></a>

## Governance principles and controls

| Layer | What it covers |
|---|---|
| **1. Platform guardrails** | [Recommended controls](#recommended-controls) that establish platform-wide guardrails and security hygiene across MCP servers. |
| **2. Approval gates** | [Mandatory controls](#mandatory-controls-for-production-approval) that each proposed deployment and use case must meet before production approval. |
| **3. Evidence checks** | [Signals and verification methods](#3-security-signals-and-verification-methods) that assessors use to prove the gates and spot wider risks. |

### Governing principles

| Principle | Requirement |
|---|---|
| **Default deny** | Allow production use only after approval. Before approval, limit connections and execution to [isolated, authorized assessment](#1-assessment-execution). |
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
| Execution isolation | Run local servers in a restricted container, sandbox or VM. Without isolation, package code can read local credentials available to its process. |
| Network security | Deny outbound connections by default and allow only the destinations and ports the MCP server needs for its approved use. |
| Identity | Give each server a dedicated, least-privileged workload identity and prevent it from inheriting unrelated credentials. Where a server acts on behalf of a user, configure user-scoped delegation rather than a shared service identity (mandatory gate: [Downstream user access](#mandatory-controls-for-production-approval)). |
| Tool approval and permissions | Scan server instructions, tool descriptions and prompts for signs of prompt injection, then review them manually. Check that sensitive tools behave as described. When approving servers and tools, [review their combined permissions](#permissions-and-tool-surface) because a malicious description can steer the model into misusing another server’s tool. |
| Change management | Automate baseline comparisons of deployed versions, configuration, server instructions and tool definitions against the approved baseline, and route material changes through [Step 5 reassessment and approval](#step-5-enable-and-monitor). |

### Mandatory controls for production approval

These are proposed organizational approval requirements, not a summary of MCP protocol MUST statements. For example, this baseline requires authenticated callers for local Streamable HTTP, while the protocol says servers SHOULD implement proper authentication. Every applicable control must pass before production approval. [MCP transport security guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security--endpoint).

**Overview by deployment model.** Hosted columns assume Streamable HTTP (mark HTTP controls N/A for custom non-HTTP transports). For a local bridge to a hosted server, apply both local and hosted controls.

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
| **OAuth client and proxy controls (3)** *(Discovery destinations, PKCE, proxy consent)* | N/A | Required if *(using MCP OAuth or proxy)* | Required if *(using MCP OAuth or proxy)* | Required if *(using MCP OAuth or proxy)* |
| **Token handling** | N/A | Required if *(using bearer tokens or API keys)* | Required if *(using bearer tokens or API keys)* | Required if *(using bearer tokens or API keys; operator evidence for downstream calls)* |
| **Provider custody of credentials** | N/A | N/A | N/A | Required if *(provider holds downstream credentials; operator evidence)* |
| **Tenant isolation** | N/A | N/A | Required if *(multi-tenant)* | Required if *(multi-tenant; operator evidence)* |
| **User and resource authorization (2)** *(Downstream user access, Resource read authorization)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* |
| **Host consent and human approval (4)** *(User consent, Elicitation, URL elicitation, Human approval)* | Required if *(interactive host, elicitation or approval policy)* | Required if *(interactive host, elicitation or approval policy)* | Required if *(interactive host, elicitation or approval policy)* | Required if *(interactive host, elicitation or approval policy)* |
| **Tool input validation and output sanitization** | Required if *(exposes tools)* | Required if *(exposes tools)* | Required if *(exposes tools)* | Required if *(exposes tools)* |
| **Total applicable (of 28)** | **9 always required** (8 required if applicable · 11 N/A) | **11 always required** (14 required if applicable · 3 N/A) | **11 always required** (14 required if applicable · 3 N/A) | **10 always required** (15 required if applicable · 3 N/A) |

**Detailed control descriptions.**

| Mandatory control | Applies to | Pass condition |
|---|---|---|
| Publisher or operator identity | All integrations | Verify who published the artifact or operates the service and record the reviewed artifact or endpoint in the proposed baseline. |
| Caller access | All integrations | Verify who can discover capabilities and invoke operations matches the approved caller policy (including any explicitly permitted anonymous access).<br>**Local (stdio):** verify which host workspaces or agents can invoke the server and confirm it opens no network listener.<br>**Local (Streamable HTTP):** require caller authentication (no anonymous loopback access). |
| Artifact integrity | Local (stdio), local (Streamable HTTP) and internally hosted (executable artifacts under organizational control) | Verify the identity and integrity of the artifact and its resolved executable dependencies using digests or other integrity evidence. |
| Network transport | Internally hosted and externally hosted integrations, and local (Streamable HTTP) services where policy requires transport encryption | Verify the endpoint’s identity, that the server accepts only encrypted connections (HTTPS for HTTP endpoints), and that the client validates the server certificate. |
| Local process launch | Local (stdio) and local (Streamable HTTP) workstation processes | Verify who controls the launch or service configuration, which local account runs the server and which credentials or environment variables it inherits. [Local hardening guide](https://nhimg.org/local-mcp-server-security-guide) |
| Workstation HTTP listener | Local (Streamable HTTP) services intended only for use on the same device | Verify the local service binds only to loopback (`127.0.0.1` or `::1`, the IPv6 loopback address defined by [RFC 4291 §2.5.3](https://www.rfc-editor.org/rfc/rfc4291.html#section-2.5.3)) so other network hosts cannot reach it ([MCP transport guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security--endpoint)).<br>**Shared multi-user hosts:** isolate the listener by user (OS-ACL IPC, a separate network namespace or mutual TLS (mTLS) with a user-private client key). |
| HTTP origin validation | Local (Streamable HTTP), internally hosted and externally hosted HTTP servers (Streamable HTTP and legacy HTTP+SSE) | Verify that the server validates the `Origin` header on incoming connections and rejects a present, invalid `Origin` header (with HTTP 403 for Streamable HTTP). |
| HTTP header consistency | Body-processing Streamable HTTP servers using MCP revision 2026-07-28 | Verify that the server rejects each header validation failure with HTTP 400 and JSON-RPC error code `-32020` (`HeaderMismatch`). Cover missing required headers, malformed header values and mismatches between mirrored headers and their corresponding body values. [MCP server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |
| OAuth discovery destinations | Clients that fetch OAuth discovery metadata (HTTP transports) | Verify the client restricts metadata and endpoint requests to approved destinations.<br>Verify resolved addresses and each redirect against the same network policy. |
| OAuth authorization code protection | Clients using the OAuth authorization code flow (HTTP transports) | Verify the client uses Proof Key for Code Exchange (PKCE) and selects `S256` when technically capable.<br>Confirm it stops before authorization if authorization server metadata advertises no usable PKCE challenge method. |
| OAuth proxy consent | MCP proxies using a static upstream client ID for multiple or dynamically registered MCP clients (HTTP transports) | Approve one client for a test user, then verify the proxy requires that user’s separate consent for a second client before redirecting to the upstream authorization server. |
| Access limits | All integrations | Record and test the system, filesystem and outbound network limits on components you control in an isolated environment with production-equivalent settings. At release, verify production settings match the tested baseline.<br>**Externally hosted:** obtain operator evidence when approval depends on server-side access limits. |
| Production administration | Internally hosted services, and externally hosted services handling non-public data, credentials or state-changing operations | Identify who can deploy or administer the service and verify production privileges are restricted and logged per actor.<br>Review internal access records for an internally hosted service, or obtain operator evidence for an in-scope externally hosted service. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide) |
| Provider custody of credentials | Externally hosted services that hold downstream credentials | Obtain evidence of how the provider protects and revokes the credentials it holds. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide) |
| Downstream user access | Integrations acting on behalf of users | Test with two users who can call the same tool but own different records: each can act on permitted objects and is denied the other’s restricted objects.<br>**Local deployments:** run across two user accounts under the intended credential provisioning flow to confirm no shared over-privileged credential is used. |
| Tenant isolation | Internally or externally hosted integrations shared by multiple tenants | **Internally hosted:** test identities from two tenants (or workload identities for unattended integrations) to confirm own-tenant access succeeds and cross-tenant reads and writes are denied.<br>**Externally hosted:** obtain operator evidence separating tenant data and state, and run the two-tenant test when two authorized test tenants or workspaces are available. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide) |
| Resource read authorization | Servers exposing protected MCP resources | Request the same protected resource with an authorized and an unauthorized identity (separate local sessions or credentials for local servers): authorized succeeds and unauthorized is denied.<br>Cover all URI sources, including resource templates and links returned by tools.<br>**Shared cache:** if a server, client, host or gateway caches reads across identities, repeat the unauthorized request after the authorized read populates the cache and confirm no private content is returned. |
| Permitted data use | All externally hosted integrations, and local or internally hosted integrations that access or transmit data (including into a cloud-hosted host or model) | Record the applicable data-handling rule and evidence permitting the intended use and recipients (resolve unclear cases with the data owner before approval).<br>**Externally hosted:** for a public read-only profile, record the public-only query rule and confirm the approved client sends public information only. When non-public data may be sent, obtain operator or contractual evidence covering data retention, secondary use and sub-processors. |
| Token handling | Servers accepting bearer tokens, API keys or other access credentials (HTTP transports) | Verify the server rejects invalid and expired credentials, plus untrusted issuers and wrong audiences for OAuth or JWT tokens.<br>With a valid credential, verify it rejects operations outside the granted scope.<br>**Downstream calls:** verify the server never forwards the inbound MCP credential and uses a separate scoped credential when auth is required (for externally hosted servers, obtain operator evidence for unobservable backend calls). |
| Enforcement of restrictions | All integrations | Verify production policy is configured to permit only approved servers and configurations, and block untrusted workspaces or projects from launching or connecting unapproved local or remote servers.<br>In the isolated assessment environment, directly test each restriction using production-equivalent policy (for example, denying a write under read-only access). At release, verify production policy matches the tested baseline.<br>**Untrusted content:** using synthetic untrusted input in the isolated assessment environment, confirm out-of-scope actions stay blocked and required human approvals still trigger. |
| User consent | Hosts invoking tools or sharing user data | Verify the host obtains explicit user consent covering the tool use and data sharing.<br>Confirm calls or disclosures outside that consent are blocked. |
| Requests for user input (elicitation) | Integrations with elicitation enabled | Verify the host identifies the requesting server and lets the user decline or cancel.<br>**Forms:** verify users can review and edit replies and the server never requests secrets such as passwords or API keys. |
| URL elicitation | Integrations with URL mode enabled | Verify the host displays the full URL, never prefetches it or its metadata and opens it only with explicit consent.<br>Confirm the MCP client and model cannot inspect the opened page or user input.<br>**Authorization flows:** verify only the user who started the request can complete it. |
| Human approval for sensitive actions | Tool actions that policy requires a person to approve | Verify that the action has no effect while approval is pending or after denial, and proceeds only when an authorized person approves that specific action. |
| Action traceability | All integrations | In the isolated assessment environment, trace a synthetic test action through the deployed-equivalent logging path from initiating user or workload owner through requested operation, authorization decision (where applicable) and outcome. Verify that production logging is configured to capture the same fields.<br>**Local (stdio):** trace the host or client policy decision and downstream audit log.<br>**Externally hosted:** trace client or gateway logs for all calls, and obtain operator evidence or customer-accessible audit logs whenever the server makes authorization decisions or modifies state. |
| Tool input validation and output sanitization | Servers exposing tools | Verify the server validates inputs for each exposed tool against its schema and allowed values. Record a valid request and an invalid request rejected before any action.<br>Verify that each tool sanitizes results for its intended output format. Record the expected handling of a harmless test marker and the returned result, including an error response where applicable. [MCP tool security requirements](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#security-considerations) |
| Resource limits and secure failure | All integrations | **Tool calls:** verify server-side rate limiting for every server that exposes tools. For an externally hosted server, use authorized observations or operator evidence. [MCP tool security requirements](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#security-considerations)<br>**Resource limits:** verify that CPU, memory or other configured limits stop excess work on components you control. For a server without tools, verify at least one such limit on the components you control.<br>**Fail closed:** verify operations under your control have no effect when authorization is denied or cannot complete.<br>**Externally hosted:** test observable denials and client- or gateway-enforced timeouts or throttling directly. When non-public data, credentials or state-changing operations are in scope, obtain operator evidence for server-side resource limits and authorization failure handling where applicable. |
| Revocation | All integrations | Verify that the environment administrator can disable the integration and cut off its access. |

## Assessor reference: security assessment approach

This optional assessor reference supplements the five-step process. Treat it as a starting baseline and adapt the depth, tooling and evidence to your environment. Before assessing an integration, agree on the [risk levels](#risk-level), [who can approve each level](#approval-authority) and what evidence they need. The four-domain structure is adapted from the [NHI MCP Server Trust Assessment Guide](https://nhimg.org/mcp-server-trust-assessment-guide), with endpoint and agent-context guidance from [Backslash Security](https://www.backslash.security/learning/how-to-evaluate-an-mcp-server-s-risk-before-employees-install-it).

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
   - Inventory all advertised tools, resources, prompts, server instructions and required authentication.

4. **Review combined tool access and untrusted content.**
   - Review the combined access the agent gains when this server’s tools can be used alongside other enabled tools.
   - Inspect tool definitions, resources, prompts and sample responses as untrusted input (even when assisted by an AI tool).
   - Record who controls that content and what actions it could trigger through the agent’s other tools.

5. **Test the applicable controls.**
   - Use the [mandatory pass conditions](#mandatory-controls-for-production-approval) to test authentication, permissions, credential isolation, runtime behavior and proposed restrictions within authorized scope.
   - Keep destructive tests off production systems, and scale indirect prompt injection tests to the assessed risk level whenever the agent reads untrusted input.

6. **Document the proposed approval baseline.**
   - Record the tested client configuration, target environments, permissions, server instructions, capability fingerprints, runtime restrictions, endpoint and auth settings (credential references only, never raw secrets).
   - **Software you deploy:** record the server artifact, resolved dependencies and verified digests or integrity evidence.
   - **Externally hosted service:** identify the endpoint operator and link any required operator evidence for server-side controls.
   - If approved, the environment administrator checks the live deployment against this baseline [before enabling access](#step-5-enable-and-monitor).

7. **Send the assessment to the approver.**
   - Confirm the risk level and [record the result and supporting evidence](#4-evaluate-and-record-evidence) for each selected control.
   - Send the confirmed risk level, proposed baseline and recommendation to the designated approver for that level, highlighting any unresolved controls and required safeguards.

### 2. Scanning techniques and applicability

Select evidence by deployment model and connection checks by transport. Required means the assessor must collect the evidence. The approval decision rests on the [mandatory pass conditions](#mandatory-controls-for-production-approval).

<a id="hosted-evidence"></a>

#### Hosted evidence

For an externally hosted server, test the behavior you can observe. When a control calls for operator evidence, verify that the reports, test summaries or documentation cover the service, time period and control under review. See [access limits](mcp-governance-and-assessment-process.html#ctrl-access-limits) and [resource limits and secure failure](mcp-governance-and-assessment-process.html#ctrl-resource-limits-and-secure-failure) for the pass conditions.

<a id="scanning-applicability-matrix"></a>

#### Evidence to collect by deployment model

| Technique | Local (stdio or Streamable HTTP) | Internally hosted (remote) | Externally hosted (remote) |
|---|---|---|---|
| Provenance and identity verification | Required | Required | Required |
| Dependency inventory and vulnerability scanning | Required | Required | If available |
| Static code analysis (SAST) | Required | Required | If available |
| Static malware indicator scanning | Required | Required | If available |
| Secret scanning | Required | Required | If available |
| MCP-specific scanning and capability discovery | Required | Required | Required |
| Client configuration, connection security and caller access | Required for the configured transport | Required for the configured transport | Required for the configured transport |
| Running account and inherited credentials | Required (workstation account) | Required (workload identity and service credentials) | Required for the client or agent; obtain operator evidence when the server holds credentials or accesses non-public data |
| Untrusted content and cross-tool exposure analysis | Required | Required | Required |
| Indirect prompt injection testing | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth |
| Runtime behavioral analysis | Required | Required | Required for observable behavior |
| Third-party operator security assessment | N/A | As applicable (if run on a managed third-party platform) | Required when non-public data, credentials or writes are in scope |
| Update mechanism analysis | Required (launch command, package manager and auto-updates) | Required (deployment pipeline, image tags and dependencies) | Inspect observable capability changes; obtain operator evidence when non-public data, credentials or writes are in scope |
| Change baseline and runtime enforcement verification | Required | Required | Required |
| Action traceability | Required (for stdio: host/client policy decision and downstream logs) | Required | Required (client or gateway logs, plus operator evidence or customer-accessible audit logs for server-side authorization or writes) |

<a id="1-security-signals-and-verification-methods"></a>

### 3. Security signals and verification methods

These tables list the concrete signals to collect and how to verify them when running the [scanning techniques in section 2](#2-scanning-techniques-and-applicability).

#### Identity and authentication

| Signal to collect | Verification method | Automation |
|---|---|---|
| Server identity, URL, domain and operator | Verify publisher affiliation, endpoint identity and TLS for network endpoints. | Partial |
| Authentication mechanism and OAuth metadata | Identify how the server authenticates callers. Where it uses OAuth, compare the discovery metadata with the configuration. | Partial |
| Token audience, issuer and expiration | Use test credentials to confirm that valid tokens work and tokens with the wrong audience, an untrusted issuer or an expired lifetime are rejected. | Partial |
| Requested and granted scopes | Compare the scopes requested and granted during authorization with the permissions the use case requires. | Partial |
| Credential handling and inherited environment variables | Scan the source and configuration, then inspect which environment variables the process inherits in the sandbox. | Partial |
| Running account and inherited credentials (SSH keys, Git, cloud and package registry credentials) | Identify the running account, its inherited privileges and the credential stores it can reach. Use synthetic credentials to check isolation. | Partial |
| Token passthrough and downstream credentials | Trace outbound credential use on authenticated and anonymous downstream API calls. | Partial |
| Shared or long-lived credentials | Review configuration and documentation to identify credentials used by multiple workloads or retained for long periods. | Partial |

Investigate any accepted invalid credential, unsafe token handling or token passthrough. Check whether the running account can use unrelated credentials or has more privilege than the task needs.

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
| Approved endpoint, transport and authentication configuration | Inspect the configuration and observed connection to verify that the endpoint, transport and authentication match the approval. | Partial |
| Server instructions and definitions of tools, resources, resource templates and prompts | Compare canonicalized definitions and the full server instructions with the approved baseline. Flag additions, removals and edits. | Automatable |
| Prompt wording used for approval | When approval depends on prompt wording, record the messages returned by `prompts/get` for representative fixed inputs. Repeat with the same inputs during change monitoring and review changes to the approved wording. | Partial |
| Changes to code, dependencies and permissions | Compare current scan results and configuration with the approved baseline. | Automatable |
| Update mechanisms, floating versions/tags and runtime code downloads | Inspect startup commands, package configuration and source code. Observe what gets updated or downloaded during controlled execution. | Partial |
| <a id="mcp-client-configuration-scanning"></a>Deployed MCP client configuration and configuration drift | Enumerate configured servers and compare endpoints, commands, arguments, environment and overrides with the approved baseline. | Automatable |
| Enforcement of approved servers, tools and access restrictions | Test that unauthorized connections, execution and tool calls are blocked at the relevant client, endpoint or gateway. | Partial |
| Ability to disable the integration and revoke access | Disable the test integration and verify that its managed access path no longer reaches the target system. If the integration has credentials, revoke them and verify they no longer work. | Partial |
| Audit logging and action traceability | Correlate a test request with its authorization and execution records. For unattended actions, use the workload identity to look up its accountable owner. Exclude secrets and unnecessary sensitive payloads. | Partial |
| Third-party operator change notification | Check available operator documentation and agreements for which changes are reported and how notice is delivered. | Manual |

Investigate unapproved changes, dependencies that can change at launch, uncontrolled upgrades, unauthorized client settings, bypassable policies, gaps in audit evidence or failed revocation. For an externally hosted server, a capability fingerprint covers only the visible interface. Seek operator evidence for changes to the underlying service when non-public data, credentials or writes are in scope.

### 4. Evaluate and record evidence

For every applicable mandatory control, compare the observed result with the pass condition and record **PASS**, **FAIL**, **UNKNOWN** or **N/A**. Treat **UNKNOWN** (insufficient evidence) as blocking approval like **FAIL**, and record why any **N/A** control does not apply.

Record gaps in [recommended controls](#recommended-controls) separately as findings or suggested safeguards. They inform the decision and any restrictions, but do not block approval on their own.

| Field | Hypothetical artifact integrity record |
|---|---|
| Domain / control | Provenance and supply chain / Artifact integrity |
| Signal | SHA-256 digest of executable artifact |
| Verification method | Calculate the executable’s SHA-256 digest and compare it with the independently approved digest. |
| Expected result | The calculated digest matches the approved digest. |
| Observed result | The two digests matched. |
| Status | PASS |
| Evidence | Artifact verification report containing the calculated and approved digests. |
| Assessment context | Hypothetical example only; no assessment event is represented. Example-server v1.2 is checked with test verifier v1.0 in SHA-256 mode. |

Limit each conclusion to what the check examined. A clean scan establishes only that the scanner found nothing in scope. Validate heuristic and AI-generated findings before relying on them.

Keep the supporting evidence with the decision, protect sensitive information and exclude raw credentials from reports. When the integration is reassessed, keep the updated evidence with the new decision.

---

## Supporting documentation

Keep the workflow, intake form, assessment checklist and catalog linked so reviewers can trace each approved deployment to its decision and evidence through the request or the active catalog profile.

| Component | Purpose | Audience |
|---|---|---|
| MCP Governance and Assessment Process | Summarize the [five steps](#process-overview), owners and decisions in one to two pages. | Everyone |
| MCP Request Form | Collect the [nine intake fields](#step-1-request). Aim for a form the requester can complete in five minutes. | Requesters |
| MCP Security Assessment Checklist | Keep the selected controls, verification methods, scan results and [evidence records](#4-evaluate-and-record-evidence) together with the approval decision. | Security assessors and environment administrators |
| Approved MCP Catalog | Maintain a searchable register of approved servers and their approved use cases (users, client and target environments, configurations, restrictions, owners and review dates). Update it when the [environment administrator enables, suspends or disables access](#step-5-enable-and-monitor). | Everyone |
