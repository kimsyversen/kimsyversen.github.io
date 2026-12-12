"""Evidence for the interactive MCP design, including page-only review quotes.

python3 -I scripts/check-evidence-quotes.py <cache> mcp_governance_interactive_evidence mcp-governance-microsoft-interactive.html
"""
from mcp_governance_evidence import RELEASE_IDS, RELEASE_QUOTES
from mcp_governance_evidence import SOURCES as SHARED_SOURCES, QUOTES as SHARED_QUOTES, PREVIEW_ONLY as SHARED_PREVIEW

CHECKED = "2026-11-19"
UNAVAILABLE = {}
SOURCES = dict(SHARED_SOURCES)
QUOTES = [row for row in SHARED_QUOTES if row[0] not in RELEASE_IDS]
IDS = {key: f"V{i}" for i, (key, _, _) in enumerate(QUOTES, 1)}
PREVIEW_ONLY = (SHARED_PREVIEW - {"pv-fy-prev", "pv-fy-new", "pv-fy-aig-only-mcp"}) | {"gr-fy-call", "gr-fy-resp"}
# Page-only quotes append to the shared list to preserve published V ids.
SOURCES.update({
    "purview-a365": ("Microsoft Learn, use Microsoft Purview for Microsoft Agent 365",
                     "https://learn.microsoft.com/en-us/purview/ai-agent-365", "2026-05-01"),
    "purview-dspm": ("Microsoft Learn, learn about Microsoft Purview Data Security Posture Management",
                     "https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about", "2026-05-26"),
    "purview-foundry": ("Microsoft Learn, use Microsoft Purview for Microsoft Foundry",
                        "https://learn.microsoft.com/en-us/purview/ai-azure-foundry", "2026-05-01"),
})
for _key, _skey, _q in [
    ("purview-audit-on", "purview-a365", "When you create an agent instance for Agent 365, it's automatically enabled for audit"),
    ("purview-audit-tools", "purview-a365", "Supported interactions: All agent-to-human, human-to-agent, agent-to-tools, and agent-to-agent interactions."),
    ("purview-audit-search", "purview-a365", "search the audit log for Agent 365 activities"),
    ("purview-dlp-scope", "purview-a365", "Block or audit agent-to-human and human-to-agent for Microsoft Teams, OneDrive or SharePoint, and emails."),
    ("purview-dspm-inventory", "purview-dspm", "An inventory of all AI apps and agents (including recently released Microsoft Agent 365) with activity in the last 30 days"),
    ("purview-foundry-audit", "purview-foundry", "prompts and responses are captured in the unified audit log"),
]:
    if _key in IDS:
        raise ValueError(f"duplicate quote key: {_key}")
    QUOTES.append((_key, _skey, _q))
    IDS[_key] = f"V{len(QUOTES)}"

# Additional review evidence; append so existing public V ids remain stable.
SOURCES["review-obo"] = ("Microsoft Learn, OAuth 2.0 on-behalf-of flow", "https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow", None)
for _key, _source, _quote in [
    ("review-account", "gh-deploy", "Server-managed settings are associated with the user's signed-in account."),
    ("review-local-policy", "gh-deploy", "remain active when users switch accounts"),
    ("review-obo", "review-obo", "the intent is to pass a user's identity and permissions through the request chain."),
    ("review-purview-setup", "purview-foundry", "Before Microsoft Purview can manage these AI interactions, ensure you perform either of the following configuration steps:"),
]:
    QUOTES.append((_key, _source, _quote))
    IDS[_key] = f"V{len(QUOTES)}"
PREVIEW_ONLY |= {"gr-fy-agprev"}

