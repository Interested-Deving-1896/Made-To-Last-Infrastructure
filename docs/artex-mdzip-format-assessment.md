# ARTEX `md-zip` Export Format Assessment

## Status

This document records a source-level assessment of the ARTEX findings Markdown-ZIP export at the exact inspected source revision:

- Repository: https://github.com/Interested-Deving-1896/ARTEX
- Upstream provenance: https://github.com/BaaRai/ARTEX
- Inspected commit: `2da648a86574281a769bf7016abb595cc202842f`
- License declared by both repositories: AGPL-3.0
- Assessment date: 2026-12-19
- Status: documented format discovered; no MTLI importer implemented or claimed.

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

## MTLI adapter decision

The first concrete interoperability target should be a **read-only, offline `md-zip` verifier/importer**, not the live ARTEX API and not an autonomous assessment runner.

A future adapter must:

- accept a local archive supplied by an operator; never fetch it from ARTEX or any target;
- impose explicit archive, entry-count, manifest-size, expanded-size, and JSON-depth limits before reading untrusted content;
- reject absolute paths, traversal, duplicate members, unsupported layouts, non-regular entries, duplicate JSON keys, and incomplete binding directories;
- verify request/response body lengths and SHA-256 values and verify each rendered `.http` representation;
- preserve the source commit, archive SHA-256, finding and binding IDs, snapshot metadata, evidence role/order, and verifier outcome;
- report separately whether a trusted external archive digest was supplied and matched;
- distinguish a report-only archive with no bound traffic from an archive with verified bindings;
- treat every finding, severity, asset reference, and scope value as untrusted evidence, never as authorization or a remediation instruction;
- redact secrets and personal/customer data before any fixture or committed output is created;
- never extract archive paths to the filesystem, execute embedded content, contact a target, launch a container, or mutate infrastructure.

The ARTEX verifier's manifest accepts additive unknown binding fields but cannot recompute snapshot identity when snapshot metadata contains unknown fields. MTLI should preserve that distinction rather than silently claiming full verification.

## Remaining gates

- Pin and re-assess the maintained fork revision when implementation begins; the current assessment is pinned to the SHA above.
- Create sanitized synthetic fixtures that contain no real targets, credentials, cookies, authorization headers, or customer data.
- Implement independent MTLI tests for hostile ZIP inputs, duplicate members/keys, resource limits, manifest/path mismatches, body digest/length mismatches, and rendered-header mismatches.
- Compare MTLI results against ARTEX's verifier on synthetic fixtures, without executing ARTEX or contacting targets.
- Complete AGPL-3.0 compatibility review before copying or linking any ARTEX implementation code. This assessment and a future independently authored parser do not copy ARTEX code.
- Obtain independent review before declaring the adapter interoperable or enabling any optional runtime connection.

No ARTEX runtime was installed or executed for this assessment. No targets were scanned or contacted. No ARTEX source code was copied into MTLI.
