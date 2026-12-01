# Managing software dependencies securely

A dependency is code your team relies on to build, test, ship or run its software. Count the packages you choose and the ones they bring in. Include internal tools, vendor binaries, base images, copied code and scripts a browser downloads after deployment.

The team that adds a dependency should own it and the code it pulls in. Before adding or updating it, ask two questions. **Where did this exact copy come from? What could it reach or change if it were hostile?**

```text
Assess need and risk <----------+
  |                             |
  v                             |
Approve? -- no --> Stop         |
  | yes                         |
  v                             |
Build, test and release         |
  |                             |
  v                             |
Monitor --- update or change ---+
  |
  +-- suspect compromise --> Contain
  |
  +-- last use ends -------> Retire
```

Already running the software? Start with the [release inventory](#4-track-what-shipped-and-act-on-alerts). If you suspect a compromised version, go straight to [containment](#5-respond-to-a-suspected-compromise).

## 1. Decide how much review it needs

If a component you already maintain does the job, use it. Otherwise, check who maintains the candidate, whether this version still gets security fixes and whether its license permits your use. Follow the supplier's own documentation to the exact name, publisher and download source. Check names suggested by a tutorial or an AI assistant the same way. [OpenSSF's guide to evaluating dependencies](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html)

For example, imagine a service that reads uploaded receipts. The team chooses a PDF reader. The reader brings in an image decoder, an *indirect dependency*. A packaging tool runs only when the team builds the service.

```text
Receipt service
|-- PDF reader
|   `-- Image decoder
`-- Packaging tool
```

Give the decoder a closer review because it processes files a stranger can submit. Give the packaging tool the same review because it can change what reaches production.

| Decision | How to make it |
| --- | --- |
| **Stop** | Block the copy if its source is unknown, its contents differ from the approved copy, a required signature is missing or invalid, or the release is known to be malicious. |
| **Closer review** | Get a second reviewer if the code handles untrusted input, secrets or sensitive data, can change a release, or could disrupt a critical service or many users. Do the same if the publisher changes or ongoing support is in doubt. Agree how to limit the damage it could do. |
| **Routine review** | For other uses of a supported dependency, the team's usual reviewer can approve once the install and build checks pass. |

Use the existing change request. Record the owner, purpose, version, source and where it runs. Link the checks that justified the decision. For a temporary gap, such as an unsupported version awaiting replacement, have the service owner approve the safeguard, remaining risk and expiry date. Block new releases that rely on an expired exception. The stop conditions always apply.

## 2. Control what gets installed

