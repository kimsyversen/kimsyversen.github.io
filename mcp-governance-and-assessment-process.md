# MCP Governance and Assessment Process

**Purpose:** Ensure MCP servers are security assessed, approved and securely configured before use within the organization.

**Scope:** All local, internally hosted and externally hosted MCP servers.

## Process overview

| Step | Activity | Responsible | Outcome |
|---|---|---|---|
| 1 | Request | Requester | Completed intake request |
| 2 | Classify | Platform team | Deployment model and risk level |
| 3 | Assess | Security team | Completed security assessment |
| 4 | Approve | Designated approver | Documented approval decision |
| 5 | Enable and monitor | Platform team | Securely configured and monitored integration |

<a id="step-1-request"></a>

## Step 1 - Request

Describe the work the team needs to do, the access it needs and who owns the request. The security team handles technical verification during assessment.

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

Record where the server runs and who operates it.

| Type | Description |
|---|---|
| Local | Executed on the user's device |
| Internally hosted | Operated by the organization on shared infrastructure, including its own deployments on cloud services |
| Externally hosted | Operated remotely by a third party |

<a id="risk-level"></a>

### Proposed risk levels

Check what the execution identity and tools can read or change, including access through inherited credentials and other tools. Assign the highest risk level that applies to that access.

| Risk | Criteria |
|---|---|
| Low | Public data or no data access, with read-only access where applicable and restricted execution |
| Medium | Non-sensitive internal data or limited write access, with restricted execution |
| High | Sensitive data, privileged access, broad write access, destructive operations or unrestricted execution |

For example, a server with restricted execution and access limited to reading and creating issues in a non-sensitive internal repository is medium risk. If it can also read sensitive data, classify it as high risk.

If access is unclear, plan the assessment at the highest plausible level. The security team confirms the level during assessment. If it still lacks enough evidence, keep the request pending and access disabled until the team resolves the uncertainty.

**Outcome:** Deployment model and risk classification.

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

