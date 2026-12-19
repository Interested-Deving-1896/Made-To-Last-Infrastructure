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

The first adapter target is ARTEX's documented findings Markdown-ZIP (`md-zip`) export, using the source-level format assessment in [ARTEX md-zip Format Assessment](artex-mdzip-format-assessment.md).

The inspected revision documents an evidence layout with one Markdown report per finding and, for each bound traffic record, `evidence/<finding_id>/<binding_id>/manifest.json`, `request.http`, `response.http`, `request.bin`, and `response.bin`. The manifest contains a binding record and nested traffic snapshot metadata. The exact fields and integrity rules are recorded in the format assessment and pinned to ARTEX commit `2da648a86574281a769bf7016abb595cc202842f`.

This is a source-revision-specific contract, not a stable versioned public schema. ARTEX's own offline verifier is available at that revision; its behavior is a useful interoperability reference, not an MTLI dependency or a substitute for independent tests. The findings JSON export is serialized from server DTOs and no separately published versioned JSON schema was found. MTLI must not infer a durable JSON contract from UI types alone.

Any MTLI adapter must be **offline and import-only**:

1. Accept an explicitly selected local ARTEX export as untrusted input; never fetch it from ARTEX or a target.
2. Preserve source repository, exact ARTEX commit, archive SHA-256, finding/binding/snapshot identifiers, export timestamp where available, asset references, severity, evidence references, verification state, and redaction metadata where available.
3. Validate the documented archive layout, required fields, types, identifiers, duplicate entries/keys, and resource limits; reject malformed or unsupported formats.
4. Verify request/response body lengths and SHA-256 values and the corresponding rendered `.http` attachments.
5. Normalize into an MTLI-owned evidence envelope without copying ARTEX implementation code or silently changing evidence meaning.
6. Preserve provenance and evidence digests; distinguish internal archive consistency from an independently pinned sender digest. Do not claim a valid archive proves completeness, authenticity of the original capture, or correctness of a finding.
7. Keep secrets, tokens, raw credentials, and unnecessary personal/customer data out of imported records. Require redaction before fixtures or reports are committed.
8. Make no network requests, target probes, scans, shell calls, container launches, or infrastructure changes.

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

Both ARTEX repositories declare AGPL-3.0. This MTLI integration change is documentation and repository metadata only; it does not copy ARTEX source, binaries, schemas, or assets. The future parser should be independently authored from the documented format. Before vendoring, linking, distributing, or combining ARTEX code with MTLI components, perform a documented license-compatibility review, preserve required notices, and decide whether the resulting distribution and network-service obligations are acceptable.

## Implementation phases

1. **Reference registration:** record both repositories, their relationship, the observed identical snapshot, AGPL-3.0, and the optional security-assurance role.
2. **Contract discovery (source-level complete for md-zip at the pinned revision):** document the export layout, manifest fields, integrity checks, provenance, and limits. No stable public schema version is claimed.
3. **Offline evidence adapter (next):** implement an MTLI-owned parser/validator with sanitized synthetic fixtures, negative tests, size bounds, digest verification, and provenance preservation.
4. **Compatibility and security review:** independently review license implications, target-scope handling, sandbox/egress assumptions, and evidence integrity.
5. **Optional runtime integration:** only after stable contracts and reviews; disabled by default, separately authorized per assessment, and never coupled to infrastructure apply/deploy paths.

## Current limitations

- No ARTEX runtime has been installed, configured, or executed by this MTLI change.
- No targets have been scanned or contacted.
- The md-zip format is documented at one pinned source revision but has no stable public schema version; compatibility must be explicitly pinned and re-assessed.
- No MTLI evidence importer or end-to-end ARTEX interoperability is implemented or claimed.
- No ARTEX source code is vendored.
