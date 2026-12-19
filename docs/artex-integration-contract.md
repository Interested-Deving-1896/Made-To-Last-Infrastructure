# ARTEX Integration Contract

## Decision and role

ARTEX is an optional, independently operated security-assessment component in MTLI. It is not an infrastructure provisioner, an AICE implementation, or a replacement for BDFS.

- Upstream: https://github.com/BaaRai/ARTEX
- Maintained fork: https://github.com/Interested-Deving-1896/ARTEX
- Observed upstream/fork snapshot: `2da648a86574281a769bf7016abb595cc202842f` (the two `main` refs compared identical at inspection time).
- Declared component license: AGPL-3.0.
- Product description: self-hosted, LLM-driven autonomous penetration testing with planner/worker execution, asset and exploration graphs, traffic-backed evidence, findings, approval gates, budgets, and sandbox/egress controls.

The fork remains the user's maintained source and should be the preferred operational reference for this project. The upstream repository remains the provenance source. Do not assume the fork will always track upstream or that a matching branch name means equivalent content; record exact SHAs and compare before updating.

## MTLI placement

ARTEX belongs in the **security assurance and evidence** layer, adjacent to (but not inside) infrastructure engines:

- AICE: future agnostic orchestration and contract ownership, only after AICE publishes concrete accepted contracts.
- BDFS: filesystem/Linux infrastructure implementation and inventory/profile contracts.
- ARTEX: optional assessment execution and evidence production, isolated from infrastructure mutation.
- MTLI: component registry, policy boundaries, provenance, normalized evidence intake, and cross-component reporting.

ARTEX findings may inform an MTLI risk register or assurance report. They must not automatically authorize remediation, change BDFS profiles, mutate infrastructure, or be treated as proof that an entire component is secure.

## Proposed integration boundary

The initial adapter should be **offline and import-only**:

1. Accept an explicitly selected ARTEX export or report as untrusted input.
2. Preserve source repository, exact ARTEX version/commit, task/assessment identifier, export timestamp, asset references, finding identifiers, severity, evidence references, verification state, and redaction metadata where available.
3. Validate required fields, types, size limits, identifiers, and supported export version; reject malformed or unknown formats.
4. Normalize into an MTLI-owned evidence envelope without copying ARTEX implementation code or silently changing evidence meaning.
5. Preserve provenance and evidence digests; distinguish observed, inferred, unverified, retested, and operator-accepted findings.
6. Keep secrets, tokens, raw credentials, and unnecessary personal/customer data out of imported records. Require redaction before fixtures or reports are committed.
7. Make no network requests, target probes, scans, shell calls, container launches, or infrastructure changes.

No stable, versioned ARTEX export schema has yet been accepted as an MTLI contract. The adapter must not be implemented against guessed JSON fields. First identify a documented, versioned export format or obtain maintainer confirmation; then add sanitized fixtures and conformance tests.

## Security and authorization requirements

ARTEX is an offensive-security system. Any live assessment must be limited to systems MTLI operators own or targets covered by explicit written authorization. Scope, exclusions, time window, rate/noise limits, and stop conditions must be recorded before execution.

MTLI integration must default to **disabled / no target execution**. An imported ARTEX scope or scanner verdict is not MTLI authorization. Never infer permission from an asset appearing in an inventory, a domain being present in BDFS, or an ARTEX finding.

The ARTEX security documentation describes an important trust boundary: scanner-provided scope metadata can be ingested as-is, and when a task has no ARTEX allow-list, block rules alone may not provide a positive target allow-list. Therefore:

- require a positive, operator-approved target allow-list for every assessment;
- independently compare imported asset identities against the approved scope;
- reject out-of-scope or ambiguous assets rather than expanding scope;
- do not treat scanner scope metadata as authoritative MTLI policy;
- keep task execution sandboxed with separately verified egress restrictions;
- do not expose privileged infrastructure credentials to ARTEX workers;
- require human approval for consequential actions and preserve a complete audit trail;
- stop execution if scope, isolation, or authorization cannot be verified.

These are MTLI integration requirements, not claims that ARTEX currently enforces every requirement in every deployment mode.

## License and provenance

Both ARTEX repositories declare AGPL-3.0. This initial MTLI integration is documentation and repository metadata only; it does not copy ARTEX source, binaries, schemas, or assets. Before vendoring, linking, distributing, or combining ARTEX code with MTLI components, perform a documented license-compatibility review, preserve required notices, and decide whether the resulting distribution and network-service obligations are acceptable.

## Implementation phases

1. **Reference registration (this change):** record both repositories, their relationship, the observed identical snapshot, AGPL-3.0, and the optional security-assurance role.
2. **Contract discovery:** identify a documented export/report format and version, security controls, supported release policy, and provenance requirements.
3. **Offline evidence adapter:** implement an MTLI-owned parser/validator with sanitized fixtures, negative tests, size bounds, and provenance preservation.
4. **Compatibility and security review:** independently review license implications, target-scope handling, sandbox/egress assumptions, and evidence integrity.
5. **Optional runtime integration:** only after stable contracts and reviews; disabled by default, separately authorized per assessment, and never coupled to infrastructure apply/deploy paths.

## Current limitations

- No ARTEX runtime has been installed, configured, or executed by this MTLI change.
- No targets have been scanned or contacted.
- No ARTEX API/export contract has been declared normative for MTLI.
- No source code is vendored.
- No end-to-end ARTEX interoperability is claimed.
