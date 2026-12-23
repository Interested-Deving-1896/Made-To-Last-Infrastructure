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

## Export contract and offline verifier

The first adapter target is ARTEX's documented findings Markdown-ZIP (`md-zip`) export, assessed in [ARTEX md-zip Format Assessment](artex-mdzip-format-assessment.md).

The inspected revision documents an evidence layout with one Markdown report per finding and, for each bound traffic record, `evidence/<finding_id>/<binding_id>/manifest.json`, `request.http`, `response.http`, `request.bin`, and `response.bin`. The manifest contains a binding record and nested traffic snapshot metadata. The exact fields and integrity rules are recorded in the format assessment and pinned to ARTEX commit `2da648a86574281a769bf7016abb595cc202842f`.

This is a source-revision-specific contract, not a stable versioned public schema. ARTEX's own offline verifier is available at that revision; its behavior is a useful interoperability reference, not an MTLI dependency or a substitute for independent tests. The findings JSON export is serialized from server DTOs and no separately published versioned JSON schema was found. MTLI must not infer a durable JSON contract from UI types alone.

An independently authored MTLI verifier is implemented at `src/mtli/adapters/artex/mdzip.py`. It is read-only and standard-library-only. It bounds archive/member/manifest/expanded sizes and JSON nesting; rejects unsafe paths, duplicate members/keys, unsupported evidence paths, incomplete bindings, and malformed manifests; checks directory IDs and nested snapshot ID agreement; verifies raw request/response lengths and SHA-256 values; verifies rendered `.http` attachments; and optionally compares the whole-archive SHA-256 against a value supplied separately by the operator.

The verifier does not extract members, execute archive content, contact ARTEX or any target, or trigger infrastructure operations. It explicitly does not recompute ARTEX's Go-serialized snapshot identity. A separate normalizer at `src/mtli/adapters/artex/importer.py` now converts a verified archive into the versioned schema `schemas/artex-evidence-envelope.schema.json`. The default envelope is metadata-only: it includes report digests and selected binding metadata/body digests and lengths, but excludes raw request/response bodies, HTTP headers, full URLs, and report contents. A mismatched external archive pin is rejected. A self-consistent archive is not proof of finding completeness, capture authenticity, or finding correctness. A missing external digest is reported as absent, not as a successful sender-authenticity check.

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

Both ARTEX repositories declare AGPL-3.0. This MTLI integration change is documentation, metadata, and independently authored validation code; it does not copy ARTEX source, binaries, or assets. Before vendoring, linking, distributing, or combining ARTEX code with MTLI components, perform a documented license-compatibility review, preserve required notices, and decide whether the resulting distribution and network-service obligations are acceptable.

## Implementation phases

1. **Reference registration:** record both repositories, their relationship, the observed identical snapshot, AGPL-3.0, and the optional security-assurance role.
2. **Contract discovery:** source-level discovery is complete for `md-zip` at the pinned revision; no stable public schema version is claimed.
3. **Offline integrity verifier (implemented):** independently authored MTLI verifier with bounded ZIP handling, manifest/path checks, body digest/length checks, rendered-header checks, optional archive digest pinning, and synthetic tests.
4. **Metadata-only normalization (implemented as prototype):** emit a versioned envelope with report digests and selected evidence metadata while excluding raw bodies, headers, full URLs, and report contents. Validate the envelope schema and keep semantic import and cross-verifier interoperability as separate gates.
5. **Compatibility and security review (deferred):** project direction defers review requirements for this development phase. License implications, target-scope handling, sandbox/egress assumptions, and evidence integrity remain documented decision areas; deferral is not a finding of approval or readiness.
6. **Optional runtime integration:** only after stable contracts and reviews; disabled by default, separately authorized per assessment, and never coupled to infrastructure apply/deploy paths.

## Current limitations

- No ARTEX runtime has been installed, configured, or executed by this MTLI change.
- No targets have been scanned or contacted.
- The md-zip format is documented at one pinned source revision but has no stable public schema version; compatibility must be explicitly pinned and re-assessed.
- MTLI has an offline evidence-integrity verifier and metadata-only envelope normalizer, but not a full semantic evidence importer or end-to-end ARTEX interoperability.
- Snapshot identity is not recomputed by the MTLI verifier; the nested snapshot ID is only compared with `snapshot_id`.
- No ARTEX source code is vendored.
