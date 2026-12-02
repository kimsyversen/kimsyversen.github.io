# Managing software dependencies securely

Developers should be able to try a library and propose it in an ordinary code change. The service team decides whether to use it. The platform team runs the shared checks. Security helps set the rules and investigates suspected compromises.

Count code that runs on a developer's machine or during a build as well as code that ships. That includes libraries pulled in by other libraries, build plugins, pipeline steps, base images, infrastructure modules, vendor binaries and scripts a browser fetches later.

```text
Try a dependency
       |
       v
Submit the change
       |
       v
Required checks --> Review or block
       | allow
       v
Release the tested copy
       |
       v
Monitor --> Update, contain, retire
```

For a service already in production, start with the [release inventory](#4-track-what-shipped-and-act-on-alerts). If a supplier reports a malicious release, go straight to [containment](#5-respond-to-a-suspected-compromise).

## 1. Decide how much review it needs

Record the service owner, who can send it input, what data it can access and what would happen if it failed. Use the service catalog or repository the team already maintains. Reuse those answers across dependency changes.

For a new dependency, explain what it adds and check whether an existing component does the job. Confirm the full name and publisher against the supplier's own documentation, including for names suggested by AI. Check that the version is supported and the license permits your use. [OpenSSF's selection guidance](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html)

Suppose a receipt service accepts PDF uploads. Its developer chooses a PDF reader. The reader brings an image decoder with it.

```text
Receipt service
|-- PDF reader
|   `-- Image decoder   (indirect)
`-- Packaging tool      (build only)
```

A patch to the reader can go through normal code review when its source, permissions and behavior stay within what the team expects. Get a second reviewer when a change gives code access to customer files for the first time, introduces a new install script, or lets a tool change what gets published. A build-only tool can qualify on that last point.

## 2. Control what gets installed

**On a developer's machine**, use approved sources. Look up private package names only in the company registry. Disable install scripts by default and allow specific ones when needed. Check for known malware before installing where the tools support it. A short waiting period for brand-new versions can give early reports time to arrive. Fast-track urgent fixes through the same checks.

