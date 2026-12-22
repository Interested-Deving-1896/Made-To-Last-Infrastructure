"""Metadata-only normalization for verified ARTEX md-zip exports."""
from __future__ import annotations

import hashlib
import json
import re
import zipfile
from pathlib import PurePosixPath

from .mdzip import ArtexExportError, _parse_manifest, verify_mdzip

ARTEX_SOURCE_REVISION = "2da648a86574281a769bf7016abb595cc202842f"
_REPORT = re.compile(r"^(?:[^/]+)\.md$")


def import_mdzip_metadata(path, expected_sha256=None, limits=None):
    """Return a privacy-preserving MTLI envelope after offline verification.

    Raw request/response bodies, HTTP headers, full URLs, report contents,
    and arbitrary manifest fields are deliberately not copied into the result.
    """
    verification = verify_mdzip(path, expected_sha256=expected_sha256, limits=limits)
    if verification["outcome"] == "fail":
        raise ArtexExportError("external archive digest pin does not match")
    findings = []
    with zipfile.ZipFile(path, "r") as archive:
        names = archive.namelist()
        reports = sorted(
            name for name in names
            if "/" not in name and _REPORT.fullmatch(PurePosixPath(name).name)
        )
        findings = [{"report_sha256": hashlib.sha256(archive.read(name)).hexdigest()} for name in reports]
        bindings = []
        for name in sorted(names):
            parts = name.split("/")
            if len(parts) != 4 or parts[0] != "evidence" or parts[3] != "manifest.json":
                continue
            raw = archive.read(name)
            manifest = _parse_manifest(raw, (limits or {}).get("max_json_depth", 256))
            snapshot = manifest["snapshot"]
            bindings.append({
                "finding_id": manifest["finding_id"],
                "binding_id": manifest["id"],
                "snapshot_id": manifest["snapshot_id"],
                "role": manifest.get("role") if isinstance(manifest.get("role"), str) else None,
                "position": manifest.get("position") if isinstance(manifest.get("position"), int) and not isinstance(manifest.get("position"), bool) and manifest.get("position") >= 0 else None,
                "captured_at": snapshot.get("captured_at") if isinstance(snapshot.get("captured_at"), int) and not isinstance(snapshot.get("captured_at"), bool) and snapshot.get("captured_at") >= 0 else None,
                "method": snapshot.get("method") if isinstance(snapshot.get("method"), str) else None,
                "status": snapshot.get("status") if isinstance(snapshot.get("status"), int) and not isinstance(snapshot.get("status"), bool) else None,
                "content_type": snapshot.get("content_type") if isinstance(snapshot.get("content_type"), str) else None,
                "request_body_sha256": snapshot["req_hash"],
                "request_body_bytes": snapshot["req_len"],
                "response_body_sha256": snapshot["resp_hash"],
                "response_body_bytes": snapshot["resp_len"],
            })
    current_digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            current_digest.update(chunk)
    if current_digest.hexdigest() != verification["archive_sha256"]:
        raise ArtexExportError("archive changed between verification and normalization")
    return {
        "schema_version": "1.0.0",
        "source": {
            "system": "ARTEX",
            "format": "md-zip",
            "verification_profile": "mtli-mdzip-subset-v1",
            "upstream_verifier_parity": "not-established",
            "source_revision": ARTEX_SOURCE_REVISION,
            "archive_sha256": verification["archive_sha256"],
            "verification_outcome": verification["outcome"],
            "external_digest_pin": verification["pin"],
            "snapshot_identity_recomputed": False,
        },
        "summary": {
            "report_count": len(findings),
            "binding_count": len(bindings),
        },
        "findings": findings,
        "evidence_bindings": bindings,
        "privacy": {
            "mode": "metadata-only",
            "raw_bodies_included": False,
            "http_headers_included": False,
            "full_urls_included": False,
            "report_contents_included": False,
        },
        "limitations": [
            "Integrity checks do not establish capture authenticity or finding correctness.",
            "Finding completeness is not established by the contents of this archive.",
            "Snapshot identity is not recomputed by this MTLI importer.",
            "The MTLI verification profile is a conservative subset; parity with the pinned ARTEX verifier is not established.",
            "Imported scope and findings are not authorization to assess or remediate targets.",
        ],
    }