# Source dates are displayed only when retrieved during the current review.
VERIFIED_SOURCE_DATES = {
    "azmcp-sec": "2026-07-31",
    "apim-sec": "2026-09-11",
    "apim-mi": "2026-10-22",
    "apim-a365": "2026-11-28",
    "func-net": "2026-09-16",
    "fy-tb": "2026-10-26",
    "studio": "2026-10-22",
    "gsa-fw": "2026-08-06",
    "intune-fw": "2026-04-15",
    "win-dk": "2025-04-07",
    "aig-ov": "2026-10-28",
    "aig-res": "2026-11-18",
    "aig-con": "2026-10-28",
    "aig-ttp": "2026-10-28",
    "a365-byo": "2026-11-16",
    "a365-gw": "2026-11-06",
    "fy-gov-tools": "2026-11-17",
    "pp-acp": "2026-11-21",
    "pp-acp-api": "2026-10-02",
    "fy-mcp": "2026-11-17",
    "apim-genai": "2026-05-29",
    "ai-gw-ov": "2026-11-18",
    "fy-aig-cfg": "2026-11-17",
    "apim-mcp": "2026-09-11",
    "fy-gr-ip": "2026-03-02",
    "fy-gr-how": "2026-10-15",
    "fy-hosted": "2026-11-11",
    "cs-ext": "2026-06-01",
    "cs-sec": "2026-11-05",
    "def-rt": "2026-10-15",
    "fy-gr-ov": "2026-11-17",
    "cs-tools": "2026-11-17",
    "mde-rt": "2026-11-17",
    "mde-matrix": "2026-11-12",
    "m365-fed": "2026-11-16",
    "m365-manage": "2026-10-16",
    "m365-custom": "2026-10-19",
    "m365-net": "2026-10-28",
    "a365-ov": "2026-11-12",
    "a365-tools": "2026-10-13",
    "a365-admin-tools": "2026-11-16",
    "a365-agent-registry": "2026-11-06",
    "a365-agent-details": "2026-10-23",
    "a365-agent-requests": "2026-10-23",
    "purview-a365": "2026-05-01",
    "purview-dspm": "2026-05-26",
    "purview-foundry": "2026-05-01",
    "review-obo": "2025-01-04",
    "vs-tools": "2026-11-25",
    "vs-appr": "2026-11-25",
}
SOURCES = {key: (title, url, VERIFIED_SOURCE_DATES.get(key)) for key, (title, url, _date) in SOURCES.items()}

for _key, _source, _quote in [
    ("review-ttp-discovery", "aig-ttp", "Tool discovery and session-management operations don't invoke tools and aren't evaluated."),
    ("review-acp-mixed", "pp-acp", "ACP runs alongside classic data policies, and the most restrictive settings from both are enforced."),
    ("review-ttp-retry", "aig-ttp", "Don't automatically retry a tool call when the response says that the tool ran but its result was withheld."),
]:
    QUOTES.append((_key, _source, _quote))
    IDS[_key] = f"V{len(QUOTES)}"
PREVIEW_ONLY |= {"review-ttp-discovery", "review-ttp-retry"}

QUOTES.append(("review-acp-rollout", "pp-acp", "Each maker portal's release of design-time enforcement for ACP marks the general availability of ACP for that workload."))
IDS["review-acp-rollout"] = f"V{len(QUOTES)}"

QUOTES.append(("review-def-local-sep", "def-rt", "Local agents are onboarded separately from cloud agents."))
IDS["review-def-local-sep"] = f"V{len(QUOTES)}"

QUOTES.append(("review-obo-token", "review-obo", "For the middle-tier service to make authenticated requests to the downstream service, it needs to secure an access token from the Microsoft identity platform."))
IDS["review-obo-token"] = f"V{len(QUOTES)}"

for _key, _skey, _q in [
    ("review-ttp-example", "aig-ttp", "For example, MCP initialize , tools/list , and notifications don't trigger an evaluation."),
    ("review-req-fields", "a365-admin-tools", "Review the server name, publisher, requester, and request date."),
    ("review-req-info", "a365-admin-tools", "Review the server information and declared tools for accuracy and compliance."),
]:
    QUOTES.append((_key, _skey, _q))
    IDS[_key] = f"V{len(QUOTES)}"
PREVIEW_ONLY |= {"review-ttp-example"}

QUOTES.append(("review-gh-private", "gh-deploy", "Server-managed (.github-private repository)"))
IDS["review-gh-private"] = f"V{len(QUOTES)}"
QUOTES.append(("review-req-queue", "a365-admin-tools", "To review and approve MCP server registration requests, follow these steps:"))
IDS["review-req-queue"] = f"V{len(QUOTES)}"
QUOTES.append(("review-custom-classic", "pp-acp", "For governing custom connectors and HTTP connectors today, continue using classic data policies"))
IDS["review-custom-classic"] = f"V{len(QUOTES)}"

