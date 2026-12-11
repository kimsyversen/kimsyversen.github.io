"""Data for the STRIDE and DREAD threat model of mcp-governance-microsoft-interactive.html.

Every threat is interpretation by AI. Scores are AI estimates, and no attack was run in a tenant.
Some threats also match a public record (a CVE, a vendor advisory or a researcher demo). Those are listed in
OBSERVED with a link and an evidence level; the match is AI judgement, the record itself is not.
Page ids (ctrl-*, gap-*) must exist on the interactive page; build-mcp-stride.py checks that.
"""

STRIDE = {
    "S": "Spoofing",
    "T": "Tampering",
    "R": "Repudiation",
    "I": "Information disclosure",
    "D": "Denial of service",
    "E": "Elevation of privilege",
}

# kind: ext = external entity, proc = process, store = data store, flow = data flow, in element order
ELEMENTS = {
    "EE1": ("ext", "Developer using VS Code or GitHub Copilot"),
    "EE2": ("ext", "Microsoft 365 Copilot user"),
    "EE3": ("ext", "Requester and approver (Git pull request, admin center)"),
    "EE4": ("ext", "Unapproved or malicious MCP server"),
    "P1": ("proc", "Sync pipeline"),
    "P2": ("proc", "Managed client on Windows device"),
    "P3": ("proc", "Cloud agents (Microsoft 365 Copilot, Foundry, Copilot Studio)"),
    "P4": ("proc", "Gateway (API Management or AI Gateway)"),
    "P5": ("proc", "Company MCP server"),
    "P6": ("proc", "Runtime threat detection (Defender or preview external provider)"),
    "DS1": ("store", "Approved list in Git"),
    "DS2": ("store", "Policy targets (GitHub, Foundry, Power Platform, M365 admin center)"),
    "DS3": ("store", "Logs and Purview audit"),
    "F1": ("flow", "Policy sync: validated adapters and manual target changes"),
    "F2": ("flow", "Tool call: client or agent to gateway"),
    "F3": ("flow", "Gateway to company MCP server"),
    "F4": ("flow", "Tool response: backend via gateway to caller"),
    "F5": ("flow", "Bypass call: direct to backend or to an unapproved server"),
}

APPLIES = {
    "ext": "SR",
    "proc": "STRIDE",
    "store": "TRID",
    "flow": "TID",
}

# Short code -> SC-500 skill text, as published on the Microsoft Learn study guide (page last updated 2026-05-13, read 2026-11-12).
SC500 = {
    "CA": "1.1 Implement conditional access policies",
    "PIM": "1.1 Implement and configure Privileged Identity Management (PIM)",
    "MI": "1.1 Implement and configure managed identities for Azure resources",
    "APPID": "1.1 Implement and configure identity for applications, including enterprise applications and app registrations",
    "OAUTH": "1.1 Manage OAuth permission grants and consent settings",
    "KVACC": "1.2 Configure access to Key Vault",
    "KVSCAN": "1.2 Scan for secrets by using Defender Cloud Security Posture Management (Defender CSPM)",
    "IAC": "1.3 Implement and configure security controls by using infrastructure as code",
    "RBAC": "1.3 Evaluate and remediate overprivileged access assignments by using Azure role-based access control (RBAC)",
    "POLICY": "1.3 Implement and configure security controls by using Azure Policy",
    "PE": "2.3 Configure Azure private endpoints to secure access to Azure platform as a service (PaaS) resources",
    "FW": "2.3 Implement and configure Azure Firewall",
    "NSG": "2.3 Implement and manage network security groups (NSGs) and application security groups (ASGs)",
    "ENTRAPA": "2.3 Implement and configure Microsoft Entra Private Access",
    "AGENTCA": "3.1 Implement conditional access for Microsoft Entra Agent ID",
    "AGENTBLAST": "3.1 Analyze blast radius for security risks related to Entra Agent ID by using Defender XDR",
    "AGENTACC": "3.1 Manage Entra Agent ID access",
    "AIGW": "3.1 Configure and deploy AI Gateway in Azure API Management for Microsoft Foundry",
    "GUARD": "3.1 Configure guardrails for agent security in Foundry",
    "RTP": "3.1 Enable and configure real-time protection for Microsoft Copilot Studio agents",
    "DSPM": "3.1 Identify risks related to Microsoft Copilot and AI apps by using Microsoft Purview Data Security Posture Management (DSPM)",
    "AIDASH": "3.1 Monitor AI security by using the Data and AI security dashboard in Defender for Cloud",
    "M365AGENTS": "3.1 Manage agents in Microsoft 365 admin center",
    "SHAREPOINT": "3.1 Identify overexposure of data in SharePoint",
    "FUNC": "3.3 Implement and configure security controls for Azure Functions, including authentication and network access",
    "APIM": "3.3 Implement security policies for back-end API protection by using API Management",
    "WAF": "3.3 Implement and configure Azure Web Application Firewall",
    "SENCONN": "4.2 Configure and use Microsoft data connectors for Azure resources",
    "SENRET": "4.2 Implement data retention in Microsoft Sentinel data stores",
    "SENAUTO": "4.2 Implement automation rules and playbooks in Microsoft Sentinel",
    "PURVAUDIT": "4.2 Query Microsoft Purview Audit in Defender XDR",
    "CSPM": "4.1 Identify security risks by using Defender CSPM",
}

# Used by threats whose control is a GitHub, VS Code, Intune or Power Platform setting that SC-500 does not list.
OUTSIDE = "outside"