Every applicable [mandatory control](#mandatory-controls-for-production-approval) must pass before production approval, including approval with restrictions. Choose the decision that matches the evidence and the safeguards in place.

| Decision | Meaning |
|---|---|
| Approved | Production requirements are met without additional restrictions. |
| Approved with restrictions | Production requirements are met with additional safeguards that have been tested and can be enforced. |
| Rejected | The risk is unacceptable, or an applicable mandatory control has failed or lacks sufficient evidence. |

Review the evidence behind each control result. If a control is marked N/A, check the reason it does not apply.

| Control result | Meaning |
|---|---|
| PASS | Evidence shows the requirement is met. |
| FAIL | The requirement is unmet. |
| UNKNOWN | Evidence is insufficient. |
| N/A | The control does not apply. Record why. |

<a id="approval-authority"></a>

### Proposed approval authority

Route the decision to the approvers for the assessed risk level.

| Risk level | Approver |
|---|---|
| Low | Platform team |
| Medium | Security team |
| High | Security team and relevant system or data owner, with escalation where required |

When the approvers reach a decision, record it with the date, their names and their rationale. For an approval, include the approved baseline and any restrictions.

**Outcome:** A documented approval decision with any conditions.

<a id="step-5-enable-and-monitor"></a>

## Step 5 - Enable and monitor

### Release checks

Compare the deployed configuration and restrictions with the approval record. If approval is missing or a release check fails, keep access disabled. Send any deviation for reassessment and approval.

Before release, record which events to monitor, who reviews them and when to investigate or escalate. Send a representative test event through the normal channel and confirm the reviewer receives it. Once all release checks pass, register or update the integration in the approved MCP catalogue, enable access and mark it active.

### Monitoring and reassessment

Monitor [configuration drift](#mcp-client-configuration-scanning), notices from the publisher or operator, and new security risks. Reassess material changes in any of these areas.

- The software version or artifact, server operator or hosting environment.
- Client configuration, authentication, accessible credentials, permissions or enforcement controls.
- The intended use, data access, content sources, server instructions, approved prompt wording, available tools or agent capabilities.
- Known security risks.

### When to reassess, suspend or disable access

| Trigger | Response |
|---|---|
| Planned material change | Revisit [classification](#step-2-classify) if deployment or risk has changed. Repeat the affected checks and obtain [a new approval decision](#step-4-approve) before enabling the change. |
| Unexpected change that invalidates a mandatory control or approval condition | Suspend affected access and update the catalogue. Revisit classification if needed, repeat the affected checks and restore access only after a new approval and successful release checks. |
| Approval revoked | The designated approver may revoke approval at any time. The approver records the decision and reason. The platform team disables the integration, removes its access and updates the catalogue. |

**Outcome:** A securely configured and continuously governed MCP integration.

---

<a id="enterprise-controls-that-put-the-principles-into-practice"></a>

## How to govern MCP servers

### Governing principles

| Principle | Requirement |
|---|---|
| **Default deny** | Allow only approved servers for organizational use. Permit pre-approval execution or connection only for [isolated, authorized assessment](#1-assessment-execution). |
| **Automation first** | Automate security verification wherever possible. |
| **Risk-based** | Assessment effort must be proportional to risk. |
| **Least privilege** | Only necessary permissions and capabilities are permitted. |
| **Verifiable trust** | Approval must be supported by evidence and bound to an identified artifact or remote integration. |
| **Continuous assurance** | Material changes require reassessment, and trust must be revocable. |

### Recommended controls

Apply existing third-party software controls to MCP server packages, and review what the model can do with the tools it can call together.

| Control | Recommendation |
|---|---|
| Package governance | Use approved publishers and packages. Reuse package review evidence only after verifying that the client launches the reviewed executable with the reviewed dependency tree. Configure the client to run the installed binary directly. An `npx` launch can install a missing package in its cache. |
| Software distribution | Configure deployments to install approved MCP server packages and dependencies only from a controlled internal registry. |
| Version pinning and dependency locking | Pin MCP server packages to exact, approved versions. Install from a reviewed lockfile that fixes direct and transitive dependency versions. This reduces the risk that a compromised release is picked up automatically through a version range. |
| Supply chain security | Verify package provenance and scan the server software and its direct and transitive dependencies for known vulnerabilities and malware. Scan server instructions, tool descriptions and prompts for signs of prompt injection. Manually review them before approval, investigate scanner findings and check that sensitive tools behave as described. |
| Execution isolation | Run local servers in a restricted container, sandbox or VM. Without isolation, package code can read local credentials available to its process. |
| Network security | Deny outbound connections by default and allow only the destinations and ports the MCP server needs for its approved use. |
| Identity | Give each server a dedicated, least-privileged workload identity and prevent it from inheriting unrelated credentials. For actions on behalf of a user, enforce that user’s permissions on the downstream operation and resource. |
| Tool approval and permissions | Approve servers and tools, and [review their combined permissions](#permissions-and-tool-surface). A malicious tool description can steer the model into misusing another server's tool. |
| Change management | Compare deployed versions, configuration, server instructions and tool definitions with the approved baseline, and reassess and reapprove material changes before enabling them. |

## Security assessment methodology

Adapt the proposed risk tiers, approval authorities and evidence requirements to the organization's governance. The four-domain structure is adapted from the [NHI MCP Server Trust Assessment Guide](https://nhimg.org/mcp-server-trust-assessment-guide), with endpoint and agent-context guidance from [Backslash Security](https://www.backslash.security/learning/how-to-evaluate-an-mcp-server-s-risk-before-employees-install-it).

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

6. **Document the proposed approval baseline.** Record the artifact and dependency identities, client and endpoint settings, permissions, server instructions, capability fingerprints and runtime restrictions you tested. Include relevant environment settings and credential references without recording secret values. If the baseline is approved, the platform team uses it to check the deployment [before enabling access](#step-5-enable-and-monitor).

7. **Send the assessment to the approver.** For each selected control, [record the result and supporting evidence](#4-evaluate-and-record-evidence). Send the proposed baseline with your recommendation, identifying unresolved controls and any safeguards needed for approval.

#### Mandatory controls for production approval

For each applicable control, compare the observed result with the pass condition and record the evidence. If the security team adds a mandatory control, define when it applies and what evidence will count as a pass before testing.

| Mandatory control | Applies to | Pass condition |
|---|---|---|
| Server identity and connection security | All integrations | **All integrations.** Verify the publisher or operator and record the reviewed artifact or endpoint in the proposed baseline. Check who can discover capabilities and who can invoke operations. Both must match the approved caller policy, including any explicit approval for anonymous access.<br>**Executable artifacts under organizational control.** Verify the identity and integrity of the artifact and its resolved executable dependencies using digests or other integrity evidence.<br>**Network connections.** Verify endpoint identity and encrypted transport.<br>**Local processes.** Verify who controls the launch configuration, which account runs the server and which credentials it inherits. |
| HTTP origin validation | Servers using Streamable HTTP | Verify that the server returns HTTP 403 when a request includes an invalid `Origin` header. |
| OAuth discovery destinations | Clients that fetch OAuth discovery metadata | Verify that the client restricts metadata and endpoint requests to approved destinations. Check resolved addresses and each redirect against the same network policy. |
| OAuth authorization code protection | Clients using the OAuth authorization code flow | Verify that the client uses Proof Key for Code Exchange (PKCE) and selects `S256` when technically capable. Confirm that it stops before authorization if authorization server metadata does not advertise a usable PKCE challenge method. |
| OAuth proxy consent | MCP proxies using a static upstream client ID for dynamically registered MCP clients | Approve one client for a test user. Verify that the proxy requires that user’s separate consent for a second client before redirecting to the upstream authorization server. |
| Access limits | All integrations | Record the execution identity’s permitted system and network access, then test that the intended production configuration enforces those limits, including filesystem access and outbound connections. For externally hosted servers, test the restrictions the client enforces and obtain evidence from the operator for the limits it enforces. |
| Downstream user and tenant access | Integrations acting on behalf of users | Use two test users who can call the same tool but have access to different records. Verify that each can act on permitted objects and that the downstream operation denies access to the other user’s restricted objects. Include a cross-tenant case where tenants share the integration. |
| Resource read authorization | Servers exposing protected MCP resources | Use an authorized and an unauthorized identity to request the same test resource. Verify that the authorized identity can read the resource and the unauthorized identity is denied access. Cover applicable URI sources, including templates and links returned by tools. If the production client or gateway caches reads, repeat the unauthorized request after the authorized read has populated the cache. Verify that the cache returns no private content to the unauthorized identity. |
| Permitted data use | Integrations that access or transmit data | Record the applicable data-handling rule and evidence that it permits the intended use and recipients. Resolve unclear cases with the data owner before approval. |
| Token handling | Servers accepting MCP OAuth access tokens | Check that the server rejects invalid tokens, including expired tokens and those issued by an untrusted issuer or for another audience. With a valid token, verify that it rejects operations outside the token’s scope. For downstream calls, verify that the server never forwards the inbound MCP token and uses a separate credential scoped to the API and operation whenever authentication is required. |
| Enforcement of restrictions | All integrations | Test that the intended production policy permits only approved servers and configurations, and enforces each integration restriction, such as denying a write under read-only access. Where the agent reads untrusted content, use representative input to confirm that an out-of-scope action stays blocked and any required human approval still applies. |
| User consent | Hosts invoking tools or sharing user data | Verify that the host obtains explicit user consent covering the tool use and data sharing. Confirm that it blocks calls or disclosures outside that consent. |
| Requests for user input (elicitation) | Integrations with elicitation enabled | Verify that the host identifies the requesting server and lets the user decline or cancel. For forms, check that users can review and edit their replies and that the server never requests secrets such as passwords or API keys. |
| URL elicitation | Integrations with URL mode enabled | Verify that the host shows the full URL, never prefetches it or its metadata and opens it only with explicit consent. Check that the MCP client and model cannot inspect the opened page or the user’s input. For authorization flows, verify that only the user who started the request can complete it. |
| Human approval for sensitive actions | Tool actions that policy requires a person to approve | Verify that the action has no effect while approval is pending or after denial, and proceeds only when an authorized person approves that specific action. |
| Action traceability | All integrations | Using the logging configuration intended for production, the reviewer traces a representative test action from the initiating user or accountable workload owner through the operation requested, authorization decision and outcome. |
| Resource limits and secure failure | All integrations | For servers exposing tools, verify that calls above the configured invocation rate are throttled or rejected. For other integrations, verify that a configured resource limit stops or rejects excess work. If an operation requires authorization, test that it has no effect when authorization is denied or the check cannot complete. |
| Revocation | All integrations | A test confirms that the platform team can disable the integration and cut off its access. |

### 2. Scanning techniques and applicability

<a id="scanning-applicability-matrix"></a>

#### Evidence to collect by deployment model

Use the table to select the evidence to collect. Use the [mandatory controls](#mandatory-controls-for-production-approval) to decide whether the integration passes.

- **Required** means collect evidence for this area.
- **As applicable** means perform the check when the feature or control is in scope.
- **If available** means use any available source, artifact or other relevant material.
- **Risk-based** means choose the depth of testing based on exposure, effective privileges and potential impact. Record the rationale.

| Technique | Local or internally hosted | Externally hosted |
|---|---|---|
| Provenance and identity verification | Required | Required |
| Dependency inventory and vulnerability scanning | Required | If available |
| Static code analysis (SAST) | Required | If available |
| Static malware indicator scanning | Required | If available |
| Secret scanning | Required | If available |
| MCP-specific scanning and capability discovery | Required | Required |
| Client configuration, connection security and caller access | Required for the configured transport | Required for the configured transport |
| Ambient credential and execution identity analysis | Required | Required for client/agent; operator evidence for server |
| Untrusted content and cross-tool exposure analysis | Required | Required |
| Indirect prompt injection testing | Required for untrusted input, with risk-based depth | Required for untrusted input, with risk-based depth |
| Runtime behavioral analysis | Required | Required for observable behavior |
| Third-party operator security assessment | As applicable | Required |
| Update mechanism analysis | Required | Operator evidence and inspection of observable changes |
| Change baseline and runtime enforcement verification | Required | Required |
| Action traceability | Required | Required |

For externally hosted servers, check whether available audit reports, security test summaries or operator documentation cover the service, period and controls under review. External tests can verify only observable behavior.

If evidence is missing for an applicable control, record UNKNOWN and assess alternative evidence or enforceable safeguards. Use N/A only when the control does not apply, and record why.

<a id="1-security-signals-and-verification-methods"></a>

### 3. Security signals and verification methods

Collect the applicable signals in each of the four assessment domains. Use deterministic tests where possible, heuristic scanning to identify suspicious behavior, and manual review where technical evidence is insufficient.

Automation: **Automatable** means machine-checkable; **Partial** means automated evidence still needs human review; **Manual** means document or judgment review.

#### Identity and authentication

| Signal to collect | Verification method | Automation |
|---|---|---|
| Server identity, URL, domain and operator | Verify publisher affiliation, endpoint identity and TLS where applicable | Partial |
| Authentication mechanism and OAuth metadata | Protocol discovery, configuration review and metadata validation | Partial |
| Token audience, issuer and expiration | Use test credentials to confirm that valid tokens work and tokens with the wrong audience, an untrusted issuer or an expired lifetime are rejected | Partial |
| Requested and granted scopes | Compare the scopes requested and granted during authorization with the permissions the use case requires | Partial |
| Credential handling and inherited environment variables | Source-code and configuration scanning; sandbox inspection | Partial |
| Effective execution identity and ambient credentials (SSH keys, Git, cloud and package registry credentials) | Inspect process identity, inherited privileges and accessible credential stores; test isolation using synthetic credentials | Partial |
| Token passthrough and downstream credentials | Trace outbound credential use on authenticated and anonymous API calls, as applicable | Partial |
| Shared or long-lived credentials | Configuration and documentation review | Partial |

**Investigate:** Invalid credentials being accepted, insecure token handling, token passthrough, unnecessarily privileged credentials and access to unrelated credentials.

#### Permissions and tool surface

| Signal to collect | Verification method | Automation |
|---|---|---|
| Advertised tools, resources, resource templates and prompts | For each relevant identity and scope set, collect every page of each supported list, including `resources/templates/list`. Record the lists, identities and scopes covered. Tools can return resource links absent from `resources/list`. | Automatable |
| Tool names, descriptions, schemas and annotations | MCP-specific scanning and baseline comparison | Automatable |
| Read, write, delete and administrative capabilities | Semantic classification, source analysis and controlled testing | Partial |
| Prompt injection and tool poisoning indicators | Signature-based and AI-assisted analysis of metadata and representative responses | Partial |
| Exposure to untrusted content and indirect prompt injection | Identify who can control retrieved content; perform risk-based adversarial tests with synthetic content in the intended client or agent | Partial |
| Cross-tool attack potential | Review the combined permissions of available tools. Check with representative synthetic inputs that out-of-scope actions stay blocked. | Partial |
| Effective permissions to underlying systems | Inspect the granted permissions and test whether the identity can access systems or actions outside the business need | Partial |
| Filesystem access, network destinations and child processes | Inspect the code and observe which files, network destinations and child processes the server accesses in the sandbox | Partial |
| Telemetry, external data recipients and sensitive data disclosure | Use data-flow analysis, source inspection, controlled network monitoring or available operator documentation as applicable | Partial |
| Hidden functionality and input validation | Source analysis and authorized negative testing | Partial |
| Tool naming collisions | Verify that the client or gateway distinguishes tools with the same name across approved servers | Automatable |

**Investigate:** Excessive privileges, model-directed malicious instructions, arbitrary command execution, unexpected data destinations, disclosure of sensitive data, unsafe combinations of tools and discrepancies between declared and observed behavior. Tool annotations are not proof of actual behavior.

#### Provenance and supply chain

| Signal to collect | Verification method | Automation |
|---|---|---|
| Publisher, maintainer and vendor affiliation | Check that the registry and repository identify the publisher named in official vendor documentation | Partial |
| Relationship between repository and distributed artifact | Build provenance and attestation verification where available | Partial |
| Package version and artifact digest pinning | Compare the version and digest with independently approved values | Automatable |
| Signatures and attestations | Verify signatures, trusted signer identity and artifact binding | Automatable |
| Direct and transitive dependencies | SBOM generation and software composition analysis (SCA) | Automatable |
| Known vulnerabilities and malware | Vulnerability databases, malware signatures and threat intelligence | Automatable |
| Suspicious code, obfuscation, installation scripts and dynamic downloads | Static code analysis, malware scanning and AI-assisted review | Partial |
| Embedded credentials | Secret scanning | Automatable |
| Maintenance, publisher and release history | Review package age, release activity, maintainer and ownership changes, and changes in signing identity where historical evidence is available | Partial |
| Package impersonation and typosquatting | Compare names and publisher namespaces against official vendor and registry information | Partial |
| Externally hosted service security | Operator documentation and security assessment | Manual |

**Investigate:** Unverified publishers, impersonation, compromised packages, exploitable vulnerabilities, unexplained obfuscation and unverified executable dependencies. Provenance does not prove that software is safe. Package age, popularity and ownership changes are risk signals, not proof of compromise or trustworthiness.

#### Change control

| Signal to collect | Verification method | Automation |
|---|---|---|
| Approved artifact and resolved dependency identities | Digest and dependency integrity verification | Automatable |
| Approved endpoint, transport and authentication configuration | Configuration and protocol inspection | Partial |
| Server instructions and definitions of tools, resources, resource templates and prompts | Compare canonicalized definitions and the full server instructions with the approved baseline. Flag additions, removals and edits. | Automatable |
| Prompt wording used for approval | When approval depends on prompt wording, record the messages returned by `prompts/get` for representative fixed inputs. Repeat with the same inputs during change monitoring and review changes to the approved wording. | Partial |
| Changes to code, dependencies and permissions | Differential scanning and configuration comparison | Automatable |
| Update mechanisms, floating versions/tags and runtime code downloads | Inspect startup commands, package configuration and source code; monitor controlled execution | Partial |
| <a id="mcp-client-configuration-scanning"></a>Deployed MCP client configuration and configuration drift | Enumerate configured servers and compare endpoints, commands, arguments, environment and overrides with the approved baseline | Automatable |
| Enforcement of approved servers, tools and access restrictions | Test that unauthorized connections, execution and tool calls are blocked at the relevant client, endpoint or gateway | Partial |
| Ability to disable the integration and revoke access | Disable the test integration and verify that its managed access path no longer reaches the target system. If the integration has credentials, revoke them and verify they no longer work | Partial |
| Audit logging and action traceability | Correlate a test request with its authorization and execution records. For unattended actions, use the workload identity to look up its accountable owner. Exclude secrets and unnecessary sensitive payloads. | Partial |
| Third-party operator change notification | Check available operator documentation and agreements for which changes are reported and how notice is delivered | Manual |

**Investigate:** Unapproved changes, mutable execution dependencies, uncontrolled upgrades, unauthorized client configurations, bypassable policies, missing audit evidence and inability to revoke access. Remote capability fingerprints detect observable interface changes, not changes to hidden backend behavior.

### 4. Evaluate and record evidence

Record a result for every mandatory control and each additional control selected for assessment, including a reason for each N/A. Use these fields for the controls that apply.

| Field | Example |
|---|---|
| Domain / control | Provenance / artifact integrity |
| Signal | SHA-256 digest of executable artifact |
| Verification method | Compare with independently established pinned digest |
| Expected result | Digests match |
| Observed result | Digests match (illustrative) |
| Status | PASS |
| Evidence | Artifact verification report |
| Assessment context | Date, assessor, target identity, scanner version, configuration and test scope |

Use the [control results defined in Step 4](#step-4-approve). A clean scan means no findings were detected within its scope; it does not independently prove the absence of vulnerabilities or malicious behavior. Heuristic or AI-generated findings require appropriate validation before a decision. Failed or unknown mandatory controls block production approval as defined in Step 4.

Retain evidence with the approval record. Protect sensitive information and exclude raw credentials from stored reports. After a reassessment, retain the updated evidence with the new decision.

---

## Supporting documentation

Maintain four components initially:

| Component | Purpose | Audience |
|---|---|---|
| MCP Governance and Assessment Process | The five-step process above (target: 1–2 pages) | Everyone |
| MCP Request Form | The seven questions the requester must answer (target: 5 minutes) | Requesters |
| MCP Security Assessment Checklist | Detailed security controls, verification methods, automated scan results, evidence and approval decision | Security and platform teams |
| Approved MCP Catalogue | Searchable register of approved servers, configurations, restrictions and owners | Everyone |