# Use canonical pages: the older firewall URL can serve an inconsistent snapshot.
SOURCES.update({
    "m365-release": ("Microsoft Learn, Microsoft 365 Copilot release notes", "https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes", "2026-11-18"),
    "studio-kusto": ("Microsoft Learn, configure a FinOps hub agent in Copilot Studio", "https://learn.microsoft.com/en-us/cloud-computing/finops/toolkit/hubs/configure-ai-copilot-studio", "2026-05-18"),
})
for _key, _source, _quote in [
    ("review-gateway-admin", "a365-gw", "You must have the Global Administrator role to connect Azure AI Gateway. The AI Administrator role doesn't support this operation."),
    ("review-connector-override", "m365-manage", "A setting you make on an individual connector takes precedence over the bulk Agent and plugin access setting. User access always applies."),
    ("review-write-approval-scope", "m365-fed", "Always allow and Allow for conversation apply to the individual tool, not to the whole connector."),
    ("review-defender-scope", "def-rt", "Scope: Choose whether the rule applies to All agents or to specific agents."),
    ("fy-egress-ga", "fy-gr-ov", "Network egress controls are generally available, except for Transform rules, which remain in preview."),
    ("fy-egress-harness", "fy-gr-ov", "Prompt agents that use the Microsoft Copilot harness (preview) also support network egress controls."),
    ("fy-egress-exceptions", "fy-gr-ov", "Secret-backed header values and Azure Policy governance for hosted-agent egress guardrails remain in preview."),
    ("m365-researcher", "m365-fed", "The Researcher agent doesn't support write, update, or delete actions."),
    ("apim-mcp-scope", "apim-mcp", "API Management currently supports MCP server tools, but doesn't support MCP resources or prompts."),
    ("gh-cloud-settings", "gh-ref", "Cloud sessions can run in sandboxes or on GitHub Actions. Coverage of policies and enterprise managed settings currently varies between environments."),
    ("m365-fed-ga", "m365-release", "Microsoft is announcing the General Availability (GA) of federated Copilot connectors for Microsoft 365 Copilot."),
    ("studio-kusto-confirm", "studio-kusto", "Add Kusto Query MCP Server (by Azure Data Explorer) with these settings: Ask the end user before running: No"),
]:
    QUOTES.append((_key, _source, _quote))
    IDS[_key] = f"V{len(QUOTES)}"
PREVIEW_ONLY.add("review-gateway-admin")

# Keep the earlier migration guidance addressable for readers following published V links.
HISTORICAL = {"pv-cs", "pv-gr-mde-pre", "pv-gr-mde-win"}
SOURCES.update({
    "ignite-gateway": ("Microsoft Azure, Azure AI Gateway general availability", "https://techcommunity.microsoft.com/blog/IntegrationsonAzureBlog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644", "2026-11-17"),
    "ignite-apim": ("Microsoft Azure, API Management at Ignite", "https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194", "2026-11-17"),
    "ignite-a365": ("Microsoft Agent 365, Ignite announcements", "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753", "2026-11-17"),
    "apim-vnet-out": ("Microsoft Learn, outbound virtual network integration", "https://learn.microsoft.com/en-us/azure/api-management/integrate-vnet-outbound", None),
    "vs-hooks": ("Visual Studio Code, configure agent hooks", "https://code.visualstudio.com/docs/agent-customization/hooks", None),
    "studio-ga": ("Microsoft Copilot Studio, MCP general availability", "https://www.microsoft.com/en-us/copilot/blog/copilot-studio/model-context-protocol-mcp-is-now-generally-available-in-microsoft-copilot-studio/", "2025-05-29"),
    "studio-standard": ("Microsoft Learn, extend your agent with MCP", "https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp", None),
    "studio-copilot": ("Microsoft Learn, add an MCP server with the Microsoft Copilot harness", "https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/tools-add-mcp-server", None),
})
for _key, _source, _quote in [
    ("gateway-ga", "ignite-gateway", "general availability of Azure AI Gateway"),
    ("gateway-regions", "ignite-gateway", "available today in 17 Azure regions"),
    ("gateway-network", "ignite-gateway", "Private Link (preview) for inbound calls, VNet integration (preview) for private backends"),
    ("gateway-content", "ignite-gateway", "Screen prompts and responses with Azure AI Content Safety."),
    ("gateway-threat", "ignite-gateway", "Protection from poisoned tools (preview)"),
    ("apim-integration-ga", "ignite-apim", "The Microsoft Agent 365 integration with Azure API Management and Azure AI Gateway is now generally available"),
    ("a365-gateway-preview", "ignite-a365", "Azure AI Gateway and LiteLLM gateway support is in preview"),
    ("defender-windows-ga", "ignite-a365", "Now generally available on Windows, Defender inspects critical points in the agent loop"),
    ("apim-private", "apim-vnet-out", "The API Management instance can reach both public and network-isolated backend services."),
    ("apim-private-tiers", "apim-vnet-out", "APPLIES TO: Standard v2 | Premium v2"),
    ("vs-hook-preview", "vs-hooks", "Agent hooks is in preview"),
    ("studio-mcp-ga", "studio-ga", "general availability of MCP integration in Copilot Studio"),
    ("studio-standard", "studio-standard", "This article describes features used in agents or agent flows powered by the standard harness"),
    ("studio-copilot-preview", "studio-copilot", "Add a Model Context Protocol (MCP) server to your agent as a tool (Microsoft Copilot) (preview)"),
    ("acp-runtime", "pp-acp", "ACP operates as a runtime-only enforcement for that workload"),
    ("acp-virtual", "pp-acp", "For Copilot Studio virtual connectors that don't have a dedicated setting yet, continue using classic data policies."),
    ("acp-environment", "pp-acp", "on non-managed environments, the nonblockable connectors remain nonblockable"),
]:
    QUOTES.append((_key, _source, _quote))
    IDS[_key] = f"V{len(QUOTES)}"