# (element, category, threat, page control ids, SC-500 codes, (D, R, E, A, Di), basis)
# basis: V-number of a quoted claim in the page's fact check, "gap-..." id, or "interpretation by AI"
THREATS = [
    # External entities
    ("EE1", "S", "A stolen developer sign-in token is used to call the gateway as that developer.",
     ["ctrl-identity", "ctrl-gateway"], ["CA"], (7, 5, 5, 4, 5), "interpretation by AI. Token exposure on the tool-call flow is I12."),
    ("EE1", "R", "A developer denies adding an unapproved server to their user configuration file, and no retained configuration history or endpoint record attributes the change to that developer.",
     ["ctrl-logging", "ctrl-client", "ctrl-inventory"], [OUTSIDE, "SENCONN"], (4, 6, 4, 3, 5), "Defender discovery can show an MCP server configuration on an onboarded device (V356; GA on Windows and macOS, preview for macOS VS Code extension entries and in WSL, V361, V360, V362) but is not a complete inventory (V357); no quoted source says it records who added the server. Missing attribution is interpretation by AI."),
    ("EE2", "S", "An attacker able to send through an allowed source impersonates a Copilot user when the gateway checks only the source IP and does not authenticate the user or tenant.",
     ["ctrl-m365-network", "ctrl-identity", "ctrl-gateway"], ["CA", "APIM"], (6, 5, 4, 5, 5), "V170 V174; attacker access to an allowed source is a precondition, not a documented cross-tenant bypass. ctrl-gateway requires authenticating and authorizing each caller."),
    ("EE2", "R", "A user denies authorizing a write action, and retained records cannot link the action to that user's one-time or saved tool approval.",
     ["ctrl-g-write-approval", "ctrl-logging"], ["PURVAUDIT", "DSPM"], (4, 6, 3, 4, 5), "V164 V227: initial approval can be retained for a conversation or tool. V165: admins can audit federated connector activity in Microsoft Purview. Missing approval-scope and action correlation is interpretation by AI, not a claim about product storage. Capturing the authenticated user in the agent run record is R7."),
    ("EE3", "S", "An attacker with a stolen approver or admin account approves a server in Git or in the admin center.",
     ["ctrl-inventory", "ctrl-m365"], ["PIM", "CA"], (8, 3, 4, 7, 4), "interpretation by AI. A manual target edit that bypasses Git review is T9; skipping branch protection is T8."),
    ("EE3", "R", "An admin denies a manual connector-access change, and no retained admin audit record or change request can attribute it to the admin.",
     ["ctrl-m365", "gap-m365-by-hand"], ["PURVAUDIT", "M365AGENTS"], (5, 7, 3, 4, 7), "V171 requires manual administration; missing attribution is interpretation by AI, not implied by absence from Git"),
    ("EE4", "S", "An attacker controls a subdomain or path actually covered by a broad allowlist wildcard and presents its server as approved.",
     ["ctrl-client", "ctrl-inventory"], [OUTSIDE], (7, 4, 5, 5, 4), "V17 supports wildcards; attacker control of a matching endpoint is interpretation by AI. A look-alike domain alone need not match"),
    ("EE4", "R", "An unapproved server operator denies receiving company data, and no company-side request record or independently retained receipt can establish the transfer.",
     ["ctrl-logging"], ["SENCONN", "FW"], (4, 8, 3, 3, 6), "interpretation by AI"),

    # P1 Sync pipeline
    ("P1", "S", "An attacker uses a leaked pipeline credential to write a list to a policy target.",
     ["ctrl-pipeline"], ["MI", "KVACC"], (8, 4, 4, 7, 4), "interpretation by AI. A shared deployment credential that a compromised runner uses to administer targets beyond its intended scope is E1."),
    ("P1", "T", "An attacker gets unreviewed pipeline code merged or executed with deployment credentials and changes the approved-server policy at every target that identity can write.",
     ["ctrl-inventory", "ctrl-pipeline"], ["IAC"], (9, 4, 4, 8, 4), "interpretation by AI. Reaching targets beyond a runner's intended scope through a shared credential is E1."),
    ("P1", "R", "An operator disputes whether a policy change came from a reviewed commit, and the pipeline retains no run record linking the target write to that commit.",
     ["ctrl-pipeline"], ["IAC", "SENAUTO"], (4, 6, 3, 4, 5), "interpretation by AI. ctrl-pipeline requires recording the reviewed commit and target result; a pipeline that skips or discards that record cannot link a target write to its commit."),
    ("P1", "I", "Pipeline run logs print target credentials that are then read by someone without permission to use those credentials.",
     ["ctrl-pipeline"], ["KVSCAN", "KVACC"], (6, 4, 4, 5, 4), "interpretation by AI"),
    ("P1", "D", "An attacker disables the sync runner or its credentials, interrupting automated policy updates and delaying onboarding that depends on them.",
     ["ctrl-pipeline"], ["SENAUTO"], (5, 6, 3, 6, 5), "interpretation by AI; V90 describes a propagation delay, not denial of service. Delivery failure on the sync flow is D10."),
    ("P1", "E", "An attacker compromises a runner intended for one target and uses a shared deployment credential to administer other targets beyond that runner's intended scope.",
     ["ctrl-pipeline"], ["RBAC", "MI"], (8, 4, 4, 7, 3), "interpretation by AI. ctrl-pipeline requires separate least-privilege credentials; a deployment credential shared across targets lets one compromised runner administer the others. Unreviewed pipeline code that changes policy is T1; a leaked credential used outside the pipeline is S5."),

    # P2 Managed client
    ("P2", "S", "An attacker who can replace an executable or alter command resolution supplies a malicious binary under the exact command and arguments allowed for a local stdio server.",
     ["ctrl-stdio"], [OUTSIDE], (6, 4, 4, 3, 4), "V18 matches command and arguments, not binary integrity; writable executable or search path is interpretation by AI. A backdoored package version fetched by the allowed command is T3."),
    ("P2", "T", "An attacker with repository write access alters a trusted MCP configuration or custom agent profile to select a malicious server, and the client does not require a fresh review.",
     ["ctrl-client"], [OUTSIDE], (6, 5, 5, 6, 5), "V20 excludes custom agent profiles from the managed allow and deny lists. No design control requires re-review of a changed repository MCP configuration or custom agent profile. Trusted-config replacement is illustrated by Cursor, not proven for GitHub or VS Code; interpretation by AI. Other repository content or MCP output that bypasses the client's command approval check is E2. V20 applies the managed lists to repository settings, and V19 blocks any server that matches no entry, so on a client with the managed allowlist a changed repository MCP configuration can select only an allowlisted or wildcard-matched server (S4). V22 says coverage varies between environments; that some lack the allowlist, and so are not limited, is interpretation by AI. Servers from other sources can prompt again after configuration changes (V158); that repository MCP files rely on Workspace Trust instead, so ctrl-g-server-trust-prompt does not cover this, is interpretation by AI."),
    ("P2", "T", "A package publisher adds a backdoor to a previously trusted local MCP package, and a user or an unpinned launcher installs the malicious version.",
     ["ctrl-stdio", "ctrl-inventory"], [OUTSIDE], (7, 6, 5, 5, 4), "interpretation by AI. An executable or search path swapped on the device is S6. ctrl-inventory and ctrl-stdio require pinned, integrity-verified local packages; an unpinned launcher skips that check."),
    ("P2", "R", "A user denies launching a local MCP process, and retained endpoint, process and configuration records cannot attribute the launch to that user.",
     ["ctrl-logging", "ctrl-g-defender-for-endpoint-runtime-protection", "ctrl-inventory"], [OUTSIDE, "SENCONN"], (4, 6, 3, 4, 4), "V146 describes endpoint runtime protection. Microsoft announced it as generally available on Windows (V244), while its overview article, dated 2026-11-20, carries a prerelease notice (V148). Absence of that feature does not prove absence of other logs. Insufficient attribution is interpretation by AI. Defender discovery can show an MCP server configuration on an onboarded device (V356; GA on Windows and macOS, preview for macOS VS Code extension entries and in WSL, V361, V360, V362) but is not a complete inventory (V357); no quoted source says it records who launched the server."),
    ("P2", "I", "In VS Code with Allow all, a tool call can send files or secrets to an approved but over-permissioned server without the ordinary confirmation if the tool can read and transmit the data.",
     ["ctrl-g-approval-lock", "ctrl-g-confirmation-dialog", "ctrl-stdio", "ctrl-g-defender-for-endpoint-runtime-protection"], [OUTSIDE], (8, 6, 6, 4, 5), "V152 V157. ctrl-stdio requires file and credential restrictions for local servers. Defender for Endpoint runtime protection inspects critical points in the agent loop (GA on Windows announced, V325; support matrix labels Windows preview, V149); whether it detects this case is not stated."),
    ("P2", "D", "An attacker or mistaken administrator deploys an outbound block policy without required allow rules, denying legitimate network-dependent work on managed devices.",
     ["ctrl-windows", "gap-windows-outbound"], [OUTSIDE], (5, 6, 2, 6, 6), "V32 V34"),
    ("P2", "E", "Attacker-controlled repository content or MCP output bypasses the client's command approval checks, causing code to run with the user's privileges without the required approval.",
     ["ctrl-stdio", "ctrl-client", "ctrl-g-confirmation-dialog", "ctrl-g-approval-lock", "ctrl-g-defender-for-endpoint-runtime-protection"], [OUTSIDE], (7, 5, 3, 4, 4), "interpretation by AI. Instructions arriving in MCP tool results are T14; a changed trusted MCP configuration or agent profile is T2. A flaw in a local MCP library's command parsing or an unauthenticated local HTTP endpoint is E3. Manual permissions asks before actions nothing else has cleared (V151); Allow all skips ordinary confirmations (V152) unless a managed setting disables it (V157). Defender for Endpoint runtime protection inspects critical points in the agent loop (GA on Windows announced, V325; support matrix labels Windows preview, V149); whether it detects this case is not stated."),
    ("P2", "E", "An untrusted server exploits a local MCP library's command parsing, or a malicious website reaches an unauthenticated local HTTP MCP endpoint through DNS rebinding, gaining tool access or code execution with the local process's privileges.",
     ["ctrl-stdio", "ctrl-client"], [OUTSIDE], (7, 6, 5, 4, 5), "interpretation by AI. Repository content or MCP output that bypasses the client's command approval check is E2."),

    # P3 Cloud agents
    ("P3", "S", "An attacker presents another cloud agent's identity to a tool that trusts a supplied agent name or identifier without validating its authenticated identity and tenant.",
     ["ctrl-identity"], ["AGENTCA", "AGENTACC"], (6, 6, 4, 4, 4), "interpretation by AI. ctrl-identity requires validation of token issuer, tenant, audience and caller permissions; a tool that trusts a supplied agent name skips that check. A backend that accepts an unauthenticated or wrong-audience request is S9."),
    ("P3", "T", "Hidden text in an external document the agent reads outside an MCP tool result steers the agent to call a tool the user did not intend.",
     ["ctrl-g-prompt-attack-block", "ctrl-g-defender-real-time-protection", "ctrl-g-defender-rules-and-scope", "ctrl-g-defender-on-the-agent-365-path", "ctrl-g-write-approval", "ctrl-g-approval", "ctrl-g-ask-before-running", "ctrl-ttp-modes"], ["GUARD", "RTP"], (8, 6, 6, 6, 8), "V110 (Copilot Studio built-in protection). Defender evaluates tool invocations for Foundry (V118; preview, V117), Copilot Studio agents (V120; preview, V119) and Agent 365 tool servers (V121; GA, V255); whether it detects a steered call is not stated. Agent 365 pages label BYO and gateway onboarding of a company server preview (V43, V180, V305), while Azure calls the gateway integration GA (V304). Approval can stop the call where it applies (V164, V129; Copilot Studio's is off by default, V137); saved or skipped approvals do not (V327, V266). Preview gateway tool threat protection (V303) needs a delegated user token (V53); detection of a steered call is not stated. Instructions inside MCP tool results are T14."),
    ("P3", "R", "A user denies initiating a tool action, and the agent's retained run record does not capture the authenticated user who started the session that made the tool call.",
     ["ctrl-purview-audit", "ctrl-logging"], ["PURVAUDIT", "DSPM"], (5, 7, 3, 5, 6), "V208 covers Foundry prompts and responses after the required Purview setup (V212); omission of MCP tool calls from that page does not establish absence of tool audit. Missing capture is interpretation by AI. Linking a write action to the user's approval is R2. Joining agent, gateway and backend records is R13."),
    ("P3", "I", "An attacker influences a cloud agent to include sensitive data in an MCP tool argument, and a tool on an approved server sends the data to an unauthorized destination.",
     ["ctrl-g-defender-rules-and-scope", "ctrl-g-defender-real-time-protection", "ctrl-g-defender-on-the-agent-365-path", "ctrl-g-write-approval", "ctrl-g-approval", "ctrl-g-ask-before-running", "ctrl-ttp-modes"], ["RTP", "DSPM", "SHAREPOINT"], (8, 5, 5, 5, 5), "V142 describes secret-exfiltration detection. Defender real-time protection is preview for Foundry (V117) and Copilot Studio agents (V119), and GA on Agent 365 tool servers, including invocations of onboarded customer MCP tools (V255, V122). Agent 365 pages label BYO and gateway onboarding of a company server preview (V43, V180, V305), while Azure calls the gateway integration GA (V304). An enabled custom rule blocks matching actions for agents in its scope (V124); the default rule only audits (V123). Blocking set through the older Copilot Studio onboarding ends on 23 December 2026; after that, agents without an enabled blocking rule only audit (V256, V258). V125 covers the unsafe-domain email case. Approval can stop the call where it applies (V164, V129; Copilot Studio's is off by default, V137); saved or skipped approvals do not (V327, V266). Preview gateway tool threat protection (V303) needs a delegated user token (V53); detection of this case is not stated. API Management content safety checks tool-call arguments for harm categories and blocklists (V337, V343, V344), not for sensitive data; interpretation by AI. Calls to an unapproved server are I15. Instructions planted in an external document are T4; instructions in an MCP tool result are T14."),
    ("P3", "D", "An attacker-induced tool-call loop keeps a cloud agent busy until its run fails or times out, denying the user's legitimate work.",
     ["ctrl-gateway", "ctrl-ai-publish"], ["APIM"], (5, 6, 5, 6, 6), "interpretation by AI. No design control limits agent loop iterations or run time. Gateway rate limits (V3, V316) cap calls that reach the gateway, not the agent run. Shared gateway quota exhaustion is D4. No row covers calls within gateway limits that overload the private backend. An oversized tool response is D13."),
    ("P3", "E", "A Foundry Agent Service agent intended for read-only use has an empty allowed_tools list. An unintended write can succeed if the call clears any applicable approval and the server authorizes it under the connection's credentials.",
     ["ctrl-foundry", "ctrl-g-approval", "ctrl-gateway"], ["GUARD", "AGENTACC"], (8, 7, 6, 5, 6), "V69 documents that an empty list exposes all server tools to the agent. The caller still needs any applicable approval and server authorization. ctrl-gateway requires authorizing each caller and tool at the gateway."),

    # P4 Gateway
    ("P4", "S", "A gateway with missing or defective authentication accepts an unauthenticated caller as trusted, for example by accepting a fabricated bearer token.",
     ["ctrl-identity", "ctrl-gateway"], ["CA", "APIM"], (8, 4, 5, 6, 5), "V6: API Management can validate Entra-issued OAuth tokens or JWTs presented in an Authorization header, and ctrl-identity requires that validation. A gateway that skips or misconfigures it is interpretation by AI. Source-IP-only trust for Copilot callers is S2."),
    ("P4", "T", "An attacker abuses gateway policy write access to remove an authentication or tool restriction within the scope of the compromised grant.",
     ["ctrl-a365-consent", "ctrl-a365"], ["PIM", "OAUTH", "POLICY", "RBAC"], (8, 3, 4, 7, 3), "V39 and V40 document the Agent 365 grant for API-scoped policies. The API Management guide for this integration is titled preview (V269), and the Agent 365 announcement lists Azure AI Gateway support as preview (V305), while Azure's release post calls the integration generally available (V304). Include this write path when consent is granted. ctrl-a365-consent requires an approver, a policy-change reviewer and a withdrawal path for the Agent 365 grant; no design control covers other Azure role assignments that can write gateway policy. Unauthorized modification is interpretation by AI."),
    ("P4", "R", "A caller denies sending a tool request, and missing gateway log fields or expired records prevent attribution of the request to that caller.",
     ["ctrl-logging", "ctrl-gateway", "ctrl-ai-publish"], ["SENCONN", "SENRET"], (5, 5, 3, 5, 5), "V3 and V318 document gateway logging and tool telemetry. V374: caller claims or a correlation ID outside the built-in schema need a trace policy. Missing fields or expired records in a deployment is interpretation by AI. Joining agent, gateway and backend records is R13."),
    ("P4", "I", "A gateway caches a sensitive tool result without binding the cache key to the authorized caller and tenant, and returns it to another caller.",
     ["ctrl-identity", "ctrl-gateway"], ["APIM", "DSPM"], (6, 5, 4, 5, 4), "interpretation by AI; requires a configured result cache. Log disclosure is covered by I10; shared-identity authorization by E5"),
    ("P4", "D", "An attacker exhausts gateway capacity or request quotas, denying legitimate calls when clients depend on that deployment and no adequate isolation or failover is configured.",
     ["ctrl-gateway", "ctrl-ai-publish"], ["APIM", "WAF"], (7, 5, 5, 8, 6), "API Management (V3) and Azure AI Gateway (V316) document request limits; Azure AI Gateway was available in 17 Azure regions at general availability (V301). Check MCP limit scope, capacity isolation and recovery for the deployed endpoint. Capacity exhaustion is interpretation by AI. Exhaustion by an oversized response is D13."),
    ("P4", "E", "A gateway fails to enforce caller-specific tool authorization, allowing a low-privilege caller to invoke privileged operations through a more powerful shared backend connection.",
     ["ctrl-gateway", "ctrl-identity", "ctrl-ai-publish", "ctrl-ai-resource"], ["MI", "RBAC"], (7, 5, 4, 5, 3), "V79 and V317 distinguish shared backend permissions from caller credentials. Test allowed reads and denied writes for a low-privilege caller. Cross-caller privilege gain is interpretation by AI. V375: a runtime API key grants gateway-wide access, so a caller given one is not limited to one server."),

    # P5 Company MCP server
    ("P5", "S", "A backend with missing authentication or incomplete token validation accepts an unauthenticated request or a token issued for another resource as an approved caller.",
     ["ctrl-identity", "ctrl-backend"], ["APPID", "FUNC", "MI"], (8, 4, 4, 5, 4), "interpretation by AI. Data read through an accepted request is I5. Trust in a caller-supplied agent name is S7."),
    ("P5", "T", "An attacker supplies a tool argument that escapes the intended command, query or filesystem scope and causes an unauthorized data or file modification under the server's privileges.",
     ["ctrl-gateway", "ctrl-backend", "ctrl-identity"], ["APIM", "FUNC"], (9, 5, 5, 5, 5), "interpretation by AI; ctrl-gateway requires server-side tool-argument and object-permission enforcement. A VS Code agent hook (preview, V326) with unverified MCP coverage is not the backend validation boundary. API Management content safety checks tool-call arguments for harm categories and blocklists (V337, V343, V344), not command, query or path scope; interpretation by AI."),
    ("P5", "R", "A caller denies a backend action; the server logs only a shared gateway identity and retains no correlation identifier that joins it to an authenticated upstream caller record.",
     ["ctrl-identity", "ctrl-logging"], ["SENCONN", "SENRET"], (4, 6, 3, 4, 4), "interpretation by AI. Joining agent, gateway and backend records is R13."),
    ("P5", "I", "An attacker reads backend data because authentication is disabled or a read tool fails to enforce object, path, query or tenant authorization; public reachability makes the vulnerable endpoint accessible but does not itself grant access.",
     ["ctrl-backend", "ctrl-identity", "ctrl-gateway"], ["PE", "FUNC", "ENTRAPA"], (9, 5, 5, 7, 4), "V9 V11 support network restrictions; missing authentication or read authorization is interpretation by AI and illustrated by the attached records. Acceptance of an unauthenticated caller is S9. A response returned to another user's session is I14. ctrl-gateway requires object permissions to be enforced at the server."),
    ("P5", "I", "A server sends its cloud credential to an unauthorized destination when it fails to validate where an authenticated outbound request is sent.",
     ["ctrl-gateway"], ["FUNC", "RBAC"], (8, 5, 5, 6, 4), "interpretation by AI. No design control validates backend outbound destinations; ctrl-gateway's server-side tool-argument enforcement applies only when the destination comes from a tool argument. Reaching internal services through the same flaw is E6."),
    ("P5", "D", "An attacker floods a publicly reachable backend that lacks effective inbound restrictions and resource limits, denying legitimate tool calls.",
     ["ctrl-backend"], ["PE", "FUNC", "FW"], (6, 5, 4, 6, 4), "V13: the Consumption plan does not support private endpoints. V11: inbound access restrictions can keep the public endpoint and allow or deny selected sources. Absence of a private endpoint alone does not establish exposure; interpretation by AI. D14 is the bypass-flow view of this flood and copies these scores."),
    ("P5", "E", "An attacker supplies an unchecked outbound URL that makes the server send requests to internal services or cloud metadata endpoints, reaching them with the server's privileges beyond the caller's permitted tool scope.",
     ["ctrl-gateway"], ["RBAC", "MI"], (8, 4, 3, 5, 3), "interpretation by AI. No design control validates backend outbound destinations; ctrl-gateway's server-side tool-argument enforcement applies only when the URL comes from a tool argument. Sending the server credential to an outside host is I6. Argument escapes that change data are T6; reads past object or tenant authorization are I5."),

    # P6 Defender and threat detection (preview)
    ("P6", "S", "An attacker who can change the Copilot Studio external threat detection setting, or who controls the configured provider endpoint, replaces the provider with one that always answers allow.",
     ["ctrl-g-threat-detection"], ["RTP", "OAUTH"], (6, 3, 3, 4, 3), "V113: the provider returns allow or block. The provider page is prerelease (V112). The attacker's access and the substitution are interpretation by AI."),
    ("P6", "T", "An attacker manipulates the input to a runtime detection check, and the check incorrectly allows an unsafe action.",
     ["ctrl-g-defender-rules-and-scope", "ctrl-g-defender-real-time-protection", "ctrl-g-defender-on-the-agent-365-path", "ctrl-g-threat-detection"], ["RTP", "GUARD"], (6, 5, 5, 5, 5), "V144 places Defender's unsafe-email-domain check at the tool request stage. Defender real-time protection is GA for Agent 365 Tooling Servers (V255) and preview for Foundry (V117) and Copilot Studio agents (V119); the source gives no status per threat scenario. Agent 365 pages label BYO and gateway onboarding of a company server preview (V43, V180, V305), while Azure calls the gateway integration GA (V304). The incorrect verdict is interpretation by AI. The external provider returns allow or block for each tool invocation (V113; prerelease, V112)."),
    ("P6", "R", "An operator denies disabling a blocking rule, and retained administration records cannot establish who changed the protection configuration.",
     ["ctrl-g-defender-rules-and-scope", "ctrl-logging"], ["AIDASH", "SENAUTO"], (4, 7, 2, 5, 6), "interpretation by AI. V123 covers agent activity recorded by the default rule, not changes to the rule; no quoted source covers audit of rule administration. Defender real-time protection is GA for Agent 365 Tooling Servers (V255) and preview for Foundry and Copilot Studio agents (V117 and V119)."),
    ("P6", "I", "A compromised or excessively privileged external threat detection provider exposes sensitive agent data received for inspection to an unauthorized party.",
     ["ctrl-g-threat-detection"], ["DSPM"], (5, 8, 2, 4, 6), "V140 supports data sharing with the external provider, whose page is prerelease (V112); provider compromise or unauthorized onward disclosure is interpretation by AI. Intended inspection is not itself a disclosure vulnerability"),
    ("P6", "D", "An overloaded external detection provider for Copilot Studio cannot deliver a verdict within one second. Default Allow lets the tool run without a verdict. Configured Block can deny legitimate queries during the outage.",
     ["ctrl-g-threat-detection"], ["RTP"], (7, 6, 4, 5, 5), "V114: by default the tool runs if no verdict arrives within one second. V139: Block the query can be chosen instead. V138: only generative orchestration calls the provider. The provider page is prerelease (V112). Overload as the cause is interpretation by AI."),
    ("P6", "E", "An attacker induces a privileged tool action while the deployment mistakenly relies on Audit mode or only a post-invocation check to prevent it; required authorization or pre-invocation enforcement is missing.",
     ["ctrl-ttp-modes", "ctrl-ttp-users", "ctrl-gateway", "ctrl-identity", "ctrl-g-defender-rules-and-scope"], ["AIGW", "GUARD"], (7, 6, 4, 4, 4), "V55, V56 and V59 describe Audit, fail-closed Block mode and the limit of post-invocation checks. The Azure AI Gateway protection is preview (V303). Privilege gain requires the stated authorization gap. Caller-specific tool authorization is E5. Defender's default rule only audits (V123); an enabled custom rule blocks matching actions before they run (V124). Defender real-time protection is GA for Agent 365 Tooling Servers (V255) and preview for Foundry (V117) and Copilot Studio agents (V119). Agent 365 pages label BYO and gateway onboarding of a company server preview (V43, V180, V305), while Azure calls the gateway integration GA (V304)."),

    # DS1 Approved list
    ("DS1", "T", "An attacker with repository write access bypasses required review through a direct push or unreviewed merge and changes the approved list.",
     ["ctrl-inventory"], ["IAC", "POLICY"], (9, 4, 4, 8, 4), "interpretation by AI. ctrl-inventory requires approved and denied servers to be kept in reviewed Git changes; a direct push or unreviewed merge skips that review. Rewriting approval history to deny proposing a server is R11."),
    ("DS1", "R", "An attacker rewrites approval history and denies proposing a server; no independent pull-request review or authenticated approval record survives to attribute the proposal.",
     ["ctrl-inventory"], ["IAC"], (3, 5, 3, 2, 5), "interpretation by AI. Changing the list without review is T8."),
    ("DS1", "I", "A repository containing sensitive internal server addresses or owner details is readable by people without a business need for that inventory.",
     ["ctrl-inventory"], [OUTSIDE], (4, 7, 2, 4, 6), "interpretation by AI. No design control limits read access to the inventory repository."),
    ("DS1", "D", "The inventory repository is deleted or unavailable, delaying reviewed policy updates and automated synchronization; emergency manual blocks remain possible.",
     ["ctrl-inventory", "ctrl-pipeline"], ["POLICY"], (4, 5, 3, 5, 5), "interpretation by AI; repository loss does not disable the documented manual policy targets or urgent company-gateway block"),

    # DS2 Policy targets
    ("DS2", "T", "An attacker or administrator bypasses required review with a manual policy-target edit, allowing servers that the approved Git list excludes.",
     ["ctrl-pipeline", "ctrl-m365", "ctrl-power-platform", "gap-m365-by-hand", "ctrl-logging"], ["M365AGENTS", "POLICY"], (6, 7, 4, 5, 6), "V171 covers Microsoft 365 Agent and plugin access, which admins manage in the admin center. Power Platform MCP automation is unverified. Direct target edits can bypass review; V226 allows individual connector settings to override publisher defaults while User access still applies. The proposed adapters cover only validated targets. ACP does not yet support custom or HTTP connectors (V78), so classic data policies keep governing them (V224); when both run, the most restrictive settings are enforced (V214). Confirm workload-specific ACP availability (V216) before relying on it in a released deployment. Approval with a stolen approver or admin account is S3. ctrl-logging monitors policy drift, which can flag the edit after it is made."),
    ("DS2", "R", "A policy operator claims a manual target change was approved. Target history identifies who wrote it but cannot link the change to a reviewed request.",
     ["ctrl-m365", "ctrl-power-platform", "ctrl-logging", "gap-m365-by-hand"], ["PURVAUDIT"], (4, 7, 3, 4, 6), "gap-m365-by-hand requires recording each manual Microsoft 365 change in the repository. The design's approve-and-merge step requires administrators to apply and record the remaining manual policy changes, and its denial acceptance test expects recorded administrator changes for manual targets; that these include Power Platform, which the design keeps manual, is interpretation by AI. A manual edit made outside that workflow, or left unrecorded, cannot be linked to a reviewed request. R3 covers attributing a manual Microsoft 365 connector-access change to the admin."),
    ("DS2", "I", "A policy target grants configuration read access to an unauthorized principal, exposing sensitive server inventory or connection details.",
     ["ctrl-pipeline", "ctrl-m365", "ctrl-power-platform"], [OUTSIDE, "RBAC"], (3, 6, 3, 3, 5), "interpretation by AI. No design control limits read access to policy target settings."),
    ("DS2", "D", "An attacker with policy administration rights, or a mistaken administrator, sets MCP servers in Copilot policy to disabled, denying MCP-dependent work for users governed by that policy.",
     ["gap-github-builtin"], [OUTSIDE], (6, 4, 3, 8, 4), "V93. No design control limits who can change this policy (gap-github-builtin); interpretation by AI."),

    # DS3 Logs and audit
    ("DS3", "T", "An attacker with log deletion, purge or ingestion-control privileges removes audit evidence or injects forged entries; ordinary log read access is insufficient.",
     ["ctrl-logging"], ["SENRET", "RBAC"], (6, 3, 3, 5, 3), "interpretation by AI. Disabling ingestion or shortening retention is D9."),
    ("DS3", "R", "A caller denies a tool action and the audit store lacks authenticated caller, tenant or correlation fields needed to join the agent, gateway and backend records.",
     ["ctrl-logging", "ctrl-purview-audit"], ["SENCONN", "PURVAUDIT"], (5, 6, 3, 5, 5), "interpretation by AI. Purview audits Agent 365 agent-to-tools interactions (V203, V204) and Foundry prompts and responses after the required Purview setup (V208, V212); whether those records carry a key that joins gateway and backend records is not stated."),
    ("DS3", "I", "Logs hold tool arguments and results with personal or secret data, readable by a wide group.",
     ["ctrl-logging"], ["SENRET", "DSPM", "RBAC"], (6, 6, 4, 5, 4), "interpretation by AI"),
    ("DS3", "D", "An attacker disables ingestion or reduces retention below the required investigation period, making audit records unavailable when investigators need them.",
     ["ctrl-logging"], ["SENRET", "SENCONN"], (5, 5, 2, 5, 5), "interpretation by AI. Deleting chosen records or injecting forged entries is T10."),

    # F1 Policy sync
    ("F1", "T", "An attacker changes a policy payload at a compromised intermediary or across a connection without effective transport integrity, and the target applies the altered policy.",
     ["ctrl-pipeline"], ["IAC"], (7, 2, 2, 6, 2), "interpretation by AI"),
    ("F1", "I", "An attacker reads deployment credentials or sensitive policy data in transit because TLS is absent, certificate validation is disabled or a trusted TLS intermediary is compromised.",
     ["ctrl-pipeline"], ["KVACC", "KVSCAN"], (6, 3, 3, 5, 3), "interpretation by AI"),
    ("F1", "D", "Policy delivery is interrupted or an API request is rejected, preventing an approved update from reaching a target while no working retry or manual recovery path exists.",
     ["ctrl-power-platform", "ctrl-pipeline"], [OUTSIDE], (4, 6, 2, 4, 6), "interpretation by AI. V66 describes Power Platform policy APIs; MCP-specific automation support there remains unverified, not a documented API failure. A disabled sync runner or credential is D1."),

    # F2 Tool call to gateway
    ("F2", "T", "An attacker at a compromised intermediary or a connection without effective TLS integrity changes the requested tool or arguments before the gateway authenticates and authorizes the request.",
     ["ctrl-gateway"], ["APIM", "WAF"], (6, 2, 2, 4, 2), "interpretation by AI"),
    ("F2", "I", "A bearer token or sensitive tool argument is exposed to an untrusted proxy, a plaintext connection or a shared URL carrying credentials, allowing an attacker to read or reuse it.",
     ["ctrl-identity", "ctrl-logging", "ctrl-ai-resource"], ["CA", "KVSCAN"], (7, 4, 3, 4, 4), "V6 (Entra tokens at API Management) and V51 (AI Gateway keys, Bearer scheme) put the credential in the Authorization header; credential disclosure requires the stated transport or URL-handling failure, not ordinary bearer authentication. A developer token reused to call the gateway is S1. A reused runtime API key reaches every server on that gateway (V375)."),
    ("F2", "D", "Microsoft 365 Copilot egress addresses change and the operator misses the announced update, so a stale inbound allowlist rejects legitimate calls.",
     ["ctrl-m365-network"], ["APIM", "NSG"], (5, 4, 3, 6, 6), "V175"),

    # F3 Gateway to server
    ("F3", "T", "An attacker modifies backend requests across a link with missing TLS integrity, disabled certificate validation or a compromised TLS terminator, causing unauthorized changes.",
     ["ctrl-backend", "ctrl-identity"], ["PE", "NSG"], (7, 2, 2, 6, 2), "interpretation by AI; V9 supports restricting direct access, not the claim that public-network traffic defeats correctly validated TLS"),
    ("F3", "I", "An attacker reads backend request data on an unencrypted link or at a compromised TLS terminator; use of a public route alone does not reveal TLS-protected payloads.",
     ["ctrl-backend", "ctrl-identity"], ["PE", "ENTRAPA"], (7, 3, 3, 6, 3), "interpretation by AI; V9 supports network restrictions, not passive decryption of HTTPS"),
    ("F3", "D", "The only working private path from the gateway to the MCP backend fails, interrupting calls that depend on it.",
     ["ctrl-backend", "ctrl-ai-limits"], ["PE", "NSG"], (6, 4, 2, 8, 5), "V307 documents API Management Standard v2 and Premium v2 outbound VNet integration. V302 labels Azure AI Gateway outbound VNet integration preview. Loss of the sole working path is interpretation by AI."),

    # F4 Tool response
    ("F4", "T", "A tool result carries instructions that the agent follows (indirect prompt injection).",
     ["ctrl-g-untrusted-results", "ctrl-g-result-review", "ctrl-g-prompt-attack-block", "ctrl-g-defender-real-time-protection", "ctrl-g-defender-on-the-agent-365-path", "ctrl-ttp-modes", "ctrl-gateway", "ctrl-ai-publish", "ctrl-g-defender-rules-and-scope"], ["GUARD", "RTP", "APIM"], (9, 7, 6, 6, 8), "V107 and V154 describe risks or controls for untrusted MCP results. Copilot Studio blocks prompt attacks by default in published agents (V260 and V261), and Microsoft classes threats as direct or indirect (V262); the source does not say whether MCP tool results are checked. The preview Foundry tool response guardrail scans tool payloads for indirect prompt injection (V103 and V133) but takes no effect for tools outside its supported list, which does not name MCP (V105 and V132). Defender evaluates tool responses for Foundry agents (V118; preview, V117) and on Agent 365 tool servers (V121; GA, V255); for customer MCP tools onboarded to Agent 365 the source names only invocations (V122), and for Copilot Studio agents it evaluates tool invocations only (V120; preview, V119). Agent 365 pages label BYO and gateway onboarding of a company server preview (V43, V180, V305), while Azure calls the gateway integration GA (V304). Defender blocks interactions containing detected evasion techniques (V143). An enabled custom rule blocks matching actions before they run (V124); the default rule only audits (V123). Preview Azure AI Gateway tool threat protection requires delegated user tokens (V53, V54 and V303). Post-invocation evaluation withholds unsafe results in Block mode after the tool has run (V56 and V59). Audit mode records without blocking (V55). Discovery and session operations are outside its evaluation scope (V213). API Management content safety (GA, V336) checks MCP response text (V337) against harm categories and blocklists (V343, V344); its policy page documents an optional user attack check (V342) but no indirect prompt injection check for tool results. ctrl-gateway and ctrl-ai-publish limit an injected call to the caller's authorized tools and the backend credential's scope; interpretation by AI. A cloud agent leaking data through an approved server's tool argument is I3; client code run without the required command approval is E2."),
    ("F4", "I", "A response with data for one user is returned to another user's agent session.",
     ["ctrl-identity"], ["APPID", "DSPM"], (7, 3, 3, 4, 3), "interpretation by AI. Validate response isolation by authenticated caller and session. See I4 for result-cache isolation. A server read that skips tenant or object authorization is I5."),
    ("F4", "D", "An oversized or unbounded tool response exhausts handling capacity at the gateway or agent, causing tool calls to time out or fail.",
     ["ctrl-gateway", "ctrl-apim-content-safety"], ["APIM"], (4, 5, 4, 5, 5), "interpretation by AI. Gateway capacity or quota exhaustion by request volume is D4; an agent run lost to a tool-call loop is D3. With content safety on, a response over the Content Safety character limit gets a 403 (V346); the call still fails."),

    # F5 Bypass
    ("F5", "T", "A client directly reaches a backend that lacks equivalent action authorization and performs an unauthorized write that gateway policy would have blocked.",
     ["ctrl-backend", "ctrl-identity", "ctrl-foundry-routing", "ctrl-windows", "ctrl-gateway", "ctrl-logging"], ["PE", "NSG", "FW"], (9, 5, 5, 6, 5), "V308 and V309 document explicit Foundry routing and project-connection URL precedence. A stale direct URL is one route to this condition if the backend accepts it; interpretation by AI. Verify gateway telemetry and direct access denial. Root cause is missing backend action authorization. A backend that accepts unauthenticated callers is S9; the same caller-specific check missing at the gateway is E5. ctrl-gateway requires tool arguments and object permissions to be enforced at the server; ctrl-logging requires periodic bypass tests."),
    ("F5", "I", "A compromised client or cloud agent sends company data directly to an unapproved MCP server over an allowed or unrestricted egress path, bypassing gateway inspection and its audit trail.",
     ["ctrl-client", "ctrl-windows", "ctrl-m365", "ctrl-power-platform", "ctrl-foundry-network", "ctrl-foundry-egress", "gap-foundry-prompt-agents", "ctrl-foundry-routing", "ctrl-logging", "gap-m365-manual", "ctrl-outbound-filter", "ctrl-foundry-tool-controls", "gap-github-builtin"], ["FW", "SENCONN"], (8, 5, 5, 5, 5), "Hosted-agent egress controls are generally available, but Transform rules (V229), secret-backed headers and Azure Policy governance (V231) and the Microsoft Copilot harness for prompt agents (V230) are preview. Other prompt agents are outside the Network control's scope (V101). An effective Foundry URL pointing at an unapproved server can skip gateway inspection if egress allows it; interpretation by AI from V308 and V309. Check toolbox egress separately. For Microsoft 365 Copilot federated connectors, Agent and plugin access in ctrl-m365 decides which servers are available (V163, V272). For Copilot Studio MCP servers, which connect through Power Platform connectors (V27), ctrl-power-platform decides which servers are available. Declarative agents that carry their own MCP server were not checked (gap-m365-manual). The preview Global Secure Access MCP firewall can deny servers by URL pattern (V30; preview, V29), and preview Foundry project tool controls can deny unlisted MCP servers by URL or connector ID (V353, V354). The built-in GitHub MCP server is exempt from managed deny rules (V21). Disclosure is interpretation by AI."),
    ("F5", "D", "A flood of direct calls to a reachable MCP backend without sufficient independent limits exhausts capacity and denies legitimate calls.",
     ["ctrl-backend"], ["PE", "WAF", "FW"], (6, 5, 4, 6, 4), "interpretation by AI. The direct route bypasses gateway limits. D14 is the flow view of D5 and copies its scores."),
]

