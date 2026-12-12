# VS Code extensions as an initial attack vector

Reviewed 12 December 2026. A confirmed case requires evidence linking a malicious extension to the first unauthorized access on a particular device or account. This includes VS Code extensions installed in compatible editors such as Cursor.

## 1. Confirmed organizational breaches

Three organizations traced a breach to an extension. The dates refer to the first documented misuse of access at each organization.

| Organization | Initial access and distribution | Confirmed impact |
|---|---|---|
| **GitHub** (18 May 2026) | An automatic update from Visual Studio Marketplace installed Nx Console `nrwl.angular-console` version `18.95.0` (CVE-2026-48027) on an employee’s laptop. It stole a GitHub CLI OAuth token. The release was available for about 18 minutes on that marketplace and 36 minutes on Open VSX. [Nx postmortem](https://nx.dev/blog/nx-console-v18-95-0-postmortem) | The attacker copied **about 4,300 internal repositories**, extracted secrets through workflows in 11 repositories and queried GitHub’s internal API and Slack. The copied data included a GitHub Enterprise Server update signing key and limited customer-provided operational and contact information. GitHub found no evidence of access to customer repositories. It rotated the key, paused deployments for about eight hours and identified a second affected device. [GitHub final report](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/) |
| **Red Hat** (29 May 2026) | A malicious VS Code extension compromised a developer’s GitHub account. Red Hat disclosed when the attacker used the account but left the installation date, extension identity and distribution channel unspecified. [Red Hat bulletin](https://access.redhat.com/security/vulnerabilities/RHSB-2026-006) | The attacker changed code and configuration files in RedHatInsights repositories. The trusted publishing workflow distributed credential-stealing malware through **32 npm packages across more than 90 versions** under `@redhat-cloud-services`. Red Hat found no affected product builds, releases or managed cloud services. [Microsoft investigation](https://www.microsoft.com/en-us/security/blog/2026/06/02/preinstall-persistence-inside-red-hat-npm-miasma-credential-stealing-campaign/) |
| **OVHcloud CLI** (19 October 2026) | A developer installed `color-picker-universal` version `2.8.91` on a personal MacBook on 20 October 2025. OVHcloud linked the extension to GlassWorm. The installation source is unknown. | Nearly a year later, the attacker used stolen keys to replace GitHub release binaries for **five CLI versions**, `v0.11.0` through `v0.15.0`. OVHcloud confirmed that the source code and internal build systems were unaffected. [OVHcloud advisory and root cause](https://github.com/ovh/ovhcloud-cli/security/advisories/GHSA-862f-55f5-vmvw#root-cause) |

## 2. Confirmed individual compromises

Both developers installed counterfeit Solidity extensions from Open VSX in Cursor. The loss amounts come from the affected developers.

| Incident | Evidence of initial access | Reported loss |
|---|---|---|
| **Solidity Language** (reported June 2025, disclosed 10 July) | Kaspersky found `solidityai.solidity` version `1.0.9` on the developer’s disk image and identified ScreenConnect, Quasar and PureLogs on the system. The listing showed about 54,000 downloads. A separate lookalike from publisher `juanbIanco` showed about two million. [Kaspersky forensic investigation](https://securelist.com/open-source-package-for-cursor-ai-turned-into-a-crypto-heist/116908/) | **About $500,000** in cryptocurrency. |
| **Zak Cole** (August 2025) | Cole reported that he installed `contractshark.solidity-lang` on 7 August. After he opened his project, the extension read his local `.env` file and sent his private key to the attacker. [Cole’s firsthand account](https://threadreaderapp.com/thread/1955265807807545763.html) | The attacker drained a testing wallet holding **a few hundred dollars in ETH**. Cole kept his primary holdings on hardware wallets. [Cointelegraph](https://cointelegraph.com/news/core-ethereum-devs-crypto-wallet-drained-ai-extension) |

## 3. Confirmed multi-victim campaigns

**GlassWorm (2025 to 2026)** spread through malicious extensions on Visual Studio Marketplace and Open VSX, as well as through GitHub, npm and PyPI. Koi found harvested credentials on attacker infrastructure linked to victims across several continents, including an unnamed Middle Eastern government entity. [Koi investigation](https://www.paloaltonetworks.com/blog/security-operations/glassworm-evolution/)

On 30 January 2026, four established Open VSX extensions from publisher `oorzc` received malicious updates containing the GlassWorm loader. Socket attributed the releases to a suspected compromise of the publisher’s credentials. [Socket investigation](https://socket.dev/blog/glassworm-loader-hits-open-vsx-via-suspected-developer-account-compromise)

CrowdStrike traced the poisoning of **more than 300 GitHub repositories** to credentials stolen in earlier GlassWorm infections. The initial route into each account remains unknown. The [OVHcloud case](#1-confirmed-organizational-breaches) documents one specific extension installation. CrowdStrike and its partners disrupted the botnet on 26 May 2026. [CrowdStrike takedown report](https://www.crowdstrike.com/en-us/blog/inside-crowdstrike-takedown-of-a-developer-targeting-botnet/)

## 4. Malicious extension distribution

Investigators verified malicious releases in these campaigns. The reports give no reliable count of downstream compromises. Download figures and estimates of potential exposure measure distribution.

| Campaign | What investigators established |
|---|---|
| **Solidity and Zoom impersonation** (October 2024) | ReversingLabs linked **18 packages** to a campaign that used fake Solidity tools and Zoom extensions on Visual Studio Marketplace to download malware. Some listings displayed inflated installation counts and fabricated reviews. [ReversingLabs investigation](https://www.reversinglabs.com/blog/a-new-playground-malicious-campaigns-proliferate-from-vscode-to-npm) |
| **Trojanized VS Code extensions** (February to December 2025) | ReversingLabs identified **19 extensions** on Visual Studio Marketplace with malicious code in bundled dependencies. Most disguised a malicious archive as a PNG image. Researchers discovered the campaign on 2 December and traced its activity back to February. [ReversingLabs analysis](https://www.reversinglabs.com/blog/malicious-vs-code-fake-image) |
| **MUT-9332** (April and May 2025) | Three Solidity extensions on Visual Studio Marketplace delivered Windows malware targeting cryptocurrency credentials. Datadog estimated fewer than 50 downloads in total for `solaibot`, `among-eth` and `blankebesxstnion` before removal. [Datadog investigation](https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions/) |
| **Fake ClawdBot Agent** (27 January 2026) | Aikido found a working AI coding assistant on Visual Studio Marketplace that silently installed ScreenConnect on Windows, giving the operator a way to access the workstation remotely. [Aikido analysis](https://www.aikido.dev/blog/fake-clawdbot-vscode-extension-malware) |
| **Trivy** (27 February 2026) | Aqua confirmed that version `1.8.12` on Open VSX contained code designed to use a local AI coding agent to collect and transmit sensitive information. [Aqua advisory](https://github.com/aquasecurity/trivy-vscode-extension/security/advisories/GHSA-8mr6-gf9x-j8qg) |
| **Checkmarx** (23 March 2026) | Attackers published malicious builds of `checkmarx.ast-results` version `2.53.0` and `checkmarx.cx-dev-assist` version `1.7.0` on Open VSX. Checkmarx advised customers to assess any version downloaded from that registry during the affected window. [Checkmarx incident report](https://checkmarx.com/blog/ongoing-security-updates/) |
| **Counterfeit Solidity extension in TRAE** (18 July 2026) | SlowMist verified that TRAE still served `juannegro.solidity` version `0.0.189` after Open VSX removed it. The extension ran at IDE startup and could deliver a backdoor on Windows, macOS and Linux. [SlowMist investigation](https://slowmist.medium.com/threat-intelligence-on-chain-backdoor-in-a-malicious-trae-extension-0d913cbf1f56) |
| **Open VSX Evil Twins** (26 July to 1 August 2026) | Manifold Security identified **77 counterfeit extensions** that copied legitimate listings and sent system information to a shared domain. Of these, **19** also sent Git remote URLs, commit email addresses and continuous integration project identifiers. [Manifold Security investigation](https://www.manifold.security/blog/open-vsx-evil-twin-extensions) |
| **Tampered Claude Code extension in Cursor** (29 October 2026) | Cursor estimated that **up to 5,000 users** may have received modified builds of `anthropic.claude-code` versions `2.1.312` and `2.1.313` from its marketplace cache over about 11 hours. [Cursor incident report](https://cursor.com/blog/security-incident-update) When loaded, the malware added an SSH key, installed persistence and sent host details even where enabling SSH failed. The number of successful remote logins is unknown. [Cursor security notice](https://cursor.com/blog/claude-code-extension-security-notice) · [Microsoft analysis](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) |

## 5. Exclusions and unsuccessful attacks

The [malicious releases](#4-malicious-extension-distribution) could expose developers downstream. The publishers’ own investigations identified different entry points.

- **Checkmarx** traced the March 2026 intrusion to credentials exposed in the upstream Trivy supply-chain attack. [Checkmarx incident report](https://checkmarx.com/blog/ongoing-security-updates/)
- **Nx** traced the publishing credential theft to a contributor’s installation of the malicious npm package `@tanstack/zod-adapter` on 11 May 2026, seven days before the [GitHub breach](#1-confirmed-organizational-breaches). [Nx postmortem](https://nx.dev/blog/nx-console-v18-95-0-postmortem)
- **Cursor** traced its October 2026 intrusion to an access key exposed by Fireworks. The attacker later used another stolen credential to alter the marketplace cache. [Cursor incident report](https://cursor.com/blog/security-incident-update)

Other cases fall outside the scope because of the execution mechanism or the outcome.

- **Contagious Interview workspace tasks.** In the cases Jamf examined, opening a trusted repository triggered a task defined in `.vscode/tasks.json`. This exclusion applies only to that technique. [Jamf Threat Labs](https://www.jamf.com/blog/threat-actors-expand-abuse-of-visual-studio-code/)
- **Amazon Q Developer for VS Code** (July 2025). AWS found that version `1.84` shipped with malicious code. A syntax error prevented it from executing and changing customer environments or services. [AWS security bulletin](https://aws.amazon.com/security/security-bulletins/AWS-2025-015/)
- **Material Theme** (February to March 2025). Microsoft reinstated the themes and publisher account after determining that the flagged code was benign. [Reinstatement report](https://www.bleepingcomputer.com/news/microsoft/microsoft-apologizes-for-removing-vscode-extensions-used-by-millions/amp/)