PREVIEW_ONLY.difference_update(HISTORICAL | {"pv-aig-separate", "pv-res-change", "pv-res-date", "pv-res-removed", "pv-bearer",
                                            "pv-shared-cred", "pv-aig-comb", "pv-gr-mde-how", "pv-gr-mde-vs", "pv-gr-def-local", "review-def-local-sep"})
PREVIEW_ONLY.update({"gr-vs-hook", "gr-vs-hook-not", "vs-hook-preview", "gateway-network", "gateway-threat", "a365-gateway-preview", "studio-copilot-preview"})

SOURCES["review-apim-auth"] = ("Microsoft Learn, API Management authentication and authorization",
                              "https://learn.microsoft.com/en-us/azure/api-management/authentication-authorization-overview", "2025-09-25")
QUOTES.append(("review-key-weak", "review-apim-auth", "On its own, a subscription key isn't a strong form of authentication"))
IDS["review-key-weak"] = f"V{len(QUOTES)}"

SOURCES["apim-mcp-existing"] = ("Microsoft Learn, expose an existing MCP server in API Management",
                                "https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server", None)
SOURCES["cs-runtime"] = ("Microsoft Learn, agent runtime protection status in Copilot Studio",
                         "https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-agent-runtime-view", None)
for _key, _source, _quote in [
    ("def-a365-ga", "def-rt", "Agent 365 Tooling Servers (GA)"),
    ("def-migrate", "def-rt", "your blocking settings won't migrate when that experience retires on December 23, 2026."),
    ("def-recreate", "def-rt", "re-create and enable your blocking rules before December 23."),
    ("def-after", "def-rt", "After retirement, agents without an enabled blocking rule operate in audit mode, which generates security alerts without blocking actions."),
    ("def-harness", "def-rt", "Real-time protection for Copilot Studio agents is supported only for agents built using the standard agent harness."),
    ("cs-rt-blocked", "cs-runtime", "This component shows statistics on blocked prompt attacks, which are actively blocked by default."),
    ("cs-rt-published", "cs-runtime", "All published agents automatically have threat detection enabled and display the Active label."),
    ("cs-rt-types", "cs-runtime", "Potential threats are either direct or indirect."),
    ("aig-sku-deprecated", "aig-res", "As a consequence, the AI Gateway SKU in Azure API Management service is deprecated."),
    ("ttp-integration", "ga-launch", "Through the Microsoft Agent 365 integration, Microsoft Defender and Microsoft Purview inspect tool calls and results and block threats before an agent acts."),
    ("ttp-policy-mode", "aig-ttp", "You configure policy mode in Microsoft Defender and can't change it at the gateway."),
    ("fy-never-none", "fy-mcp", "never: No approval is required."),
    ("aig-own-apis", "ga-compare", "Dedicated AI Gateway portal, CLI, and management APIs."),
    ("byo-no-republish", "a365-byo", "You can't republish new versions of your remote MCP server during preview."),
    ("a365-apim-title", "apim-a365", "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"),
    ("def-disable", "def-rt", "first disable the existing onboarding"),
    ("apim-mcp-existing", "apim-mcp-existing", "For external MCP servers, API Management currently supports MCP server tools and resources, but it doesn't support MCP prompts."),
    ("m365-access-scope", "m365-manage", "Agent and plugin access controls which types of agents and plugins, including connectors and MCP servers, are available in your organization."),
]:
    if _key in IDS:
        raise ValueError(f"duplicate quote key: {_key}")
    QUOTES.append((_key, _source, _quote))
    IDS[_key] = f"V{len(QUOTES)}"