| What could go wrong | What to enforce |
| --- | --- |
| A look-alike name fools a reviewer, or a public package poses as a private one. | Fetch only from approved sources over authenticated connections. Look up private names only in the private registry. Stop if the name is missing there. Apply the same rules to indirect dependencies and direct download links. |
| A tag moves, an indirect dependency changes, or a mirror swaps a file. | Lock exact versions and cryptographic hashes (file fingerprints) for the whole dependency tree on each supported platform. Pin source code to a full commit and base images to a fingerprint. Configure installs to reject unlisted inputs and mismatches, even from a cache. |
| A real supplier ships a backdoor, deliberately or after an account or build system is compromised. | Scan candidates for known vulnerabilities and reported malware. For closer review, compare the distributed files with the last trusted release or the reviewed source. Inspect new install scripts, bundled binaries and unexpected dependencies. |
| An update feed replays an old release, hides a fix or mixes files from different releases. | Require automatic updaters to check signed, expiring update records and reject older or inconsistent records. If a feed lacks these checks, approve exact versions manually and follow supplier notices separately. [The Update Framework's update checks](https://theupdateframework.io/docs/metadata/) |

Keep expected fingerprints in a reviewed lockfile or equivalent list. When a supplier signs packages, check the signature against a publisher identity you already trust. For closer review, check the signed build record (provenance) against the expected source revision, build system and file fingerprint. If that record is unavailable, rebuild from reviewed source or isolate the component under a time-limited exception. Choose another dependency if the risk remains too high. Even a correctly signed release can contain harmful code. [SLSA's verification guidance](https://slsa.dev/spec/v1.2/verifying-artifacts)

Test two failures in a throwaway build. A made-up private name should never trigger a public lookup. Changing one byte in a harmless cached package should stop the build before the package runs.

## 3. Limit what the code can do

- **During installation and testing**, disable automatic install scripts by default. Run required scripts and tests in a fresh, isolated environment, including on developer machines. Fetch approved inputs first, then block other network access. Keep personal, production and publishing credentials out of reach. Limit download size, disk space and run time. For closer review, inspect unexpected file writes and attempted network connections.
- **When building a release**, give unreviewed changes their own workers and caches. Protect build instructions with code review. Only a separate publishing job should be able to sign and publish the exact file that passed testing. Give it short-lived credentials for that package. Require phishing-resistant sign-in, such as a security key, for people with publishing access.
- **In production**, verify the expected signer and fingerprint before deployment. Limit the service's access to files, secrets and network destinations. Run high-risk parsers and plugins in their own restricted processes. Load libraries from approved, read-only locations. Bundle browser scripts with the release or have the browser verify their fingerprints before running them.

In May 2026, a TanStack release job read a cache that an untrusted job had changed. Code from that cache stole a publishing credential. Attackers then published malicious versions of legitimate packages. [TanStack's incident report](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem)

## 4. Track what shipped and act on alerts

For each release, save a software bill of materials (SBOM), the list of components and versions you shipped. Check it against the built files, record anything loaded later and flag unknown contents. Separately record which tool versions ran during the build. Link both records to the release fingerprint and its deployments. For an existing service, start with the releases still in use.

Match new supplier notices, vulnerability advisories and malware reports against those records. An alert for the image decoder should reach the receipt service owner even if the PDF reader has no advisory of its own. [OpenSSF's malicious package reports](https://openssf.org/projects/malicious-packages/)

- **For a vulnerability**, check which versions are present, who can reach the affected feature and what harm it could cause. If attackers are exploiting it and your service is exposed, patch or disable the feature immediately. Give other findings an owner and a fix date based on exposure and impact. Record the evidence if a release is unaffected. [CISA's catalog of exploited vulnerabilities](https://github.com/cisagov/kev-data)
- **For an update**, review changes to the locked versions and rerun the tests. If a fix is indirect, update the component that brings it in and verify the fixed version actually shipped. Reassess when the publisher, build process, permissions or intended use changes. Try the update on a small deployment first. Keep verified copies of critical inputs and an unaffected release ready to restore.
- **For signs of compromise**, alert the owner to unexpected network connections, changes to release files or a supplier's malware notice. Start containment immediately.

## 5. Respond to a suspected compromise

1. **Stop it spreading.** Block the suspect version and fingerprint in downloads, caches and releases. Pause affected publishing jobs. Preserve the suspect file and logs for investigation.
2. **Find where it went.** Search build records, developer installs and deployed inventories. If it shipped, tell affected teams and customers which releases to withdraw and how to replace them. If you can confirm the file was only downloaded and never ran or shipped, quarantine it and replace it.
3. **If it ran or you cannot tell**, isolate affected systems. Revoke and replace credentials the code could reach, including signing or publishing access. Check for unauthorized releases and changes to accounts or build jobs.
4. **Recover from a trusted copy.** After preserving evidence, clear affected caches and rebuild on clean workers with verified inputs. Test, sign and redeploy. Confirm that affected installations now run the clean release and fix the control that failed.

## 6. Retire it

When the feature goes away or support ends, remove or replace the dependency. Check declarations, copied files, build jobs and runtime downloads. Rebuild from scratch and check the new SBOM and build record for anything that still pulls it in. Revoke unused access and keep control of retired private package names. Close the record when the last affected deployment is gone. Retain earlier inventories while those releases are supported.
