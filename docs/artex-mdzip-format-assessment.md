# ARTEX `md-zip` Export Format Assessment

## Status

This document records a source-level assessment of the ARTEX findings Markdown-ZIP export at the exact inspected source revision:

- Repository: https://github.com/Interested-Deving-1896/ARTEX
- Upstream provenance: https://github.com/BaaRai/ARTEX
- Inspected commit: `2da648a86574281a769bf7016abb595cc202842f`
- License declared by both repositories: AGPL-3.0
- Assessment date: 2026-12-19
- Status: an independently authored MTLI offline evidence-integrity verifier and metadata-only envelope normalizer are implemented as prototypes; full semantic evidence import and cross-verifier interoperability are not implemented.

The maintained fork and upstream `main` refs were previously compared identical at this SHA. Re-check the fork/upstream comparison before adopting a later revision.

## Supported export shape at the inspected revision

ARTEX documents a findings export format named `md-zip`. It is a ZIP archive containing one Markdown report per finding and, when traffic evidence is bound, evidence directories with this layout:

```text
<finding-report>.md
evidence/<finding_id>/<binding_id>/
  manifest.json
  request.http
  response.http
  request.bin
  response.bin
```

The exporter writes the binding record itself as `manifest.json`. The documented binding record fields are:

- `id`: binding ID (JSON string; Go database type is int64 serialized as a string).
- `finding_id`: standalone finding record ID (JSON string).
- `snapshot_id`: evidence snapshot identity.
- `role`, `note`, `position`, `created_at`.
- `snapshot`: snapshot metadata.

The snapshot metadata currently includes `id`, `source_traffic_id`, `captured_at`, `url`, `method`, `status`, `content_type`, optional `req_head` and `resp_head`, `req_hash`, `resp_hash`, `req_len`, `resp_len`, optional rewrite metadata, and `created_at`.

This is a source-revision-specific description, not a promise that ARTEX has assigned a stable public schema version. The JSON findings export is also serialized from server DTOs, not from a separately published versioned schema. MTLI must not infer a durable JSON contract from TypeScript UI types alone.

## Integrity behavior documented by ARTEX

At the inspected revision, ARTEX includes an offline `artex-evidence-verify` command and a Go `evidence/exportverify` package. Its documented checks include:

1. ZIP structural limits and safe entry names.
2. Required files for each evidence binding directory.
3. Manifest finding/binding directory IDs and nested snapshot ID agreement.
4. Snapshot identity recomputation when all snapshot fields are recognized by that verifier version.
5. Raw request/response body lengths and SHA-256 digests.
6. Rendered `.http` files against the recorded header blocks and body digests.
7. Optional independent archive SHA-256 pinning supplied through a separate trusted channel.

ARTEX explicitly distinguishes internal consistency from sender authenticity. Without an independently obtained archive digest, a self-consistent archive does not prove that it is the exact archive sent by the originating party. A pass also does not prove that findings or bindings were not omitted, that a capture is authentic, that a finding is correct, or that the target remains in the same state.

The `.http` attachments are ARTEX's exported rendering of the exchange, not a byte-exact wire capture.

## MTLI adapter implementation

MTLI now has an independently authored, standard-library-only verifier at `src/mtli/adapters/artex/mdzip.py`. It:

- accepts a local archive path and an optional independently supplied SHA-256 pin;
- reads the archive in place and never extracts members;
- bounds archive bytes (1 GiB), entries (20,000), total expanded bytes (4 GiB), individual members (64 MiB), manifests (4 MiB), and JSON nesting (256 levels) by default; callers may lower or deliberately raise these limits;
- rejects unsafe paths, duplicate ZIP member names, non-regular entries, unsupported evidence layouts, unknown evidence files, incomplete binding directories, duplicate JSON keys, malformed manifests, and excessive JSON nesting;
- checks manifest IDs against their directory names and checks `snapshot_id` against the nested snapshot ID;
- verifies request/response body lengths and SHA-256 values and compares each rendered `.http` member with the recorded header block plus body;
- distinguishes a report-only archive (`no-bound-traffic`) from one with internally consistent evidence bindings;
- reports whether a supplied external digest matched, mismatched, or was absent.

The verifier intentionally reports `snapshot_identity: not_recomputed`. ARTEX's snapshot identity is a Go JSON serialization hash whose compatibility depends on exact field ordering, omission, and normalization behavior. MTLI does not claim to reproduce it. Unknown additive snapshot fields are tolerated but do not become independently verified identity fields.