# Microsoft labels Defender protection for Agent 365 tool servers generally available.
PREVIEW_ONLY.difference_update({"pv-gr-def-a365", "pv-gr-def-unsup"})
PREVIEW_ONLY.update({"def-migrate", "def-recreate", "def-after", "def-harness", "ttp-integration", "ttp-policy-mode", "byo-no-republish", "a365-apim-title", "def-disable"})

# Release quotes from V336 on belong to the static page; the December block below owns V336 onward here.
_RELEASE = [row for row in RELEASE_QUOTES if int(RELEASE_IDS[row[0]][1:]) < 336]
QUOTES.extend(_RELEASE)
IDS.update({key: RELEASE_IDS[key] for key, _, _ in _RELEASE})

# 2026-12-01 statement review. Explicit ids start above the shared release block, so earlier V ids stay put.
_MS = "https://learn.microsoft.com/en-us/"
SOURCES.update({
    "apim-changelog": ("Azure API Management service changelog",
                       "https://github.com/Azure/API-Management/blob/main/changelogs/api-management-service.md", None),
    "apim-safety": ("Microsoft Learn, llm-content-safety policy reference", _MS + "azure/api-management/llm-content-safety-policy", "2026-08-19"),
    "apim-mcp-products": ("Microsoft Learn, govern MCP servers with API Management products", _MS + "azure/api-management/govern-mcp-server-products", None),
    "apim-mcp-monitor": ("Microsoft Learn, monitor MCP servers in API Management", _MS + "azure/api-management/monitor-mcp-servers", None),
    "fy-tool-controls": ("Microsoft Learn, govern tools in Microsoft Foundry (preview)", _MS + "azure/foundry/control-plane/govern-tools", None),
    "mde-discovery": ("Microsoft Learn, local AI agent discovery overview", _MS + "defender-endpoint/local-agent-discovery-overview", None),
    "mde-discover": ("Microsoft Learn, discover local AI agents", _MS + "defender-endpoint/discover-local-ai-agents", None),
    "mde-new": ("Microsoft Learn, what's new in Microsoft Defender for Endpoint", _MS + "defender-endpoint/whats-new-in-microsoft-defender-endpoint", None),
    "gh-teams": ("GitHub Docs, override managed settings for enterprise teams",
                 "https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/override-settings-for-teams", None),
    "a365-aigw": ("Microsoft Learn, govern tools with Microsoft Agent 365 in Azure AI Gateway", _MS + "azure/ai-gateway/agent-365", "2026-11-18"),
})
# These two pages moved; the old addresses redirect.
SOURCES["aig-ttp"] = ("Microsoft Learn, protect tool calls with tool threat protection in AI Gateway",
                      _MS + "azure/ai-gateway/policy-tool-threat", "2026-11-18")
SOURCES["def-rt"] = (SOURCES["def-rt"][0], _MS + "defender-xdr/security-for-ai/ai-agent-real-time-protection", "2026-11-23")
for _key, _date in {
    "apim-a365": "2026-10-06", "review-apim-auth": "2025-09-30", "aig-ov": "2026-11-18", "aig-con": "2026-11-18",
    "a365-tools": "2026-11-19", "mde-rt": "2026-11-20", "pp-acp-api": "2026-11-21", "fy-hosted": "2026-11-21",
    "a365-admin-tools": "2026-11-25", "a365-ov": "2026-11-26", "m365-fed": "2026-11-30", "a365-gw": "2026-11-16",
    "cs-tools": "2026-11-27",
}.items():
    SOURCES[_key] = (SOURCES[_key][0], SOURCES[_key][1], _date)