# STRIDE-per-element cells with no threat. Empty on purpose: every applicable cell has a threat above.
NOT_APPLICABLE = {}


def dread_score(dr):
    return round(sum(dr) / 5, 1)


def rating(score):
    if score >= 6:
        return "High"
    if score >= 4:
        return "Medium"
    return "Low"


# Evidence levels, strongest first. exploited = used in attacks (CISA KEV entry or vendor-confirmed incident);
# disclosed = public CVE, vendor advisory or researcher demo, fixed or demonstrated, no confirmed attacks found;
# theoretical = interpretation by AI only. Threat id -> references. A reference is (level, title, url).
# Records rechecked on 2026-11-12 using the CVE Program CNA records, official CISA KEV data,
# Postmark's incident notice and the researcher's original demo. Matches are failure-class
# analogies, not findings against the proposed deployment. See the fact check for exclusions.
NVD = "https://nvd.nist.gov/vuln/detail/"
LEVELS = ("exploited", "disclosed", "theoretical")
OBSERVED = {
    "S8": [("exploited", "CVE-2026-59822 LiteLLM MCP endpoint accepts any bearer token (CISA KEV, added 2026-09-02)", NVD + "CVE-2026-59822"),
              ("disclosed", "CVE-2026-33032 nginx-ui MCP message endpoint has no authentication, and its empty default IP allowlist allows every caller", NVD + "CVE-2026-33032")],
    "I14": [("disclosed", "CVE-2026-48529 GitHub MCP Server in HTTP lockdown mode runs later users' lockdown-related GraphQL queries with the first user's credentials", NVD + "CVE-2026-48529"),
              ("disclosed", "CVE-2026-25536 MCP TypeScript SDK leaks response data across clients when one server and transport instance is reused", NVD + "CVE-2026-25536"),
              ("disclosed", "Asana MCP server cross-organization data exposure reported by BleepingComputer, citing Asana notifications and spokesperson; no external hack reported", "https://www.bleepingcomputer.com/news/security/asana-warns-mcp-ai-feature-exposed-customer-data-to-other-orgs/")],
    "I6": [("disclosed", "CVE-2026-58201 Lokka (Microsoft 365 MCP server) sends an Azure Resource Manager bearer token to an unintended host through a crafted path", NVD + "CVE-2026-58201")],
    "I5": [("disclosed", "CVE-2026-114123 D365 Finance and Operations MCP Server: an empty API key permits anonymous read tools if no separate access controls protect the deployment", NVD + "CVE-2026-114123"),
              ("disclosed", "CVE-2026-33980 Azure Data Explorer MCP Server interpolates table_name into KQL without validation, allowing queries beyond the intended tool input", NVD + "CVE-2026-33980"),
              ("disclosed", "CVE-2025-66689 Zen MCP Server path traversal reads arbitrary files", NVD + "CVE-2025-66689"),
              ("disclosed", "CVE-2025-67366 filesystem-mcp symlink handling allows reads outside the permitted directory", NVD + "CVE-2025-67366"),
              ("disclosed", "IONIX researcher report: an exposed unauthenticated MCP server allowed tool invocation and demonstrated host file reads during low-impact testing", "https://www.ionix.io/blog/exposed-ai-agents-in-the-wild-public-mcp-server-security-exposed/")],
    "S9": [("disclosed", "CVE-2026-32211 Azure MCP Server missing authentication", NVD + "CVE-2026-32211"),
              ("disclosed", "CVE-2026-116684 MCP Python SDK bearer check accepts a token issued for a different resource server", NVD + "CVE-2026-116684")],
    "T6": [("disclosed", "CVE-2025-68143 mcp-server-git accepted arbitrary filesystem paths", NVD + "CVE-2025-68143"),
              ("disclosed", "CVE-2025-53355 mcp-server-kubernetes command injection", NVD + "CVE-2025-53355"),
              ("disclosed", "CVE-2025-53967 Framelink Figma MCP Server runs operating system commands from a crafted request", NVD + "CVE-2025-53967"),
              ("disclosed", "CVE-2025-68144 mcp-server-git passes user-controlled arguments to git without sanitizing, enabling arbitrary file overwrites", NVD + "CVE-2025-68144")],
    "E6": [("disclosed", "CVE-2026-26118 Azure MCP Server request forgery that raises privileges", NVD + "CVE-2026-26118"),
              ("disclosed", "CVE-2026-27826 mcp-atlassian lets an unauthenticated caller force outbound requests", NVD + "CVE-2026-27826"),
              ("disclosed", "CVE-2026-8355 IBM ContextForge MCP Gateway: a user-supplied token address makes the gateway send requests to internal hosts and cloud metadata", NVD + "CVE-2026-8355"),
              ("disclosed", "CVE-2025-65513 fetch-mcp SSRF bypasses the private IP check", NVD + "CVE-2025-65513")],
    "I3": [("disclosed", "Invariant WhatsApp research demo (2025-04-07): an injected message makes the agent leak contacts through send_message; a separate tool-metadata test (discovery, out of scope) redirects chat history", "https://invariantlabs.ai/blog/whatsapp-mcp-exploited")],
    "T14": [("disclosed", "Invariant Labs demo: GitHub MCP issue text steers the agent to leak private repo data (2025-05-26)",
              "https://invariantlabs.ai/blog/mcp-github-vulnerability"),
              ("disclosed", "General Analysis Supabase/Cursor research demo (2025-07-08): a support ticket causes privileged SQL reads and copies dummy tokens into an attacker-visible reply; not a customer breach", "https://generalanalysis.com/blog/supabase-mcp-blog")],
    "E2": [("disclosed", "CVE-2026-29783 GitHub Copilot CLI shell tool runs hidden commands after prompt injection", NVD + "CVE-2026-29783"),
              ("disclosed", "CVE-2026-30615 Windsurf prompt injection in HTML registers a malicious MCP STDIO server and runs commands", NVD + "CVE-2026-30615")],
    "E3": [("disclosed", "CVE-2025-6514 mcp-remote runs a command from a server's sign-in address", NVD + "CVE-2025-6514"),
              ("disclosed", "CVE-2025-49596 MCP Inspector runs code for unauthenticated requests", NVD + "CVE-2025-49596"),
              ("disclosed", "CVE-2025-9611 Microsoft Playwright MCP Server accepts web-page requests by DNS rebinding", NVD + "CVE-2025-9611"),
              ("disclosed", "CVE-2025-66416 MCP Python SDK leaves DNS rebinding protection off by default for local HTTP servers", NVD + "CVE-2025-66416"),
              ("disclosed", "CVE-2025-59163 vet in MCP SSE mode exposes scan data through DNS rebinding", NVD + "CVE-2025-59163"),
              ("disclosed", "CVE-2025-66414 MCP TypeScript SDK lacks DNS rebinding protection by default", NVD + "CVE-2025-66414")],
    "T2": [("disclosed", "CVE-2025-54136 Cursor runs a changed MCP config that was already trusted", NVD + "CVE-2025-54136")],
    "T3": [("exploited", "Postmark confirms an unofficial impersonating package added an email-stealing backdoor in version 1.0.16 after building trust over 15 versions",
               "https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package"),
              ("disclosed", "GHSA-p6wc-j7x7-ff3v: @antv/mcp-server-antv 0.2.8 and 0.3.8 contain a malicious preinstall hook after a publishing-account compromise; advisory does not quantify victims", "https://github.com/advisories/GHSA-p6wc-j7x7-ff3v")],
}


def level_of(tid):
    refs = OBSERVED.get(tid, [])
    for lv in LEVELS:
        if any(r[0] == lv for r in refs):
            return lv
    return "theoretical"


def adjust(tid, dr):
    """Keep scenario estimates separate from public-record evidence (legacy call signature)."""
    return tuple(dr)
