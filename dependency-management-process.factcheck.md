# Dependency management process

Reviewed 12 December 2026. The flow and scenarios describe a proposed policy and example decisions. The controls by risk give implementation advice. The rollout describes how a team can test the policy.

| Topic | Verdict and evidence |
|---|---|
| Lifecycle | Verified. [NIST SSDF PW.4.1 and PW.4.4](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=21) cover selection, deployed updates, integrity and plans for unsupported components. The four stages, owners, colours, exception scope and scan schedule are recommendations. |
| Dependency confusion | Corrected. [AWS origin controls](https://docs.aws.amazon.com/codeartifact/latest/ug/package-origin-controls.html) explain the risk of mixing public and private origins. [NuGet source mapping](https://learn.microsoft.com/en-us/nuget/consume-packages/package-source-mapping) covers direct and transitive downloads. A proxy alone gives no such guarantee. |
| Waiting period | Qualified. The 3 to 7 day example follows [OWASP guidance](https://owasp.github.io/DevSecOpsGuideline/2-Process/2-3-Build/2-3-2-Software-Composition-Analysis/2-3-2-2-Dependency-Management-and-Cooldown-Policies/). [Dependabot](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference#cooldown-) excludes security updates from its cooldown. Removed unsupported detection rates, timing guarantees and approval percentages. |
| Build integrity | Verified. [SLSA verification](https://slsa.dev/spec/v1.2/verifying-artifacts#how-to-verify) covers signature, digest, builder identity and source expectations. [GitHub Actions guidance](https://docs.github.com/en/actions/reference/security/secure-use) covers full commit hashes and privileged workflows. Blocking a failed verification is a policy decision. |
| Extension identity | Corrected. [Publisher verification](https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security#_determine-extension-reliability) includes domain ownership. [VS Code policy](https://code.visualstudio.com/docs/enterprise/extensions#_configure-allowed-extensions) uses declared identifiers for local packages and disables disallowed installations. Removal and origin checks are separate actions. |
| Vulnerability triage | Corrected. [FIRST](https://www.first.org/epss/faq#How-is-EPSS-different-from-CISA-KEV) distinguishes exploitation observed in the wild from a 30-day forecast. Neither signal establishes local compromise. |
| Inventory and response | Verified. [CycloneDX compositions](https://cyclonedx.org/specification/overview/) allow incomplete inventories. [GitHub secret remediation](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret#step-4-revoke-the-secret) covers revocation. [NIST incident recovery](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf#page=42) covers integrity and restoration checks. |

## Verification

- [Browser checks](scripts/check-dependency-management-process.cjs) passed in Chromium at 320, 375, 768, 981 and 1440 pixels. Covered the index link, 11 scenarios, both routes, reset, all step details, horizontal overflow, console errors and ASCII encoding.
- Checked keyboard selection, resizing, light and dark themes, saved and unavailable browser storage, six heading links and all 26 existing IDs. All local destinations and ten public reference URLs resolved. Checked the HTML fragments and the recovery passage in the NIST PDF.
- Compared the text flow with the diagram for stopped requests, return paths, retirement and recovery. The diagram uses instructions, labels and hypothetical scenarios. It contains no sourced quotations.
- Browser checks omitted remote fonts. No live registry, build, device policy or incident recovery procedure was tested.