_DECEMBER = [
    ("cs-apim-ga", "apim-changelog", "Content safety for MCP and A2A (GA)"),
    ("cs-apim-scope", "apim-changelog", "policy now supports MCP and A2A traffic in addition to LLM traffic, including MCP tool-call arguments, MCP response text, A2A message text parts, and streaming MCP/A2A SSE responses."),
    ("log-payload-off", "apim-changelog", "Payload logging remains off by default."),
    ("cs-apim-mcp", "apim-safety", "The policy can also enforce content safety checks on requests or responses for MCP tools or A2A Agent APIs managed in API Management."),
    ("cs-apim-config", "apim-safety", "Configure the policy in the inbound section to check requests and in the outbound section to check responses."),
    ("cs-apim-resource", "apim-safety", "An Azure AI Content Safety resource."),
    ("cs-apim-attack", "apim-safety", "check content for user attacks. Otherwise, skip this check."),
    ("cs-apim-category", "apim-safety", "A list of category elements that specify settings for blocking requests when the category is detected."),
    ("cs-apim-blocklist", "apim-safety", "A list of blocklist id elements from the Azure AI Content Safety instance for which detection causes the request to be blocked."),
    ("cs-apim-stream", "apim-safety", "For streaming responses, the stream handler buffers events in a sliding window and, if a content safety violation is detected, stops forwarding further events to the client. A 403 error isn't returned in this case."),
    ("cs-apim-limit", "apim-safety", "If the request or response exceeds the character limit of Azure AI Content Safety, the policy returns a 403 error."),
    ("cs-apim-tiers", "apim-safety", "APPLIES TO: Developer | Basic | Basic v2 | Standard | Standard v2 | Premium | Premium v2"),
    ("a365-read", "apim-a365", "Read Azure API Management resources."),
    ("a365-discover", "apim-a365", "Discover supported resources in existing and future tenant subscriptions."),
    ("a365-app-only", "apim-a365", "After you grant consent, governance operations run under Microsoft Agent 365's app-only identity. Individual Microsoft Agent 365 administrators don't need separate Azure permissions to perform actions over AI assets in the gateway."),
    ("fy-tc-scope", "fy-tool-controls", "Use Azure Policy in Microsoft Foundry to govern saved toolbox configurations and prompt agents without the Microsoft Copilot harness. Use project tool controls to restrict runtime tool use."),
    ("fy-tc-deny", "fy-tool-controls", "The Deny effect blocks noncompliant create or update operations. Audit reports noncompliance without blocking those operations."),
    ("fy-tc-runtime", "fy-tool-controls", "Project tool controls are stored in the project's properties.toolControls property and restrict runtime tool use. Set defaultAction to Deny and list the permitted tools in allowedTools"),
    ("fy-tc-entry", "fy-tool-controls", "Each MCP entry must specify exactly one of serverUrl or connectorId"),
    ("fy-tc-firewall", "fy-tool-controls", "Treat these controls as restrictions on tools processed by Foundry, not as a network firewall."),
    ("mde-mcp", "mde-discovery", "Microsoft Defender can also discover local and remote MCP server configurations associated with these agents."),
    ("mde-incomplete", "mde-discovery", "Local AI agent discovery isn't a complete inventory of installed software."),
    ("mde-av", "mde-discover", "MCP server configuration discovery still requires antivirus active mode and real-time protection."),
    ("mde-plan", "mde-discover", "Microsoft Defender for Endpoint Plan 2 is the minimum license for local AI agent discovery."),
    ("mde-mac-preview", "mde-discover", "The macOS extension entries remain in preview."),
    ("mde-onboarded", "mde-new", "Discover supported local AI agents and their configured MCP servers on onboarded Windows and macOS devices, and investigate them in the AI agent inventory and advanced hunting."),
    ("mde-wsl-preview", "mde-new", "Discovery in WSL remains in preview."),
    ("vs-url-trust", "vs-appr", "Approving the request doesn't mean you trust the content the site returns."),
    ("vs-harness", "vs-appr", "The available controls depend on the agent harness selected for your session, not the model."),
    ("vs-claude-modes", "vs-appr", "These modes are specific to the Claude harness, rather than the Copilot permission levels described above."),
    ("ttp-prereq", "aig-ttp", "An AI Gateway instance. An MCP server configured in the gateway. Microsoft Defender or Microsoft Purview license. Permission to manage policies on the gateway."),
    ("ttp-eval-fail", "aig-ttp", "A denial, timeout, token-exchange failure, malformed verdict, or unavailable evaluator fails closed."),
    ("ttp-admin-tier", "a365-gw", "This protection requires the AI Gateway tier in Azure API Management and a delegated Microsoft Entra ID user token."),
    ("log-global", "apim-mcp-existing", "If you enable diagnostic logging through Application Insights or Azure Monitor at the global scope (all APIs) for your API Management instance, set the Number of payload bytes to log setting for Frontend Response to 0."),
    ("log-body", "apim-mcp-existing", "Don't access the response body by using the context.Response.Body variable within MCP server policies."),
    ("log-body-product", "apim-mcp-products", "Don't access context.Response.Body from policies attached to product with bound MCP servers."),
    ("log-appi", "apim-mcp-monitor", "An Application Insights resource linked to your API Management instance."),
    ("log-requests", "apim-mcp-monitor", "For every MCP request, API Management writes an Application Insights requests row with MCP-specific dimensions and sets the standard duration field."),
    ("log-trace", "apim-mcp-monitor", "To capture data that's not in the built-in schema - for example, a custom x-agent-id header, a JWT claim, or a correlation ID - use the trace policy at the scope of the MCP server"),
    ("aig-key-wide", "aig-con", "Runtime API keys grant gateway-wide access."),
    ("def-auto-onboard", "def-rt", "Automatic tenant-level onboarding begins rolling out in public preview on November 22, 2026, for supported Copilot Studio agents in tenants with Security for AI agents enabled."),
    ("def-exempt", "def-rt", "To exempt specific agents from the rule, choose the agents to exclude."),
    ("m365-eu", "m365-net", "When configuring the firewall allow list for an EU-region MCP server, use the EU static egress IP address list (JSON)"),
    ("gh-cli-nocache", "gh-deploy", "In Copilot CLI, if a request for server-managed settings fails and no cached response is available, the server-managed policy is unavailable for that session."),
    ("gh-actions-only", "gh-ref", "However, currently, some interfaces can only run on GitHub Actions (such as assigning an issue to Copilot or mentioning @Copilot in a pull request)."),
    ("gh-all-clients", "gh-deploy", "Applies to all clients, including Copilot cloud agent."),
    ("gh-overridable", "gh-teams", "To let enterprise teams replace an enterprise default, mark the key as overridable in managed-settings.json"),
    ("vs-harness-off", "vs-ai-set", "By default, the Claude and Codex harness integrations in VS Code are disabled while Copilot enterprise-managed settings apply."),
    ("vs-harness-nomcp", "vs-ai-set", "Claude and Codex sessions run without Copilot's managed permission, sandbox, MCP, and plugin controls."),
    ("cs-tools-standard", "cs-tools", "This article describes features used in agents or agent flows powered by the standard harness"),
    ("aigw-static", "a365-aigw", "To enable tool-level controls from Microsoft Agent 365, ensure each MCP server has a static list of allowed tools configured"),
    ("aigw-block", "a365-aigw", "Tool-level control lets an organization block selected tools without disabling the entire server."),
    ("aigw-applies", "a365-aigw", "This document applies to AI Gateway."),
]
for _number, (_key, _source, _quote) in enumerate(_DECEMBER, 336):
    if _key in IDS or f"V{_number}" in IDS.values():
        raise ValueError(f"duplicate quote key or id: {_key}")
    QUOTES.append((_key, _source, _quote))
    IDS[_key] = f"V{_number}"
PREVIEW_ONLY.update({"fy-tc-scope", "fy-tc-deny", "fy-tc-runtime", "fy-tc-entry", "fy-tc-firewall",
                     "mde-mac-preview", "mde-wsl-preview", "def-auto-onboard", "ttp-admin-tier", "ttp-prereq",
                     "ttp-eval-fail", "aigw-static", "aigw-block", "aigw-applies"})