The verifier is paired with a metadata-only normalizer at `src/mtli/adapters/artex/importer.py` and schema at `schemas/artex-evidence-envelope.schema.json`. The normalizer emits report digests and selected binding metadata, while excluding raw request/response bodies, HTTP headers, full URLs, and report contents. It rejects an externally pinned archive digest mismatch. It does not decide whether a finding is true, prove completeness/authenticity of the original capture, recompute ARTEX snapshot identity, interpret scope as authorization, or trigger remediation. It never contacts ARTEX or a target, executes archive content, launches containers, or mutates infrastructure.

## Validation and remaining gates

Synthetic offline tests cover a valid evidence binding and external digest pin, body digest mismatch, manifest/path ID mismatch, report-only archives, duplicate ZIP members, parent-traversal paths, and excessive JSON nesting. The hosted validation workflow also runs the existing BDFS and registry tests.

Remaining work:

- Compare MTLI results against ARTEX's verifier on sanitized synthetic fixtures, without executing ARTEX or contacting targets.
- Added synthetic hostile-input coverage for duplicate manifest JSON keys, incomplete binding directories, rendered-header mismatch, and archive byte/entry-count limits. Corrupt ZIP member CRC rejection is now covered by a synthetic offline test; finer resource-limit boundary cases and broader adversarial coverage remain follow-up work.
- Validate the metadata-only envelope against its schema in CI and expand hostile-input tests.
- Re-assess the maintained fork revision before supporting later export changes; the current implementation is intentionally tied to the inspected source format.
- Complete AGPL-3.0 compatibility review before copying or linking any ARTEX implementation code. This verifier is independently authored and does not copy ARTEX code.
- Review requirements are deferred by project direction for this development phase. Do not declare the adapter interoperable or enable an optional runtime connection solely on the basis of this deferral; those capabilities still require completed technical interoperability work and explicit operational authorization.

No ARTEX runtime was installed or executed for this assessment. No targets were scanned or contacted. No ARTEX source code was copied into MTLI.


## Cross-verifier compatibility audit (2026-12-22)

The pinned ARTEX verifier source at `evidence/exportverify/verify.go` was inspected directly after the initial MTLI implementation. This source-level comparison is not a runtime cross-verification: the ARTEX Go verifier was not built or executed, and no ARTEX code was copied into MTLI.

| Area | ARTEX verifier at the pinned revision | Current MTLI verifier | Consequence |
|---|---|---|---|
| Grouped exports | Accepts evidence paths with parent grouping directories, provided the final path segments are `evidence/<finding_id>/<binding_id>/<known-file>`. | Requires the evidence directory at archive root with exactly four path segments. | Some valid grouped ARTEX exports are outside the current MTLI compatibility subset. |
| ZIP container | Performs a preflight check, requires a regular file, and refuses ZIP64, multi-disk archives, prepended/trailing bytes, and unsupported central-directory layouts. | Uses Python's ZIP reader and its own path/member/size checks; it does not reproduce all ARTEX preflight refusal rules. | Acceptance/refusal parity is not established for adversarial or unusual ZIP containers. |
| Snapshot identity | Recomputes the snapshot identity when all snapshot fields are recognized; reports when unknown fields prevent recomputation. | Checks only that top-level `snapshot_id` equals nested `snapshot.id`; always reports identity as not recomputed. | MTLI can accept metadata that ARTEX would reject for a known-field identity mismatch. This is a material interoperability gap. |
| Result model | Separates refused inputs, failed checks, report-only exports, and passing exports; reports per-binding consistency and bounded failure details. | Raises an exception for malformed inputs and returns a simpler archive-level outcome. | The result APIs are intentionally not drop-in equivalents. |
| Evidence content | Checks body bytes, rendered attachments, CRC/read failures, and the recognized snapshot identity. | Checks body bytes, rendered attachments, and ZIP read/CRC failures, but not snapshot identity. | Internal content checks overlap, but do not constitute full verifier parity. |

### Compatibility decision

The MTLI verifier remains a conservative, source-revision-pinned subset and must not be described as equivalent to ARTEX's verifier. Before claiming cross-verifier compatibility, add sanitized synthetic fixtures that cover at least: (1) grouped evidence paths; (2) known-field snapshot identity mismatch; (3) unknown additive snapshot fields; (4) ZIP64 and non-canonical central-directory refusal; and (5) report-only exports. Run the same fixtures through the pinned ARTEX verifier and MTLI in an isolated offline test harness, then compare normalized outcomes without requiring identical diagnostics.

Snapshot-identity parity is deliberately deferred. The upstream verifier implementation is AGPL-3.0; do not copy, vendor, link, or translate its implementation into MTLI until the project has completed its licensing review. Any future independent implementation needs a documented field/serialization contract and independent tests. Review requirements are deferred by project direction for this development phase; that deferral does not establish parity or approve code reuse.

Until these gates are met, the metadata-only envelope's `verification_outcome` means only that the current MTLI subset passed. It must not be interpreted as ARTEX-verifier parity or as semantic validation of a finding.
