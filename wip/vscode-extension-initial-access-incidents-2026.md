# VS Code extensions as an initial attack vector

Reviewed 12 December 2026. A VS Code extension counts as the initial attack vector when it gives an attacker the first unauthorized access to a device or account. This includes extensions installed in compatible editors such as Cursor.

## 1. Confirmed breaches

Investigators linked a malicious extension to initial access and documented how the attacker used that access.

<a name="1-confirmed-organizational-breaches"></a>

### Organizational breaches

The dates mark the first documented misuse of access at each of the three organizations.

| Organization | Initial access and distribution | Confirmed impact |
|---|---|---|
| **GitHub** (18 May 2026) | An automatic update from Visual Studio Marketplace installed Nx Console `nrwl.angular-console` version `18.95.0` (CVE-2026-48027) on an employee’s laptop. It stole a GitHub CLI OAuth token. The release was available for about 18 minutes on that marketplace and 36 minutes on Open VSX. [Nx postmortem](https://nx.dev/blog/nx-console-v18-95-0-postmortem) | The attacker copied **about 4,300 internal repositories**, extracted secrets through workflows in 11 repositories and queried GitHub’s internal API and Slack. The copied data included a GitHub Enterprise Server update signing key and limited customer-provided operational and contact information. GitHub found no evidence of access to customer repositories. It rotated the key, paused deployments for about eight hours and identified a second affected device. [GitHub final report](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/) |
| **Red Hat** (29 May 2026) | A malicious VS Code extension compromised a developer’s GitHub account. Red Hat disclosed when the attacker used the account but left the installation date, extension identity and distribution channel unspecified. [Red Hat bulletin](https://access.redhat.com/security/vulnerabilities/RHSB-2026-006) | The attacker changed code and configuration files in RedHatInsights repositories. The trusted publishing workflow distributed credential-stealing malware through **32 npm packages across more than 90 versions** under `@redhat-cloud-services`. Red Hat found no affected product builds, releases or managed cloud services. [Microsoft investigation](https://www.microsoft.com/en-us/security/blog/2026/06/02/preinstall-persistence-inside-red-hat-npm-miasma-credential-stealing-campaign/) |
| **OVHcloud CLI** (19 October 2026) | A developer installed `color-picker-universal` version `2.8.91` on a personal MacBook on 20 October 2025. OVHcloud linked the extension to GlassWorm. The installation source is unknown. | In March 2026, several of the developer’s personal repositories were compromised. In October, the attacker used stolen keys to replace GitHub release binaries for **five CLI versions**, `v0.11.0` through `v0.15.0`. OVHcloud confirmed that the source code and internal build systems were unaffected. [OVHcloud advisory and root cause](https://github.com/ovh/ovhcloud-cli/security/advisories/GHSA-862f-55f5-vmvw#root-cause) |

<a name="2-confirmed-individual-compromises"></a>

### Solidity Language wallet theft

In June 2025, a developer reported losing **about $500,000** in cryptocurrency after installing a counterfeit Solidity extension from Open VSX in Cursor. Kaspersky found `solidityai.solidity` version `1.0.9` on the developer’s disk image and traced the theft of wallet passphrases to malware the extension installed. The investigators identified ScreenConnect, Quasar and PureLogs. The listing showed about 54,000 downloads, a figure Kaspersky considered likely inflated. A separate lookalike from publisher `juanbIanco` showed about two million. [Kaspersky forensic investigation, 10 July 2025](https://securelist.com/open-source-package-for-cursor-ai-turned-into-a-crypto-heist/116908/)

## 2. Confirmed endpoint compromises

### Tampered Claude Code extension in Cursor

On 29 October 2026, Cursor’s marketplace cache served modified builds of `anthropic.claude-code` versions `2.1.312` and `2.1.313` for about 11 hours. Cursor estimated that **up to 5,000 users** may have received a tampered copy. The malicious builds never reached Open VSX or Visual Studio Marketplace. [Cursor incident report](https://cursor.com/blog/security-incident-update) · [Microsoft analysis](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/)

On 29 and 30 October, Expel observed the malicious extension running on **four Macs, one at each of four customers**. On one Mac, malicious activity began about eight hours after Cursor removed the builds. A background process kept connecting to the attacker’s server through an SSH tunnel for nearly ten hours. Expel observed no remote login through the tunnel. [Expel investigation](https://expel.com/blog/blog-fake-claude-code-extension-cursor-ssh-backdoor/)

Even when the malware failed to enable remote login, it could still add an SSH key, establish persistence and transmit host details. [Cursor security notice](https://cursor.com/blog/claude-code-extension-security-notice)

## 3. Reported compromises

These accounts come from victims, witnesses or people assisting with recovery. The available evidence does not independently establish the extension as the entry point.

| Incident | Reported sequence and limits of the evidence |
|---|---|
| **Zak Cole** (August 2025) | Cole said he installed `contractshark.solidity-lang` from Open VSX in Cursor on 7 August. He reported that the extension read his project’s `.env` file and sent his private key to the attacker. On 10 August the attacker drained a testing wallet holding **a few hundred dollars in ETH**. Cole kept his primary holdings on hardware wallets. [Cole’s firsthand account](https://threadreaderapp.com/thread/1955265807807545763.html) · [Cointelegraph](https://cointelegraph.com/news/core-ethereum-devs-crypto-wallet-drained-ai-extension) |
| **Polkadot wallet** (reported 14 January 2026) | Someone helping the victim recover funds attributed the theft of wallet seed phrases and available funds to GlassWorm. The [recovery account](https://forum.polkadot.network/t/if-you-got-hacked/16704) names no extension. [Community comments](https://www.reddit.com/r/Polkadot/comments/1qkn5cq/security_headsup_for_the_polkadot_community/) disagree over whether the extension was CodeJoy or `color-picker-universal` version `2.8.91`. |
| **Epic Party Games** (8 September 2026) | A co-owner reported that a prospective client asked the owner to install BadgerPosts (`badginlnn.badgerposts`). The team lost control of its Roblox community during the call. The co-owner cited witness accounts and timing. No forensic analysis established what the extension did. [Developer report](https://devforum.roblox.com/t/urgent-roblox-groups-are-being-stolen-and-rebranded-as-pixel-studios/4861826) |
| **Dreamora Studios** (26 October 2026) | A co-owner reported that purported recruiters persuaded the owner to install MarkersBoard - Task Manager. The team then lost control of its Roblox group and two games, and someone accessed the owner’s Discord account. The report does not establish how the attacker gained access. [Co-owner’s account](https://devforum.roblox.com/t/need-robloxes-help-restoring-group-ownership-fake-%E2%80%9Cgame-studio%E2%80%9D-recruiters-are-hijacking-dev-accounts-through-vs-code-live-share/4965331) |

## 4. Malicious extension distribution

Researchers verified the malicious releases in these campaigns. Download counts can include repeat downloads or inflated totals and cannot establish how many devices were compromised.

| Campaign | What investigators established |
|---|---|
| **Prettiest Java, Theme Darcula dark and Python-VSCode** (reported May 2023) | Check Point found three extensions on Visual Studio Marketplace. The first searched for local secrets, the second sent system information to a remote server and the third contained code consistent with a shell injector. [Check Point analysis](https://blog.checkpoint.com/securing-the-cloud/malicious-vscode-extensions-with-more-than-45k-downloads-steal-pii-and-enable-backdoors/) |
| **Solidity and Zoom impersonation** (October 2024) | ReversingLabs linked **18 packages** to a campaign that used fake Solidity tools and Zoom extensions on Visual Studio Marketplace to download malware. Some listings displayed inflated installation counts and fabricated reviews. [ReversingLabs investigation](https://www.reversinglabs.com/blog/a-new-playground-malicious-campaigns-proliferate-from-vscode-to-npm) |
| **Trojanized VS Code extensions** (February to December 2025) | ReversingLabs identified **19 extensions** on Visual Studio Marketplace with malicious code in bundled dependencies. Most disguised a malicious archive as a PNG image. Researchers discovered the campaign on 2 December and traced its activity back to February. [ReversingLabs analysis](https://www.reversinglabs.com/blog/malicious-vs-code-fake-image) |
| **Cryptocurrency mining** (April 2025) | Ten counterfeit development tools on Visual Studio Marketplace installed the XMRig Monero miner on Windows. Datadog attributed this campaign and the April and May 2025 Solidity campaign to the same actor, MUT-9332. [Campaign report](https://www.bleepingcomputer.com/news/security/malicious-vscode-extensions-infect-windows-with-cryptominers/) · [Datadog attribution](https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions/) |
| **MUT-9332** (April and May 2025) | Three Solidity extensions on Visual Studio Marketplace delivered Windows malware targeting cryptocurrency credentials. Datadog estimated fewer than 50 downloads in total for `solaibot`, `among-eth` and `blankebesxstnion` before removal. [Datadog investigation](https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions/) |
| **ETHcode** (June 2025) | A pull request added the malicious dependency `keythereum-utils` to the established extension `7finney.ethcode`. Version `0.5.0` could download and run a script on Windows. Version `0.5.1` removed the dependency. [ReversingLabs investigation](https://www.reversinglabs.com/blog/malicious-pull-request-infects-vscode-extension) |
| **WhiteCobra** (reported September 2025) | Koi identified **24 malicious extensions** across Visual Studio Marketplace and Open VSX and linked the campaign to [Zak Cole’s reported loss](#3-reported-compromises). [Reporting on Koi’s investigation](https://www.bleepingcomputer.com/news/security/whitecobra-floods-vscode-market-with-crypto-stealing-extensions/) |
| **Fake ClawdBot Agent** (27 January 2026) | Aikido found a working AI coding assistant on Visual Studio Marketplace that silently installed ScreenConnect on Windows, giving the operator a way to access the workstation remotely. [Aikido analysis](https://www.aikido.dev/blog/fake-clawdbot-vscode-extension-malware) |
| **Trivy** (27 February 2026) | Aqua confirmed that version `1.8.12` on Open VSX contained code designed to use a local AI coding agent to collect and transmit sensitive information. [Aqua advisory](https://github.com/aquasecurity/trivy-vscode-extension/security/advisories/GHSA-8mr6-gf9x-j8qg) |
| **Checkmarx** (23 March 2026) | Attackers published malicious builds of `checkmarx.ast-results` version `2.53.0` and `checkmarx.cx-dev-assist` version `1.7.0` on Open VSX. Checkmarx advised customers to assess any version downloaded from that registry during the affected window. [Checkmarx incident report](https://checkmarx.com/blog/ongoing-security-updates/) |
| **Checkmarx** (22 April 2026) | A second wave reached both Visual Studio Marketplace and Open VSX. Checkmarx identified malicious releases of `checkmarx.ast-results` (tags `2.63` and `2.66`) and `checkmarx.cx-dev-assist` (tags `1.17` and `1.19`). On activation, the extensions downloaded and ran code designed to steal credentials. [Checkmarx incident report](https://checkmarx.com/blog/ongoing-security-updates/) · [Socket analysis](https://socket.dev/blog/checkmarx-supply-chain-compromise) |
| **SaassyCode** (27 and 30 May 2026) | Knostic identified ManageRBLX and TrelloBlox on Visual Studio Marketplace. Both downloaded and ran remote scripts on Windows when VS Code started. [Knostic investigation](https://www.knostic.ai/blog/new-vs-code-extensions-attack-campaign-saassycode-managerblx-trelloblox) |
| **Heyheyhey** (3 to 5 June 2026) | Six extensions posing as project boards for Roblox developers appeared on Visual Studio Marketplace. All six fetched and ran a script from the same GitHub repository. [Yeeth Security analysis, 18 August 2026](https://yeethsecurity.com/blog/2026-08-18-Heyheyhey-Roblox-Dropper) |
| **Counterfeit Solidity extension in TRAE** (18 July 2026) | SlowMist verified that TRAE still served `juannegro.solidity` version `0.0.189` after Open VSX removed it. The extension ran at IDE startup and could deliver a backdoor on Windows, macOS and Linux. [SlowMist investigation](https://slowmist.medium.com/threat-intelligence-on-chain-backdoor-in-a-malicious-trae-extension-0d913cbf1f56) |
| **Open VSX Evil Twins** (26 July to 1 August 2026) | Manifold Security identified **77 counterfeit extensions** that copied legitimate listings and sent system information to a shared domain. Of these, **19** also sent Git remote URLs, commit email addresses and continuous integration project identifiers. [Manifold Security investigation](https://www.manifold.security/blog/open-vsx-evil-twin-extensions) |

<a name="3-confirmed-multi-victim-campaigns"></a>

### GlassWorm across multiple distribution channels

**GlassWorm (2025 to 2026)** spread through malicious extensions on Visual Studio Marketplace and Open VSX, as well as through GitHub, npm and PyPI. Koi found harvested credentials on attacker infrastructure linked to victims across several continents, including an unnamed Middle Eastern government entity. [Koi investigation](https://www.paloaltonetworks.com/blog/security-operations/glassworm-evolution/)

On 30 January 2026, four established Open VSX extensions from publisher `oorzc` received malicious updates containing the GlassWorm loader. Socket attributed the releases to a suspected compromise of the publisher’s credentials. [Socket investigation](https://socket.dev/blog/glassworm-loader-hits-open-vsx-via-suspected-developer-account-compromise)

CrowdStrike traced the poisoning of **more than 300 GitHub repositories** to credentials stolen in earlier GlassWorm infections. The repository count cannot establish how many infections began with extensions. [OVHcloud](#organizational-breaches) documented one such installation. CrowdStrike and its partners disrupted the botnet on 26 May 2026. [CrowdStrike takedown report](https://www.crowdstrike.com/en-us/blog/inside-crowdstrike-takedown-of-a-developer-targeting-botnet/)

## 5. Exclusions and unsuccessful attacks

These publishers traced the intrusions into their own systems to credentials stolen before the malicious extensions reached customers.

- **Checkmarx** traced the March 2026 intrusion to credentials exposed in the upstream Trivy supply-chain attack. [Checkmarx incident report](https://checkmarx.com/blog/ongoing-security-updates/)
- **Nx** traced the publishing credential theft to a contributor’s installation of the malicious npm package `@tanstack/zod-adapter` on 11 May 2026, seven days before the [GitHub breach](#organizational-breaches). [Nx postmortem](https://nx.dev/blog/nx-console-v18-95-0-postmortem)
- **Cursor** traced its October 2026 intrusion to an access key exposed by Fireworks. The attacker later used another stolen credential to alter the [marketplace cache](#tampered-claude-code-extension-in-cursor). [Cursor incident report](https://cursor.com/blog/security-incident-update)

Other cases fall outside the scope because of the execution mechanism or the outcome.

- **Contagious Interview workspace tasks.** In the cases Jamf examined, opening a trusted repository triggered a task defined in `.vscode/tasks.json`. This exclusion applies only to that technique. [Jamf Threat Labs](https://www.jamf.com/blog/threat-actors-expand-abuse-of-visual-studio-code/)
- **Amazon Q Developer for VS Code** (July 2025). AWS found that version `1.84` shipped with malicious code. A syntax error prevented it from executing and changing customer environments or services. [AWS security bulletin](https://aws.amazon.com/security/security-bulletins/AWS-2025-015/)
- **Material Theme** (February to March 2025). Microsoft reinstated the themes and publisher account after determining that the flagged code was benign. [Reinstatement report](https://www.bleepingcomputer.com/news/microsoft/microsoft-apologizes-for-removing-vscode-extensions-used-by-millions/amp/)
