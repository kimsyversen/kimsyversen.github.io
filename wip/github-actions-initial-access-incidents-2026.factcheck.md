# Verification of GitHub Actions incidents

Reviewed 16 December 2026 against the sources linked in the [incident review](github-actions-initial-access-incidents-2026.md). The review selects documented cases in which a GitHub Actions workflow was the first documented route into the affected project's CI or repository environment; it does not identify the attacker's first access to the organization or account, and it is not a census of all incidents involving GitHub Actions. The unit of analysis is the project where access began. The linked action publishers count as one chain. Named downstream projects count separately because their reports describe distinct workflow runs.

## Evidence and verdicts

| Claim checked | Verdict and basis |
|---|---|
| Ultralytics | Confirmed. PyPI distinguished the first releases through the normal build workflow from later uploads with an API token. |
| SpotBugs timeline | Corrected. Unit 42 dates token configuration to 28 November 2024 and the first theft to 6 December. Reviewdog confirmed misuse of a contributor token. |
| Grafana Labs | Confirmed. The initial disclosure records reuse against four private repositories. The [incident presentation](https://grafana.com/events/grafanacon/2026/agenda/lessons-from-a-security-incident/) distinguishes a researcher's report from the later theft. The [May 2026 incident](https://grafana.com/blog/post-incident-review-for-tanstack-npm-supply-chain-ransom-incident/) was separate. |
| Nx, 2025 | Confirmed on 17 December 2026. [Wiz](https://www.wiz.io/blog/s1ngularitys-aftermath) recorded secrets exposed for more than 1,700 users in phase one. In phase two, more than 6,700 private repositories became public across at least 480 accounts, including organizations. The two counts of users and accounts may overlap. The May 2026 Nx Console incident was separate. |
| PostHog | Confirmed. PostHog dates the first malicious pull request six days before the npm releases. |
| Cline | Qualified. Cline confirms use of the exposed publishing token. The [researcher's disclosure](https://adnanthekhan.com/posts/clinejection/) establishes a viable path. Attribution of all steps to the eventual publisher remains uncertain. |
| Trivy | Corrected. Aqua's final investigation dates the first theft a day before observed HackerBot-Claw activity. Counted once, independently of the bot. |
| kubernetes-el and SkyHanni | Confirmed. StepSecurity documented four commits. SkyHanni identified three fake releases and two replaced files. No device compromise total established. |
| Codfish and prt-scan | Confirmed by Wiz. The 106 versions cover two packages. Cloud credential theft was reported across the wider campaign. |
| TanStack and AsyncAPI | Confirmed. Counts refer to versions and packages separately. The AsyncAPI generator report covers the first three releases. Wiz covers the wider July incident. The [November 2025 postmortem](https://www.asyncapi.com/blog/shai-hulud-postmortem) leaves the earlier entry point unresolved. |
| awesome-go and Project Akri | Confirmed by StepSecurity at runner level. Its findings for Microsoft and Datadog were probable. The Ambient Code attempt was blocked. |
| Coinbase, Netresearch and NASA AMMOS | Execution confirmed. Evidence differs for leakage, outbound connections and token permissions. None of the cited reports establishes subsequent misuse of the affected token. |
| tj-actions totals | Confirmed by Endor Labs. The 614 repositories ran relevant workflows within a buffered window. The 218 figure counts repositories with secrets in logs. |
| GitHub, Checkmarx and LiteLLM | Excluded. GitHub identified an editor extension as the entry point. The March Trivy reports do not establish that Actions was the first environment affected at the two other companies. |

## Other exclusions

- The [HAMS Tech account](https://www.hams.tech/blog/incident-postmortem-compromised-github-action-aws-credentials.html) uses a placeholder action name. No independent confirmation of the AWS incident was found.
- [Xygeni](https://www.stepsecurity.io/blog/xygeni-action-compromised-c2-reverse-shell-backdoor-injected-via-tag-poisoning), [Shellpanel](https://blog.gitguardian.com/shellpanel-github-ci-internet-scanner/) and [Fivetran](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline) involved existing account access.
- [Apache](https://news.apache.org/foundation/entry/initial-report-on-trivy-security-incident) reported an investigation. [Antrea](https://gist.github.com/antoninbas/278e89e94da17c1cdf83a752fac1f2a5) ruled out execution of compromised versions. [Railway](https://blog.railway.com/p/incident-report-october-security-incident) identified its own build infrastructure as the entry point. The Red Hat Cloud Services compromise began with unauthorized GitHub account access; Actions OIDC was used later to publish packages, so it does not meet this review’s initial CI access criterion. [Red Hat advisory](https://access.redhat.com/security/vulnerabilities/RHSB-2026-006). HashiCorp and Redis are related CI credential incidents, but reports do not establish how the attacker first accessed the GitHub accounts used to push workflows. Aikido assessed that Redis workflows likely ran and obtained secrets; StepSecurity could not confirm that the later malicious workflows ran or captured the APT signing key, though it found a prior release job in that environment accessed the key. No malicious release was identified. [Aikido on Redis](https://www.aikido.dev/blog/redis-github-accounts-compromised) · [StepSecurity on Redis](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline). StepSecurity confirmed credential exposure in bex-co/bex public Actions logs, but its report does not establish how the maintainer or GitHub App credentials were first compromised.

The review used public reports. No private audit logs were available and no attacks were reproduced.
