# MCP Governance and Assessment Process

**Purpose:** Assess and approve MCP servers before enabling access. Verify the approved configuration at release, then monitor for material changes that require reassessment.

**Scope:** All local, internally hosted and externally hosted MCP servers.

## Process overview

| Step | Activity | Responsible | Outcome |
|---|---|---|---|
| 1 | Request | Requester | Completed intake request |
| 2 | Classify | Environment administrator | Deployment model, operator, transport and risk level |
| 3 | Assess | Security assessor | Completed security assessment |
| 4 | Approve | Designated approver | Documented approval decision |
| 5 | Enable and monitor | Environment administrator and monitoring owner | Securely configured and monitored integration |

<a id="step-1-request"></a>

## Step 1 - Request

Describe the work the team needs to do, the access it needs and who owns the request. The security assessor handles technical verification during assessment.

| Request field | Example request for GitHub issue management |
|---|---|
| MCP server | GitHub MCP Server |
| Link to server or package | [github/github-mcp-server](https://github.com/github/github-mcp-server) |
| Business justification | Assist developers with issue management |
| Intended users | Development team |
| Systems and data accessed | Internal GitHub repositories |
| Required permissions | Read repositories, create issues |
| Business owner | Development team manager |

**Outcome:** A completed intake request.

<a id="step-2-classify"></a>

## Step 2 - Classify

### Deployment model

Record where the server runs, who operates it and how the client reaches it. Two servers on the same workstation can need different connection checks.

| Deployment | How the client connects |
|---|---|
| Local on the user’s device | **stdio.** The client starts the server as a child process and exchanges messages over standard input and output. Record the launch command and the account the process runs under.<br>**Streamable HTTP.** The client connects to a local service through a URL on the loopback interface. Record the endpoint, how the local process starts and who can connect to it. |
| Internally hosted | The client connects over Streamable HTTP (or a recorded custom network transport) to a service operated internally on company infrastructure or in its cloud account. Record the endpoint, transport and the team responsible. |
| Externally hosted | The client connects over Streamable HTTP (or a recorded custom network transport) to a provider-operated endpoint. Record the endpoint, transport and provider so the assessor knows who must supply evidence for server-side controls. |

Apply the [mandatory controls](#mandatory-controls-for-production-approval) for the recorded deployment and transport: Local (stdio), Local (Streamable HTTP), Internally hosted or Externally hosted. If a local bridge or proxy package connects to a hosted server, apply the controls for both the local executable and the hosted deployment.

<a id="risk-level"></a>

### Proposed risk levels

Check what the running account and tools can read or change, including access through inherited credentials and other tools. Assign the highest risk level that applies to that access.

| Risk | Criteria |
|---|---|
| Low | Public data or no data access, with read-only access where applicable and restricted execution |
| Medium | Non-sensitive internal data or limited write access, with restricted execution |
| High | Sensitive data, privileged access, broad write access, destructive operations or unrestricted execution |

For example, a server with restricted execution and access limited to reading and creating issues in a non-sensitive internal repository is medium risk. If it can also read sensitive data, classify it as high risk.

If access is unclear, plan the assessment at the highest plausible level. The security assessor confirms the level during assessment. If the assessor still lacks enough evidence, keep the request pending and access disabled until the uncertainty is resolved.

**Outcome:** Deployment model, operator, transport and risk level.

<a id="step-3-assess"></a>

## Step 3 - Assess

Prepare an isolated test environment and obtain authorization for active testing. Follow the [assessment sequence](#1-assessment-execution) to complete static checks on artifacts under organizational control before running them.

Use the [verification methods](#3-security-signals-and-verification-methods) to answer one question for each domain. Automate checks where possible and review the evidence manually wherever an automated result is inconclusive.

| Assessment domain | Key question |
|---|---|
| **Identity and authentication** | How do we verify the server’s identity, and how does it authenticate callers? |
| **Permissions and tool surface** | Does each tool and permission serve the intended task, and can the server reach anything beyond it? |
| **Provenance** | What evidence ties the running software or hosted service to its claimed source? |
| **Change control** | How will the team detect changes, reassess them and suspend access if needed? |

Send the designated approver the [control results and supporting evidence](#4-evaluate-and-record-evidence), the proposed approval baseline and any recommended safeguards.

**Outcome:** A completed security assessment with findings and recommended safeguards.

<a id="step-4-approve"></a>

## Step 4 - Approve

Every applicable [mandatory control](#mandatory-controls-for-production-approval) must pass before production approval, including approval with restrictions.

| Decision | Meaning |
|---|---|
| Approved | Production requirements are met without additional restrictions. |
| Approved with restrictions | Production requirements are met with additional safeguards that have been tested and can be enforced. |
| Rejected | The risk is unacceptable, or an applicable mandatory control has failed or lacks sufficient evidence. |

Review the evidence behind each control result (PASS, FAIL, UNKNOWN or N/A). If a control is marked N/A, check the reason it does not apply.

<a id="approval-authority"></a>

### Proposed approval authority

| Risk level | Approver |
|---|---|
| Low | Environment administrator |
| Medium | Security assessor |
| High | Security assessor and relevant system or data owner, with escalation where required |

When the approvers reach a decision, record it with the date, their names and their rationale. For an approval, include the approved baseline and any restrictions.

**Outcome:** A documented approval decision with any conditions.

<a id="step-5-enable-and-monitor"></a>

## Step 5 - Enable and monitor

### Release checks

Compare the deployed configuration and restrictions with the approval record. If approval is missing or a release check fails, keep access disabled. Send any deviation for reassessment and approval.

Before release, record which events to monitor, the monitoring owner (for example, the owning development team or environment administrator) and when to notify environment administration or security. Send a representative test event through the normal channel and confirm the reviewer receives it. Once all release checks pass, register or update the integration in the approved MCP catalogue, enable access and mark it active.

### Monitoring and reassessment

The monitoring owner (for example, a development team tracking its own dependencies and changes) and environment administrator monitor [configuration drift](#mcp-client-configuration-scanning), notices from the publisher or operator, and new security risks, notifying environment administration or security when escalation is needed. Reassess material changes in any of these areas.

- The software version or artifact, server operator or hosting environment.
- Client configuration, authentication, accessible credentials, permissions or enforcement controls.
- The intended use, data access, content sources, server instructions, approved prompt wording, available tools or agent capabilities.
- Known security risks.

### When to reassess, suspend or disable access

| Trigger | Response |
|---|---|
| Planned material change | Revisit [classification](#step-2-classify) if deployment or risk has changed. Repeat the affected checks and obtain [a new approval decision](#step-4-approve) before enabling the change. |
| Unexpected change that invalidates a mandatory control or approval condition | Suspend affected access and update the catalogue. Revisit classification if needed, repeat the affected checks and restore access only after a new approval and successful release checks. |
| Suspected compromise or credential exposure | The environment administrator suspends affected access immediately, updates the catalogue and alerts the security assessor or incident process. Credential owners revoke credentials that may be exposed. After containment and reassessment, the designated approver authorizes restoration. The environment administrator repeats the release checks before reconnecting. |
| Approval revoked | The designated approver may revoke approval at any time. The approver records the decision and reason. The environment administrator disables the integration, removes its access and updates the catalogue. |

**Outcome:** A securely configured and continuously governed MCP integration.

---

<a id="enterprise-controls-that-put-the-principles-into-practice"></a>

## How to govern MCP servers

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

Apply your existing software controls to the packages you deploy. For every integration, also review the access the agent gains when it can use several tools together.

| Control | Recommendation |
|---|---|
| Package governance | Use approved packages from approved publishers. Before reusing review evidence, verify that the client launches the reviewed executable with its reviewed dependencies. Launch the installed binary directly because `npx` can install a missing package in its cache. |
| Software distribution | Configure deployments to install approved MCP server packages and dependencies only from a controlled internal registry. |
| Version pinning and dependency locking | Pin each server package to its approved version and install dependencies from a reviewed lockfile. Lock direct and transitive versions to reduce the risk of automatically installing a compromised release through a version range. |
| Supply chain security | Verify the package’s provenance and scan the server and its direct and transitive dependencies for known vulnerabilities and malware. Investigate scanner findings before approval. |
| Execution isolation | Run local servers in a restricted container, sandbox or VM. Without isolation, package code can read local credentials available to its process. |
| Network security | Deny outbound connections by default and allow only the destinations and ports the MCP server needs for its approved use. |
| Identity | Give each server a dedicated, least-privileged workload identity and prevent it from inheriting unrelated credentials. For actions on behalf of a user, enforce that user’s permissions on the downstream operation and resource. |
| Tool approval and permissions | Scan server instructions, tool descriptions and prompts for signs of prompt injection, then review them manually. Check that sensitive tools behave as described. When approving servers and tools, [review their combined permissions](#permissions-and-tool-surface) because a malicious description can steer the model into misusing another server’s tool. |
| Change management | Compare deployed versions, configuration, server instructions and tool definitions with the approved baseline. Reassess material changes and obtain approval before enabling them. |

## Security assessment methodology

Before assessing an integration, agree on the risk levels, who can approve each level and what evidence they need. The four-domain structure is adapted from the [NHI MCP Server Trust Assessment Guide](https://nhimg.org/mcp-server-trust-assessment-guide), with endpoint and agent-context guidance from [Backslash Security](https://www.backslash.security/learning/how-to-evaluate-an-mcp-server-s-risk-before-employees-install-it).

<a id="3-assessment-execution"></a>

### 1. Assessment execution

Test the configuration and policy intended for production in an isolated environment with restricted network access and synthetic data. Use dedicated, least-privileged test credentials for authentication and mock secrets to check credential isolation. Keep unapproved servers off employee workstations and obtain authorization before any active testing, including tests of third-party services.

1. **Set the assessment scope.**
   - **Confirm the target.** Identify the publisher or operator. Use the effective central, user and workspace settings to confirm which executable and package version the client will launch, or which endpoint it will contact.
   - **Select the checks.** Record the applicable [mandatory controls](#mandatory-controls-for-production-approval) and the [evidence to collect for the deployment model](#scanning-applicability-matrix).
   - **Record the client’s access.** Identify the client, its execution identity, available credentials and tools, sources of untrusted content, and runtime restrictions.

2. **Inspect the artifacts before running code.** Obtain available artifacts without executing them. Reuse enterprise tools where possible and keep a separate record of tool versions and configurations. Before sending code, tool metadata or responses to an external scanner, check how it handles that data. Use the [domain verification methods](#3-security-signals-and-verification-methods) to check provenance, analyze code and dependencies, and look for malware indicators and embedded secrets. Record the findings.

3. **Record what the server exposes.** After completing the applicable static checks, connect from the test environment. Build an inventory of the capabilities the server exposes and the authentication it requires.

4. **Review how server content could influence tool use.** Inspect tool definitions, resources, prompts and sample responses. Treat this content as untrusted even when an AI tool helps with the review. Record who controls the content and what actions it could influence through the agent’s other tools.

5. **Test the applicable controls.** Use the pass conditions in the [production checklist](#mandatory-controls-for-production-approval) to test authentication, permissions, credential isolation, runtime behavior and proposed restrictions within the authorized scope. For example, if the integration is meant to be read-only, record whether it blocks a write. Where the agent reads untrusted input, scale indirect prompt injection testing to the assessed risk. Keep destructive tests off production systems.

6. **Document the proposed approval baseline.** Record the tested client configuration, permissions, server instructions, capability fingerprints and runtime restrictions. Include any endpoint, authentication and environment settings. Record credential references only.
   - **Software you deploy.** Record the server artifact and its resolved dependencies, with the digests or other integrity evidence you verified.
   - **Provider-hosted service.** Identify the operator of the recorded endpoint. Link its evidence for the controls it enforces.

   If the baseline is approved, the environment administrator uses it to check the deployment [before enabling access](#step-5-enable-and-monitor).

7. **Send the assessment to the approver.** For each selected control, [record the result and supporting evidence](#4-evaluate-and-record-evidence). Send the proposed baseline with your recommendation, identifying unresolved controls and any safeguards needed for approval.

#### Mandatory controls for production approval

Every applicable control must pass before production approval.

**Overview by deployment model.** Hosted columns assume Streamable HTTP (mark HTTP controls N/A for custom non-HTTP transports). For a local bridge to a hosted server, apply both local and hosted controls.

| Control or group | Local (stdio) | Local (Streamable HTTP) | Internally hosted | Externally hosted |
|---|---|---|---|---|
| **Required by deployment** | | | | |
| **Core controls (7)** *(Caller access, Access limits, Resource limits and secure failure, Publisher or operator identity, Enforcement of restrictions, Action traceability, Revocation)* | Required | Required | Required | Required *(Operator evidence for Access limits, Resource limits and secure failure, and Action traceability)* |
| **Local process launch** | Required | Required | N/A | N/A |
| **Workstation HTTP listener** | N/A | Required | N/A | N/A |
| **Artifact integrity** | Required | Required | Required | N/A |
| **Production administration** | N/A | N/A | Required | Required *(Operator evidence)* |
| **HTTP origin validation** | N/A | Required | Required | Required |
| **Network transport** | N/A | Required if *(shared multi-user host or policy)* | Required | Required |
| **Permitted data use** | Required if *(accessing or sending data)* | Required if *(accessing or sending data)* | Required if *(accessing or sending data)* | Required *(Operator evidence)* |
| **Required only when a feature or setup applies** | | | | |
| **HTTP header consistency** | N/A | Required if *(MCP 2026-07-28)* | Required if *(MCP 2026-07-28)* | Required if *(MCP 2026-07-28)* |
| **OAuth client and proxy controls (3)** *(Discovery destinations, PKCE, proxy consent)* | N/A | Required if *(using MCP OAuth or proxy)* | Required if *(using MCP OAuth or proxy)* | Required if *(using MCP OAuth or proxy)* |
| **Token handling** | N/A | Required if *(using bearer tokens or API keys)* | Required if *(using bearer tokens or API keys)* | Required if *(using bearer tokens or API keys; operator evidence for downstream calls)* |
| **Provider custody of credentials** | N/A | N/A | N/A | Required if *(provider holds downstream credentials; operator evidence)* |
| **Tenant isolation** | N/A | N/A | Required if *(multi-tenant)* | Required if *(multi-tenant; operator evidence)* |
| **User and resource authorization (2)** *(Downstream user access, Resource read authorization)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* | Required if *(acting for users or protecting resources)* |
| **Host consent and human approval (4)** *(User consent, Elicitation, URL elicitation, Human approval)* | Required if *(interactive host, elicitation or approval policy)* | Required if *(interactive host, elicitation or approval policy)* | Required if *(interactive host, elicitation or approval policy)* | Required if *(interactive host, elicitation or approval policy)* |
| **Total applicable (of 27)** | **9 always required** (7 required if applicable · 11 N/A) | **11 always required** (13 required if applicable · 3 N/A) | **11 always required** (13 required if applicable · 3 N/A) | **11 always required** (13 required if applicable · 3 N/A) |

**Detailed control descriptions.**

| Mandatory control | Applies to | Pass condition |
|---|---|---|
| Publisher or operator identity | All integrations | Verify who published the artifact or operates the service. Record the reviewed artifact or endpoint in the proposed baseline. |
| Caller access | All integrations | Verify who can discover capabilities and who can invoke operations. Both must match the approved caller policy, including any explicitly permitted anonymous access. For local (stdio) servers, verify which host workspaces or agents can invoke the server and confirm it opens no network listener. For local (Streamable HTTP) servers, require caller authentication rather than anonymous loopback access. |
| Artifact integrity | Local (stdio), local (Streamable HTTP) and internally hosted (executable artifacts under organizational control) | Verify the identity and integrity of the artifact and its resolved executable dependencies using digests or other integrity evidence. |
| Network transport | Internally hosted and externally hosted integrations, and local (Streamable HTTP) services where transport encryption is required (such as shared multi-user hosts or by policy) | Verify the endpoint’s identity, that the server accepts only encrypted connections (HTTPS for HTTP endpoints), and that the client validates the server certificate. On single-user workstations, loopback HTTP may rely on loopback-only binding, origin validation and caller authentication instead of TLS; on shared multi-user hosts, require HTTPS with a user-private key or OS-isolated IPC. |
| Local process launch | Local (stdio) and local (Streamable HTTP) workstation processes | Verify who controls the launch or service configuration, which local account runs the server and which credentials or environment variables it inherits. [Local hardening guide](https://nhimg.org/local-mcp-server-security-guide) |
| Workstation HTTP listener | Local (Streamable HTTP) services intended only for use on the same device | Verify that the local service binds only to the loopback interface (`127.0.0.1` or `::1`) so other network hosts cannot reach it ([MCP transport guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security--endpoint)). On shared multi-user hosts, isolate the listener by user (for example, OS-ACL IPC, a separate network namespace or TLS with a user-private key). |
| HTTP origin validation | Local (Streamable HTTP), internally hosted and externally hosted HTTP servers (Streamable HTTP and legacy HTTP+SSE) | Verify that the server validates the `Origin` header on incoming connections and rejects a present, invalid `Origin` header (with HTTP 403 for Streamable HTTP). |
| HTTP header consistency | Body-processing Streamable HTTP servers using MCP revision 2026-07-28 | Verify that the server rejects a mismatch between a mirrored request header and its corresponding body value with HTTP 400 and the JSON-RPC error `HeaderMismatch`. [MCP server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |
| OAuth discovery destinations | Clients that fetch OAuth discovery metadata (HTTP transports) | Verify that the client restricts metadata and endpoint requests to approved destinations. Check resolved addresses and each redirect against the same network policy. |
| OAuth authorization code protection | Clients using the OAuth authorization code flow (HTTP transports) | Verify that the client uses Proof Key for Code Exchange (PKCE) and selects `S256` when technically capable. Confirm that it stops before authorization if authorization server metadata does not advertise a usable PKCE challenge method. |
| OAuth proxy consent | MCP proxies using a static upstream client ID for multiple or dynamically registered MCP clients (HTTP transports) | Approve one client for a test user. Verify that the proxy requires that user’s separate consent for a second client before redirecting to the upstream authorization server. |
| Access limits | All integrations | Record the execution identity’s permitted system and network access, then test that the intended production configuration enforces those limits, including filesystem access and outbound connections. For externally hosted servers, test the restrictions the client enforces and obtain evidence from the operator for the limits it enforces. |
| Production administration | Internally or externally hosted services | Identify who can deploy or administer the service. Verify that production privileges are restricted and that logs identify who used them. Review internal access records for a service you operate, or obtain evidence from the provider. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide) |
| Provider custody of credentials | Externally hosted services that hold downstream credentials | Obtain evidence of how the provider protects and revokes the credentials it holds. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide) |
| Downstream user access | Integrations acting on behalf of users | Use two test users who can call the same tool but have access to different records. Verify that each can act on permitted objects and that the downstream operation denies access to the other user’s restricted objects. For local deployments, run this test across two user accounts under the intended credential provisioning flow to confirm no shared over-privileged credential is used. |
| Tenant isolation | Internally or externally hosted integrations shared by multiple tenants | For internally hosted integrations, select a test identity from each of two tenants (or workload identities for unattended integrations) and verify that each can access its own records while cross-tenant reads and writes are denied. For externally hosted integrations, obtain provider evidence that tenant data and state are separated, and run the two-tenant test when two authorized test tenants or workspaces are available. [Remote hardening guide](https://nhimg.org/remote-mcp-server-hardening-guide) |
| Resource read authorization | Servers exposing protected MCP resources | Use an authorized and an unauthorized identity to request the same test resource (using separate local user sessions or credentials where the server runs locally). Verify that the authorized identity can read the resource and the unauthorized identity is denied access. Cover applicable URI sources, including templates and links returned by tools. If a client, host or gateway caches reads across identities, repeat the unauthorized request after the authorized read has populated the cache and verify that no private content is returned. |
| Permitted data use | All externally hosted integrations, and local or internally hosted integrations that access or transmit data (including into a cloud-hosted host or model) | Record the applicable data-handling rule and evidence that it permits the intended use and recipients, resolving unclear cases with the data owner before approval. For externally hosted servers, obtain operator or contractual evidence covering data retention, secondary use and sub-processors. |
| Token handling | Servers accepting bearer tokens, API keys or other access credentials (HTTP transports) | Check that the server rejects invalid and expired credentials, and for OAuth or JWT tokens rejects untrusted issuers and wrong audiences. With a valid credential, verify that it rejects operations outside the granted scope. For downstream calls, verify that the server never forwards the inbound MCP credential and uses a separate credential scoped to the API and operation whenever authentication is required; for externally hosted servers, obtain operator evidence for downstream calls you cannot observe. |
| Enforcement of restrictions | All integrations | Test that the intended production policy permits only approved servers and configurations, including confirming that opening an untrusted workspace or project cannot launch or connect an unapproved local or remote server, and enforces each integration restriction, such as denying a write under read-only access. Where the agent reads untrusted content, use representative input to confirm that an out-of-scope action stays blocked and any required human approval still applies. |
| User consent | Hosts invoking tools or sharing user data | Verify that the host obtains explicit user consent covering the tool use and data sharing. Confirm that it blocks calls or disclosures outside that consent. |
| Requests for user input (elicitation) | Integrations with elicitation enabled | Verify that the host identifies the requesting server and lets the user decline or cancel. For forms, check that users can review and edit their replies and that the server never requests secrets such as passwords or API keys. |
| URL elicitation | Integrations with URL mode enabled | Verify that the host shows the full URL, never prefetches it or its metadata and opens it only with explicit consent. Check that the MCP client and model cannot inspect the opened page or the user’s input. For authorization flows, verify that only the user who started the request can complete it. |
| Human approval for sensitive actions | Tool actions that policy requires a person to approve | Verify that the action has no effect while approval is pending or after denial, and proceeds only when an authorized person approves that specific action. |
| Action traceability | All integrations | Using the logging configuration intended for production, the reviewer traces a representative test action from the initiating user or accountable workload owner through the operation requested, authorization decision and outcome. For local (stdio) servers, trace the host or client policy decision and downstream audit log; for externally hosted servers, obtain operator evidence or customer-accessible audit logs for server-side authorization decisions. |
| Resource limits and secure failure | All integrations | For servers exposing tools, verify that calls above the configured invocation rate are throttled or rejected (enforced by the server, host, gateway or runtime container). For other integrations, verify that a configured resource limit stops or rejects excess work. If an operation requires authorization, test that it has no effect when authorization is denied or the check cannot complete. For externally hosted servers, test observable denials directly and obtain operator evidence for fail-closed authorization fault handling and for rate or resource limits where active burst testing is not authorized. |
| Revocation | All integrations | A test confirms that the environment administrator can disable the integration and cut off its access. |

### 2. Scanning techniques and applicability

<a id="scanning-applicability-matrix"></a>

#### Evidence to collect by deployment model

Select evidence by deployment model and connection checks by transport. Use the [mandatory pass conditions](#mandatory-controls-for-production-approval) to evaluate the results.

| Technique | Local (stdio or Streamable HTTP) | Internally hosted (remote) | Externally hosted (remote) |
|---|---|---|---|
| Provenance and identity verification | Required | Required | Required |
| Dependency inventory and vulnerability scanning | Required | Required | If available |
| Static code analysis (SAST) | Required | Required | If available |
| Static malware indicator scanning | Required | Required | If available |
| Secret scanning | Required | Required | If available |
| MCP-specific scanning and capability discovery | Required | Required | Required |
| Client configuration, connection security and caller access | Required for the configured transport | Required for the configured transport | Required for the configured transport |
| Running account and inherited credentials | Required (workstation account) | Required (workload identity and service credentials) | Required for the client or agent. Obtain operator evidence for the server. |
| Untrusted content and cross-tool exposure analysis | Required | Required | Required |
| Indirect prompt injection testing | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth |
| Runtime behavioral analysis | Required | Required | Required for observable behavior |
| Third-party operator security assessment | N/A | As applicable (if run on a managed third-party platform) | Required |
| Update mechanism analysis | Required (launch command, package manager and auto-updates) | Required (deployment pipeline, image tags and dependencies) | Operator evidence and inspection of observable changes |
| Change baseline and runtime enforcement verification | Required | Required | Required |
| Action traceability | Required (host/client policy decision and downstream logs) | Required | Required (operator evidence or provider audit logs for server-side decisions) |

For an externally hosted server, test the behavior you can observe. For controls the operator runs, check that its audit reports, test summaries or documentation cover the service, time period and controls under review.

<a id="1-security-signals-and-verification-methods"></a>

### 3. Security signals and verification methods

#### Identity and authentication

| Signal to collect | Verification method | Automation |
|---|---|---|
| Server identity, URL, domain and operator | Verify publisher affiliation, endpoint identity and TLS where applicable | Partial |
| Authentication mechanism and OAuth metadata | Identify how the server authenticates callers. Where it uses OAuth, compare the discovery metadata with the configuration. | Partial |
| Token audience, issuer and expiration | Use test credentials to confirm that valid tokens work and tokens with the wrong audience, an untrusted issuer or an expired lifetime are rejected | Partial |
| Requested and granted scopes | Compare the scopes requested and granted during authorization with the permissions the use case requires | Partial |
| Credential handling and inherited environment variables | Scan the source and configuration, then inspect which environment variables the process inherits in the sandbox. | Partial |
| Running account and inherited credentials (SSH keys, Git, cloud and package registry credentials) | Identify the running account, its inherited privileges and the credential stores it can reach. Use synthetic credentials to check isolation. | Partial |
| Token passthrough and downstream credentials | Trace outbound credential use on authenticated and anonymous API calls, as applicable | Partial |
| Shared or long-lived credentials | Review configuration and documentation to identify credentials used by multiple workloads or retained for long periods. | Partial |

Investigate any accepted invalid credential, unsafe token handling or token passthrough. Check whether the execution identity can use unrelated credentials or has more privilege than the task needs.

#### Permissions and tool surface

| Signal to collect | Verification method | Automation |
|---|---|---|
| Advertised tools, resources, resource templates and prompts | For each relevant identity and scope set, collect every page of each supported list, including `resources/templates/list`. Record the lists, identities and scopes covered. Tools can return resource links absent from `resources/list`. | Automatable |
| Tool names, descriptions, schemas and annotations | Scan the tool definitions and compare them with the baseline. | Automatable |
| Read, write, delete and administrative capabilities | Classify each operation by its effect, then check the classification against the source and behavior in controlled tests. | Partial |
| Prompt injection and tool poisoning indicators | Use signature checks and AI-assisted analysis to flag suspicious metadata or representative responses for review. | Partial |
| Exposure to untrusted content and indirect prompt injection | Identify who can control retrieved content. Use synthetic content in the intended client or agent to test exposure at the assessed risk level. | Partial |
| Cross-tool attack potential | Review the combined permissions of available tools. Check with representative synthetic inputs that out-of-scope actions stay blocked. | Partial |
| Effective permissions to underlying systems | Inspect the granted permissions and test whether the identity can access systems or actions outside the business need | Partial |
| Filesystem access, network destinations and child processes | Inspect the code and observe which files, network destinations and child processes the server accesses in the sandbox | Partial |
| Telemetry, external data recipients and sensitive data disclosure | Use data-flow analysis, source inspection, controlled network monitoring or available operator documentation as applicable | Partial |
| Hidden functionality and input validation | Inspect the source and use authorized negative tests to check how the server handles unexpected input. | Partial |
| Tool naming collisions | Verify that the client or gateway distinguishes tools with the same name across approved servers | Automatable |

Compare observed behavior with the tool’s description and annotations. Investigate excessive privileges, malicious instructions directed at the model, arbitrary command execution or unsafe tool combinations. Trace unexpected destinations and any disclosure of sensitive data.

#### Provenance and supply chain

| Signal to collect | Verification method | Automation |
|---|---|---|
| Publisher, maintainer and vendor affiliation | Check that the registry and repository identify the publisher named in official vendor documentation | Partial |
| Relationship between repository and distributed artifact | Use available build provenance and attestations to verify that the artifact came from the reviewed repository. | Partial |
| Package version and artifact digest pinning | Compare the version and digest with independently approved values | Automatable |
| Signatures and attestations | Verify the signature, the identity of the trusted signer and the artifact covered by the attestation. | Automatable |
| Direct and transitive dependencies | Generate a software bill of materials and use software composition analysis to inspect the dependency tree. | Automatable |
| Known vulnerabilities and malware | Check the artifact and its dependencies against vulnerability databases, malware signatures and threat intelligence. | Automatable |
| Suspicious code, obfuscation, installation scripts and dynamic downloads | Use static analysis, malware scanning and AI-assisted review to identify code or downloads that need investigation. | Partial |
| Embedded credentials | Scan available source and artifacts for embedded secrets. | Automatable |
| Maintenance, publisher and release history | Review package age, release activity, maintainer and ownership changes, and changes in signing identity where historical evidence is available | Partial |
| Package impersonation and typosquatting | Compare names and publisher namespaces against official vendor and registry information | Partial |
| Externally hosted service security | Review the operator’s documentation and security assessment for coverage of the service under review. | Manual |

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
| <a id="mcp-client-configuration-scanning"></a>Deployed MCP client configuration and configuration drift | Enumerate configured servers and compare endpoints, commands, arguments, environment and overrides with the approved baseline | Automatable |
| Enforcement of approved servers, tools and access restrictions | Test that unauthorized connections, execution and tool calls are blocked at the relevant client, endpoint or gateway | Partial |
| Ability to disable the integration and revoke access | Disable the test integration and verify that its managed access path no longer reaches the target system. If the integration has credentials, revoke them and verify they no longer work | Partial |
| Audit logging and action traceability | Correlate a test request with its authorization and execution records. For unattended actions, use the workload identity to look up its accountable owner. Exclude secrets and unnecessary sensitive payloads. | Partial |
| Third-party operator change notification | Check available operator documentation and agreements for which changes are reported and how notice is delivered | Manual |

Investigate unapproved changes, dependencies that can change at launch, uncontrolled upgrades, unauthorized client settings, bypassable policies, gaps in audit evidence or failed revocation. For an externally hosted server, a capability fingerprint covers only the visible interface. Seek operator evidence for changes to the underlying service.

### 4. Evaluate and record evidence

For every mandatory control and each additional control selected for assessment, compare the observed result with the pass condition. Assign a [control status](#step-4-approve) and explain each N/A.

| Field | Illustrative artifact integrity record |
|---|---|
| Domain / control | Provenance / artifact integrity |
| Signal | SHA-256 digest of executable artifact |
| Verification method | Calculate the executable’s SHA-256 digest and compare it with the independently approved digest. |
| Expected result | The calculated digest matches the approved digest. |
| Observed result | The two digests matched. |
| Status | PASS |
| Evidence | Artifact verification report containing the calculated and approved digests. |
| Assessment context | On 29 Nov 2026, reviewer A checked one example-server v1.2 executable with test verifier v1.0 in SHA-256 mode. |

Limit each conclusion to what the check examined. A clean scan establishes only that the scanner found nothing in scope. Validate heuristic and AI-generated findings before relying on them.

Keep the supporting evidence with the decision, protect sensitive information and exclude raw credentials from reports. When the integration is reassessed, keep the updated evidence with the new decision.

---

## Supporting documentation

Keep the workflow, intake form, assessment checklist and catalogue linked so reviewers can trace an approved deployment back to its request and evidence.

| Component | Purpose | Audience |
|---|---|---|
| MCP Governance and Assessment Process | Summarize the [five steps](#process-overview), owners and decisions in one to two pages. | Everyone |
| MCP Request Form | Collect the [seven intake fields](#step-1-request). Aim for a form the requester can complete in five minutes. | Requesters |
| MCP Security Assessment Checklist | Keep the selected controls, verification methods, scan results and [evidence records](#4-evaluate-and-record-evidence) together with the approval decision. | Security assessors and environment administrators |
| Approved MCP Catalogue | Maintain a searchable register of approved servers, their configurations, restrictions and owners. Update it when the [environment administrator enables or suspends access](#step-5-enable-and-monitor). | Everyone |
