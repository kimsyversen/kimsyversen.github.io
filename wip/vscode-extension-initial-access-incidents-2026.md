# VS Code extension incidents: confirmed initial access

Reviewed 11 December 2026. Confirmed cases trace initial access on a victim’s device or account to a malicious VS Code extension, including extensions installed in compatible editors. Campaigns with evidence of malicious distribution but no verified downstream victim count appear separately.

## 1. Confirmed organizational breaches (2026)

Named organizations whose primary incident disclosure confirms a malicious VS Code extension as the initial access vector into the organization.

| Incident | What actually happened | Confirmed impact and consequences | Extension distribution channel | Sources |
|---|---|---|---|---|
| **GitHub (Nx Console)** (18 May 2026) | A compromised update to `nrwl.angular-console` (`v18.95.0`, `CVE-2026-48027`) automatically installed on a GitHub employee's workstation and stole a GitHub CLI OAuth token. Attackers subsequently compromised automation identities and CI/CD workflows. | **Approximately 4,300 GitHub-internal repositories exfiltrated.** GitHub found one additional affected device during its fleet search. Secrets extracted through workflows in 11 internal repositories. Private GitHub Enterprise Server update-package signing key exposed and rotated. Internal APIs and Slack queried via stolen bot tokens. Limited customer-provided operational and administrative information (including business contact details stored in internal repositories) exposed. Production deployments suspended for eight hours (20 to 21 May) during remediation. No evidence of unauthorized access to customer-hosted repositories. | Published to Microsoft Visual Studio Marketplace (~18 min) and Open VSX (~36 min); employee endpoint auto-updated from Visual Studio Marketplace | [GitHub final incident report](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/) · [Nx postmortem](https://nx.dev/blog/nx-console-v18-95-0-postmortem) |
| **Red Hat (Miasma)** (account used 29 May 2026) | A malware-containing VS Code extension compromised a developer's GitHub account, allowing attackers to push unauthorized commits into `RedHatInsights` repositories, alter local configuration files to infect other developers opening those directories, and trigger OIDC trusted publishing pipelines. | **Compromised user and automation credentials, unauthorized source code modifications, and compromise of npm release integrity.** Multi-stage credential-stealing malware (`preinstall` hook) distributed through 32 `@redhat-cloud-services` npm packages across more than 90 versions (96 versions total) with valid OIDC provenance. No affected packages entered Red Hat product builds, releases, or managed cloud services. | Undisclosed | [Red Hat security bulletin](https://access.redhat.com/security/vulnerabilities/RHSB-2026-006) · [Microsoft investigation](https://www.microsoft.com/en-us/security/blog/2026/06/02/preinstall-to-persistence-inside-the-red-hat-npm-miasma-credential-stealing-campaign/) |
| **OVHcloud CLI** (19 October 2026) | OVHcloud traced the compromise to a developer who installed `color-picker-universal` version `2.8.91` on a personal MacBook on 20 October 2025. The attacker later used stolen keys to replace CLI release binaries on GitHub. | Five releases, `v0.11.0` through `v0.15.0`, served malicious binaries during the replacement window. The source code and internal build systems were unaffected. | Installation source undisclosed | [OVHcloud advisory and root cause](https://github.com/ovh/ovhcloud-cli/security/advisories/GHSA-862f-55f5-vmvw#root-cause) |

## 2. Multi-project supply-chain worm compromises (2025–2026)

Campaign-wide evidence of credential theft and repository compromise. OVHcloud’s investigation traces one affected developer account to a specific extension installation (section 1).

| Campaign | What actually happened | Confirmed impact and consequences | Extension distribution channel | Sources |
|---|---|---|---|---|
| **GlassWorm** (2025 to 2026) | The operators distributed malicious extensions and later spread the malware through GitHub, npm, and PyPI. CrowdStrike disrupted the botnet on 26 May 2026. | CrowdStrike traced the poisoning of **more than 300 GitHub repositories** to credentials stolen in earlier GlassWorm infections. The report does not identify the initial vector for each infection. Koi also found harvested credentials on attacker infrastructure, including records associated with an unnamed Middle Eastern government entity. | Microsoft Visual Studio Marketplace and Open VSX | [CrowdStrike takedown report](https://www.crowdstrike.com/en-us/blog/inside-crowdstrike-takedown-of-a-developer-targeting-botnet/) · [Koi investigation](https://www.paloaltonetworks.com/blog/security-operations/glassworm-evolution/) |

## 3. Documented individual developer and founder compromises (2025)

Confirmed financial thefts in which a `.vsix` extension installed in a VS Code-compatible editor (Cursor) was the initial access vector onto a developer's endpoint.

| Incident | What actually happened | Confirmed impact and consequences | Extension distribution channel | Sources |
|---|---|---|---|---|
| **Solidity Language in Cursor** (June 2025, disclosed 10 July) | Kaspersky found `solidityai.solidity` version `1.0.9` on the developer’s disk image and identified ScreenConnect, Quasar, and PureLogs on the compromised system. The extension listing showed about 54,000 downloads. A separate lookalike from publisher `juanbIanco` showed about two million. | The developer reported **approximately $500,000 in stolen cryptocurrency**. | Open VSX | [Kaspersky forensic investigation](https://securelist.com/open-source-package-for-cursor-ai-turned-into-a-crypto-heist/116908/) |
| **Number Group CEO (Zak Cole) – `contractshark.solidity-lang`** (August 2025) | Ethereum developer and Number Group CEO Zak Cole installed a counterfeit Solidity extension (`contractshark.solidity-lang`) with inflated download metrics in Cursor; the extension read a local `.env` deployment file and exfiltrated the plaintext private key. | **Hot wallet drained** ("a few hundred dollars" in ETH; corporate and primary holdings were segregated on hardware wallets). | Open VSX | [WhiteCobra / Zak Cole report](https://www.bleepingcomputer.com/news/security/whitecobra-floods-vscode-market-with-crypto-stealing-extensions/) |

## Additional extension-distribution campaigns

These investigations establish what the extensions delivered. The public reports give no count of confirmed downstream compromises.

| Campaign | Distribution and behavior | Evidence of downstream impact |
|---|---|---|
| **MUT-9332 Solidity extensions** (April and May 2025) | Datadog found three extensions on the Microsoft Visual Studio Marketplace, `solaibot`, `among-eth`, and `blankebesxstnion`, that delivered Windows malware targeting cryptocurrency credentials. | Datadog estimated fewer than 50 downloads across the three listings before removal. Its investigation identified no individual victim or wallet loss. [Datadog investigation](https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions/) |
| **Counterfeit Solidity extension in TRAE** (July 2026) | SlowMist verified that TRAE still served `juannegro.solidity` version `0.0.189` on 18 July after Open VSX had removed it. The extension ran at IDE startup and could deliver a backdoor on Windows, macOS, and Linux. | SlowMist verified the package and its behavior. The report identifies no downstream victim or financial loss. [SlowMist investigation](https://slowmist.medium.com/threat-intelligence-on-chain-backdoor-in-a-malicious-trae-extension-0d913cbf1f56) |
| **Tampered Claude Code extension in Cursor** (29 October 2026) | After gaining access through an exposed vendor key, the attacker placed modified copies of `anthropic.claude-code` versions `2.1.312` and `2.1.313` in Cursor’s marketplace cache. Microsoft found that the modified extension attempted to establish persistent SSH access when loaded. | Cursor estimated that **at most 5,000 users potentially received** a malicious build during the roughly 11-hour window. How many devices the attacker successfully accessed remains unknown. [Cursor incident report](https://cursor.com/blog/security-incident-update) · [Microsoft analysis](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) |

## 4. Exclusions (related VS Code incidents outside this scope)

- **Poisoned extensions as downstream output rather than initial access:**
  - **Checkmarx (`ast-results` v2.53.0, `cx-dev-assist` v1.7.0, March 2026):** Attackers (TeamPCP / UNC6780) pushed credential-stealing updates to Checkmarx's IDE extensions, but initial access into Checkmarx came from credentials exposed via the upstream Aqua Trivy GitHub Actions compromise, and no downstream organization publicly disclosed a breach from those extension versions ([Checkmarx incident update](https://checkmarx.com/blogs/global-services/update-ongoing-checkmarx-supply-chain-security-incident/)).
  - **Nx (`nrwl/nx`, May 2026):** The Nx contributor whose token was used to publish `nrwl.angular-console` v18.95.0 was compromised seven days earlier via a malicious `@tanstack/zod-adapter` **npm** package rather than an IDE extension ([Nx postmortem](https://nx.dev/blog/nx-console-v18-95-0-postmortem)).
- **Workspace task execution rather than an extension:**
  - **DPRK *Contagious Interview* / Lazarus campaigns (2024–2026):** Initial code execution when opening malicious interview repositories in VS Code relies primarily on `.vscode/tasks.json` (`runOn: "folderOpen"`) after granting Workspace Trust, rather than installing a `.vsix` extension ([Jamf Threat Labs analysis](https://www.jamf.com/blog/threat-actors-expand-abuse-of-microsoft-visual-studio-code/)).
- **Retracted malware removal (false positive):**
  - **Material Theme (`Equinusocio`, February–March 2025):** Microsoft removed and force-uninstalled *Material Theme – Free* (~4 million installs) over obfuscated scripts, then reinstated the extensions and publisher account in March 2025 after determining the code was not malicious ([reinstatement report](https://www.bleepingcomputer.com/news/security/microsoft-apologizes-for-removing-vscode-extensions-used-by-millions/)).

## Evidence limitations

Endpoint patient-zero attribution is rarely disclosed in public breach notifications. Red Hat did not disclose whether the malicious extension in `RHSB-2026-006` was a trojanized update to a legitimate extension or a standalone malicious package, nor which marketplace distributed it. Financial losses for the 2026 organizational breaches are not publicly established.
