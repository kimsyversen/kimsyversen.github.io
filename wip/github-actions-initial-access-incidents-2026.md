# GitHub Actions as an initial attack vector

Reviewed 16 December 2026. This review counts cases where a GitHub Actions workflow was the first documented route into the affected project's CI or repository environment. It does not identify the attacker's first access to the organization or account. The same campaign can enter different organizations through different routes.

This review selects **17 documented cases or linked incident chains**. By primary documented impact, eleven involved repository or release changes, one involved private-repository access, two establish runner compromise, and three document downstream exposure through third-party actions. The linked publisher chain counts once; downstream projects and independently reported runner targets count separately. These counts describe the cases reviewed, not the total number of victims or incidents.

## 1. Repository access and software releases

Dates refer to the first documented attack activity or, where the entry date is uncertain, the affected release. Linked compromises of action publishers appear together.

| Project or organization | Initial access | Documented impact |
|---|---|---|
| **Ultralytics** (December 2024) | An attacker compromised the GitHub Actions build cache used to produce Python packages. | The regular publishing workflow shipped the first malicious releases. The attacker used a PyPI token available to the workflow for a second round. PyPI removed **four versions** containing cryptocurrency mining malware. [PyPI investigation](https://blog.pypi.org/posts/2024-12-11-ultralytics-attack-analysis/) |
| **SpotBugs, reviewdog and tj-actions** (6 December 2024 to March 2025) | Unit 42 traced the first stolen maintainer token to a SpotBugs workflow. The attacker moved between repositories and obtained credentials for reviewdog. | The attacker redirected a reviewdog action tag, obtained a tj-actions bot token and compromised `tj-actions/changed-files`. [Unit 42 timeline](https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack/) · [reviewdog disclosure](https://github.com/reviewdog/reviewdog/issues/2079) |
| **Grafana Labs** (26 April 2025) | A privileged pull request workflow ran attacker-controlled code from a branch name and exposed tokens. | The attacker reused a credential against **four private repositories**. A canary token alerted Grafana. Investigators found no code changes, production access or customer data exposure. [Initial disclosure](https://grafana.com/blog/grafana-security-update-no-customer-impact-from-github-workflow-vulnerability/) · [Final review](https://grafana.com/blog/grafana-security-update-post-incident-review-for-github-workflow-vulnerability-and-whats-next/) |
| **Nx** (26 August 2025) | A workflow that checked pull request titles ran commands embedded in a title. The attacker obtained an npm publishing token. | Malicious Nx packages collected credentials and uploaded data to public GitHub repositories during the S1ngularity attack. [Nx postmortem](https://nx.dev/blog/s1ngularity-postmortem) |
| **PostHog** (18 November 2025) | A workflow ran a script modified in an external pull request. The script exposed a bot's GitHub token. | The attacker used the bot account to obtain more secrets, including an npm token. On 24 November, compromised JavaScript packages spread Shai-Hulud 2.0. [PostHog postmortem](https://posthog.com/blog/nov-24-shai-hulud-attack-post-mortem) |
| **Cline** (17 February 2026) | Cline traced an exposed npm token to a vulnerable AI issue triage workflow. Its report describes how a poisoned cache could reach the nightly release job. The public evidence does not establish every intermediate step. | A third party used the still-active token to publish `cline@2.3.0`, which installed OpenClaw without consent. Cline found no data theft or compromise of its editor extensions. [Cline postmortem](https://cline.ghost.io/post-mortem-unauthorized-cline-cli-npm/) |
| **Aqua Security, Trivy** (27 February 2026) | A vulnerable `pull_request_target` workflow exposed repository and organization secrets. | The attacker published a malicious VS Code extension on Open VSX and later distributed Trivy `0.69.4` on 19 March. Aqua first observed HackerBot-Claw on 28 February, after the initial theft. [Aqua investigation](https://github.com/aquasecurity/trivy/discussions/10462) |
| **kubernetes-el** (5 March 2026) | A pull request triggered a workflow that exposed a GitHub token with write access. | The attacker pushed four commits, defaced the repository, inserted destructive code into the Emacs package and deleted most repository files. Downstream damage is unknown. [StepSecurity investigation](https://www.stepsecurity.io/blog/kubernetes-el-compromised-how-a-pwn-request-exploited-a-popular-emacs-package) |
| **Codfish** (March to April 2026) | The prt-scan campaign targeted privileged pull request workflows. | Wiz identified **106 compromised versions** across two npm packages with a shared maintainer, `@codfish/eslint-config` and `@codfish/actions`. [Wiz investigation](https://www.wiz.io/blog/six-accounts-one-actor-inside-the-prt-scan-supply-chain-campaign) |
| **SkyHanni** (18 April 2026) | A pull request automatically triggered a workflow that exposed tokens and repository secrets. | The attacker replaced files in two Minecraft mod releases and added three fabricated releases on GitHub. The source history and Modrinth downloads remained intact. [SkyHanni incident report](https://github.com/SkyHanniStudios/SkyHanni/blob/beta/docs/security_incident_faq.md) |
| **TanStack** (11 May 2026) | A privileged workflow ran code from a fork. A poisoned cache reached a release job and exposed its short-lived publishing credential. | The attacker used TanStack's trusted publishing identity to distribute **84 malicious versions across 42 npm packages**. The publishing workflow itself was unchanged. [TanStack postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) |
| **AsyncAPI** (14 July 2026) | One of 37 pull requests exposed a privileged personal access token through a workflow in the generator repository. | The attacker pushed code to the release branch. Wiz identified **five malicious versions across four npm packages** carrying a remote access trojan. [Generator incident report](https://github.com/asyncapi/generator/issues/2184) · [Wiz investigation](https://www.wiz.io/blog/m-red-team-asyncapi-supply-chain-compromise-via-github-actions) |

## 2. Runner and CI compromise

[StepSecurity's HackerBot-Claw investigation](https://www.stepsecurity.io/blog/hackerbot-claw-github-actions-exploitation) confirmed unauthorized code execution in two additional projects during the campaign from 21 February to 2 March 2026. The investigation did not establish subsequent misuse of repository access in either case.

Related CI credential incidents and attempted exposures outside this count include HashiCorp (5 December), Redis (14 December) and bex-co/bex (15 December). Public reporting does not establish how the compromised GitHub accounts were first accessed. Aikido confirmed HashiCorp credentials left CI from six repositories and judged a seventh likely; HashiCorp found no evidence of compromised releases or unauthorized release signing. StepSecurity found that a prior Redis release job in the `Build` environment accessed the APT signing key for `packages.redis.io`, but could not confirm that later malicious workflows ran or captured it. Aikido assessed that the workflows likely ran and obtained secrets; no malicious release was identified. StepSecurity confirmed credential exposure in bex's public Actions logs. [Aikido on HashiCorp](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk) · [HashiCorp advisory](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844) · [Aikido on Redis](https://www.aikido.dev/blog/redis-github-accounts-compromised) · [StepSecurity on Redis](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline) · [StepSecurity on bex-co/bex](https://www.stepsecurity.io/blog/bex-co-bex-compromise)

| Project | Confirmed impact |
|---|---|
| **awesome-go** | The workflow ran attacker-controlled Go code. StepSecurity reported theft of a token with write permissions. |
| **Project Akri** | A workflow ran attacker-controlled commands during a version update. |

## 3. Downstream users of compromised actions

These projects ran a third-party action after an attacker changed it upstream. Each report establishes execution. Evidence of credential exposure and subsequent use differs by project.

| Project | Action and date | Documented impact |
|---|---|---|
| **Coinbase AgentKit** | `tj-actions/changed-files`, 14 March 2025 | A token with write permissions leaked. Unit 42 found that the attacker could not use Coinbase secrets or publish packages. [Unit 42 investigation](https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack/) |
| **Netresearch, ofelia** | `aquasecurity/setup-trivy`, 19 March 2026 | Monitoring recorded an outbound connection to attacker infrastructure. The project identified one affected run with a short-lived, read-only token. [Netresearch incident report](https://github.com/netresearch/.github/issues/1) |
| **NASA AMMOS, Aerie** | `aquasecurity/trivy-action`, 19 March 2026 | One run exposed a temporary token with repository and package write permissions to malicious code. The audit found no unauthorized changes, persistence or malicious outputs. [PlanDev advisory](https://github.com/NASA-AMMOS/plandev/discussions/1808) |

## 4. Campaign scale

Campaign counts overlap with individual cases. A workflow run, a leaked credential and a compromised organization measure different things.

- **tj-actions, March 2025.** [Endor Labs](https://www.endorlabs.com/learn/blast-radius-of-the-tj-actions-changed-files-supply-chain-attack) identified 5,416 public repositories referencing the action. Of those, 614 ran relevant workflows during the review window and **218 printed secrets to logs**. Most exposed tokens were short-lived. The logs do not establish how many credentials anyone used.
- **prt-scan, March to April 2026.** [Wiz](https://www.wiz.io/blog/six-accounts-one-actor-inside-the-prt-scan-supply-chain-campaign) identified more than 500 malicious pull requests across six waves. Fewer than 10% of the attempts it analyzed succeeded. Investigators confirmed theft of AWS credentials and Cloudflare and Netlify tokens across the campaign. They did not attribute all those losses to Codfish.

## 5. Where initial access changes

The May 2026 attack reached TanStack through Actions, an [Nx contributor](https://nx.dev/blog/nx-console-v18-95-0-postmortem) through a compromised npm dependency, and a [GitHub employee](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/) through the resulting malicious Nx Console extension. At GitHub, the attacker already had access before running workflows to extract secrets in 11 internal repositories. The [VS Code extension incident review](vscode-extension-initial-access-incidents-2026.md) covers that breach.

[Checkmarx](https://checkmarx.com/blog/ongoing-security-updates/) and [LiteLLM](https://docs.litellm.ai/blog/security-townhall-updates) linked their March 2026 incidents to Trivy. The cited reports do not establish which CI system first ran the compromised software at each organization.