Developers can override local settings, and code can run during installation or testing. Monitor managed devices. Give everyday development sessions short-lived credentials with limited access. Keep production and publishing credentials in separate, protected sessions. Try unfamiliar code that needs broad access in a disposable environment. [UK NCSC guidance for developers](https://www.ncsc.gov.uk/blogs/software-supply-chain-attacks-check-your-dependencies)

**Before merge**, require a passing check for the proposed commit. Keep its rules outside the contributor's control. Compare the old and new dependency trees, including build tools, and flag license changes. Enforce the source and private-name rules here. Install exact versions from the reviewed lockfile. For copied code or vendor downloads, keep an equivalent list of sources and fingerprints (cryptographic hashes). Verify the files, including cached copies, and reject unlisted downloads. Pin pipeline steps to a full revision and base images to a fingerprint.

Check both for deliberately harmful packages and for known flaws in legitimate ones. A package that steals credentials should be blocked even if it has no published vulnerability.

| Decision | Can we trust this copy? | Does a known flaw matter here? |
| --- | --- | --- |
| **Block** | Confirmed malware, a revoked version, a forbidden source, a fingerprint mismatch or a signature that fails verification. | The change exposes a flaw attackers are already exploiting, or gives them a credible way to steal sensitive data or disrupt a critical service. |
| **Review** | An unexpected publisher, bundled executable or install script needs explaining, or required evidence is missing. | A serious flaw is reported and the team lacks evidence about which code runs, who can reach it or whether a safeguard works. |
| **Allow** | The source and contents pass the checks required for this use. | The change adds no unacceptable exposure. Keep lower-risk findings visible for routine updates. |

Take the stricter result. Give a held change to the service owner with the reason and the next check. For an unexpected script, inspect the distributed files. If needed, run it in isolation and check what it reads, writes or contacts. Retry missing or incomplete scans. A designated risk owner can approve a temporary exception for a named service and version. Record the reason and safeguard, then reapply the rule automatically at expiry. Confirmed malware and integrity failures stay blocked. [OpenSSF malicious package reports](https://openssf.org/projects/malicious-packages/)

For a known flaw, ask whether this application or build calls the affected feature and whether an attacker can supply the input it needs. The CVSS base score describes severity. CISA's KEV catalog records observed exploitation. FIRST's EPSS estimates the chance of observing exploitation in the wild in the next 30 days. Give observed exploitation priority over a low forecast. [FIRST's CVSS guide](https://www.first.org/cvss/v4.0/user-guide), [CISA's catalog](https://github.com/cisagov/kev-data) and [FIRST's EPSS FAQ](https://www.first.org/epss/faq)

## 3. Limit what the code can do

- **Protect the release build.** Keep unreviewed code away from publishing credentials and from caches that release jobs trust. TanStack traced compromised packages to a shared cache in 2026. Before publishing, check the full dependency list against current blocks, including unchanged versions. Use a protected job with short-lived credentials to publish the exact file that passed testing. Require phishing-resistant sign-in for people who control publishing. [TanStack's incident report](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem)
- **Add controls where a compromise would hurt most.** For a signing tool or a critical service, route downloads through a controlled repository, retain verified copies and restrict the build's network access, disk space and run time. Check signed build records (provenance) against the expected source, builder and file fingerprint. If evidence is optional and missing, inspect the shipped files. If policy requires it, hold the release. [SLSA's verification guidance](https://slsa.dev/spec/v1.2/verifying-artifacts)
- **Protect running software.** Verify the release fingerprint before deployment and the expected signer for signed releases. Restrict the files, secrets and network destinations available to high-risk parsers or plugins. Load libraries from trusted, read-only locations. Bundle browser scripts or verify their fingerprints when fetched. For software that updates itself, verify signed update records and reject expired, older or inconsistent records. [The Update Framework's update checks](https://theupdateframework.io/docs/metadata/)

## 4. Track what shipped and act on alerts

Generate a software bill of materials (SBOM) for each production release and check it against the built files. Record separately which tool versions built it and what code loads later. Link the release fingerprint to its deployments and owner. Mark unknown components so the team can follow up.

Match new advisories, malicious-package reports and end-of-support notices against those records. Recheck applicability when code, configuration, permissions or exposure changes, even if the dependency version stays the same.

**Same alert, different action.** If the receipt service sends customer uploads through a decoder flaw that attackers are exploiting, disable the affected upload path or patch it immediately. Another service may bundle the same decoder with the faulty feature disabled. If its owner can verify that setting prevents execution, record the evidence and take the fix in the normal update. If the scanner cannot tell which feature runs, keep the finding open for review. [OpenVEX guidance on applicability](https://github.com/openvex/spec/blob/main/OPENVEX-SPEC.md)

Give existing issues an owner and a fix date based on exposure and impact. Let unrelated work and changes that reduce risk proceed under the same release checks. Group findings that one upgrade fixes into a single update proposal. Test it, roll it out and confirm the fixed version reached the affected deployments. If no fix exists, disable the feature, isolate it or replace the dependency.

## 5. Respond to a suspected compromise

1. **Contain it.** Block the suspect version and fingerprint, including cached copies. Pause affected publishing jobs. Preserve the suspect file and logs.
2. **Find who received it.** Check developer installs, build logs and deployed releases. If it shipped, tell recipients which releases to withdraw. If the evidence shows it was only downloaded, quarantine and replace it.
3. **If it ran or execution is uncertain**, isolate the affected machines and revoke credentials the code could reach. Check for unauthorized releases, account changes and edits to build jobs.
4. **Recover.** Clear affected caches after preserving evidence. Rebuild on clean workers using verified inputs, test and redeploy. Confirm affected installations now run the clean release.

## 6. Retire it

When the feature goes away or support ends, remove or replace the dependency in application code, build jobs and runtime downloads. A clean build and a fresh inventory should show whether another component still pulls it in. Revoke unused access, keep control of retired private names and close the work after the last affected deployment is gone.

## Start with one service

Choose a service with an owner and a regular release cycle. Use its existing repository, build and alerting tools. Inventory a running release, enable automated update proposals and record the backlog. Block known malware and fingerprint mismatches first. Run new vulnerability rules in reporting mode, review which changes they would have held, then turn on blocking for the rules that identify real exposure.

Before expanding, try three harmless cases. A changed test package must fail its fingerprint check. A scanner outage must hold the change. A simulated advisory for an indirect dependency should reach the service owner with the affected release and a proposed fix.
