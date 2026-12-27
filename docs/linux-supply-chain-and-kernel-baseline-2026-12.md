# Infrastructure Linux supply-chain and kernel baseline

**Date:** 2026-12-25  
**Status:** policy and reporting integration; no infrastructure mutation.

# Linux supply-chain finding and kernel optimization assessment

**Assessment date:** 2026-12-25  
**Mode:** evidence-led, read-only integration planning; no live host remediation, kernel installation, package deployment, or release.

## Finding A — Debian Anacron backdoor

Track **CVE-2026-159651**. The affected upstream Debian package versions are anacron **2.3-46 through 2.3-53**; Ubuntu 26.10 package **2.3-50ubuntu1** is explicitly identified as affected. Debian's fixed version is **2.3-53.1**. Debian 12 (bookworm) and Debian 13 (trixie) are listed as not affected because their package versions predate the malicious change. Do not infer derivative status from a distro family name: inspect the actual package source/version and vendor advisory.

The payload is unknown. A package update removes the known backdoor code but does not establish whether a host was previously compromised. If an affected package was installed, preserve evidence and follow the distribution's incident-response guidance; do not claim compromise or clean status from package version alone.

**Defensive inventory check (read-only):**
```sh
apt-cache policy anacron
dpkg-query -W -f='${Package} ${Version}\n' anacron 2>/dev/null || true
```
Compare the installed version against the affected range and the distribution's own fixed-version advisory. Never run a payload, create a trigger file, or test the backdoor on a production host.

## Finding B — x86 memory-management optimization

Track upstream commit **`909bdfd52e61aecc9cbceee0b95087524003e368`**, subject **`x86/mm: Remove the zapped-entry checks`**, authored by Kiryl Shutsemau. It removes 67 lines across five kernel files. The commit was merged into the **tip x86/mm development branch**; confirm its ancestry in the exact kernel source revision before treating it as present in a release or vendor branch.

The reported gains were measured in a KVM guest on Zen 4 with SafeRET enabled: 6% for 1 GiB anonymous-memory `MADV_DONTNEED`, 8% for shared-memory `MADV_DONTNEED`, and 5% for `munmap()`; transparent huge pages were unchanged. These are workload-specific results, not general CPU-performance guarantees. The change does not disable SafeRET/SRSO mitigation. Do not disable mitigations to chase performance.

## Shared acceptance requirements

- Record source URL, provider, package/kernel identity, full commit SHA, observation time, and evidence completeness.
- Separate confirmed upstream facts from derivative-package status and local-system observations.
- Treat missing, stale, conflicting, or incomplete evidence as **unknown**, never as safe/passed.
- Keep security disposition separate from performance qualification.
- Require exact source ancestry, supported configuration, build success, regression tests, and reproducible benchmark metadata before promotion.
- No automatic package installation, kernel installation, bootloader changes, reboot, mitigation changes, release, or mirror propagation.
- Preserve human approval and rollback/recovery gates for any future mutation.

## Primary references

- Debian CVE tracker: https://security-tracker.debian.org/tracker/CVE-2026-159651
- CVE record: https://www.cve.org/CVERecord?id=CVE-2026-159651
- Google Security disclosure (oss-security): https://www.openwall.com/lists/oss-security/2026/12/24/12
- Debian fixed commit: https://salsa.debian.org/debian/anacron/-/commit/1a02eb9a1b1adfa23c789dfcfadab5324d498ad7
- Kernel tip commit: https://git.kernel.org/tip/909bdfd52e61aecc9cbceee0b95087524003e368
- Kernel patch discussion: https://lists.openwall.net/linux-kernel/2026/11/05/2059
- Performance report: https://www.phoronix.com/news/Linux-7.5-x86-mm


## Infrastructure baseline

For each managed Linux asset or image, inventory distribution/release, architecture, package origin, installed Anacron version, kernel full source revision, kernel configuration, artifact digest, signature/provenance, and observation time.

Report CVE-2026-159651 by actual package identity and vendor advisory. Debian 12/13 and Ubuntu 24.04/26.04 are reported not affected in the cited records; Ubuntu 26.10's listed package is affected. Revalidate at scan time because repositories and fixed package availability change. Derivative distributions require their own package-level evidence.

Track the x86/mm optimization as a kernel source capability, not a fleet-wide performance promise. Promote only after LKFM qualification and workload-specific benchmark evidence. Preserve SafeRET/SRSO protections.

Dashboards must distinguish `unknown` from `not_affected`, fixed package from investigated host compromise, and source commit availability from installed kernel identity. No automated fleet patching, reboot, mitigation change, or deployment is authorized by this document.
