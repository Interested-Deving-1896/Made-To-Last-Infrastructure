"""Offline, read-only validation for ARTEX findings md-zip exports.

This adapter intentionally does not extract archive members, execute content,
contact ARTEX, or treat imported scope/finding data as authorization.
"""
from __future__ import annotations

import hashlib
import json
import re
import stat
import zipfile
from collections import defaultdict


class ArtexExportError(ValueError):
    """Raised when an ARTEX md-zip archive is malformed or exceeds limits."""


DEFAULT_LIMITS = {
    "max_archive_bytes": 1 << 30,
    "max_entries": 20_000,
    "max_manifest_bytes": 4 << 20,
    "max_member_bytes": 64 << 20,
    "max_expanded_bytes": 4 << 30,
    "max_json_depth": 256,
}
_EVIDENCE_FILES = {
    "manifest.json", "request.http", "request.bin",
    "response.http", "response.bin",
}
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ID = re.compile(r"^[1-9][0-9]*$")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ArtexExportError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def _check_json_depth(raw, limit):
    depth = 0
    maximum = 0
    in_string = False
    escaped = False
    for byte in raw:
        if in_string:
            if escaped:
                escaped = False
            elif byte == 0x5C:
                escaped = True
            elif byte == 0x22:
                in_string = False
            continue
        if byte == 0x22:
            in_string = True
        elif byte in (0x7B, 0x5B):
            depth += 1
            maximum = max(maximum, depth)
            if maximum > limit:
                raise ArtexExportError(f"manifest exceeds JSON nesting limit {limit}")
        elif byte in (0x7D, 0x5D):
            depth -= 1


def _safe_name(name):
    if not name or name.startswith("/") or "\\" in name:
        raise ArtexExportError(f"unsafe ZIP member name: {name!r}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in name):
        raise ArtexExportError(f"control character in ZIP member name: {name!r}")
    parts = name.rstrip("/").split("/")
    if not parts or any(part in ("", ".", "..") for part in parts):
        raise ArtexExportError(f"unsafe ZIP member path: {name!r}")
    return parts


def _regular_file(info):
    mode = (info.external_attr >> 16) & 0xFFFF
    kind = stat.S_IFMT(mode)
    return kind in (0, stat.S_IFREG)


def _read_limited(archive, info, limit):
    if info.file_size > limit:
        raise ArtexExportError(
            f"{info.filename} is {info.file_size} bytes, over the {limit} byte limit"
        )
    try:
        return archive.read(info)
    except (OSError, RuntimeError, zipfile.BadZipFile, EOFError) as exc:
        raise ArtexExportError(f"cannot read {info.filename}: {exc}") from exc


def _parse_manifest(raw, max_json_depth):
    _check_json_depth(raw, max_json_depth)
    try:
        manifest = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ArtexExportError(f"manifest is not valid UTF-8 JSON: {exc}") from exc
    if not isinstance(manifest, dict):
        raise ArtexExportError("manifest must be a JSON object")
    for key in ("id", "finding_id", "snapshot_id", "snapshot"):
        if key not in manifest or manifest[key] is None:
            raise ArtexExportError(f"manifest is missing required field {key!r}")
    for key in ("id", "finding_id", "snapshot_id"):
        if not isinstance(manifest[key], str):
            raise ArtexExportError(f"manifest field {key!r} must be a string")
    snapshot = manifest["snapshot"]
    if not isinstance(snapshot, dict):
        raise ArtexExportError("manifest snapshot must be a JSON object")
    for key in ("id", "req_hash", "resp_hash", "req_len", "resp_len"):
        if key not in snapshot or snapshot[key] is None:
            raise ArtexExportError(f"snapshot is missing required field {key!r}")
    for key in ("id", "req_hash", "resp_hash"):
        if not isinstance(snapshot[key], str) or not _SHA256.fullmatch(snapshot[key]):
            raise ArtexExportError(f"snapshot field {key!r} must be lowercase SHA-256")
    for key in ("req_len", "resp_len"):
        if isinstance(snapshot[key], bool) or not isinstance(snapshot[key], int) or snapshot[key] < 0:
            raise ArtexExportError(f"snapshot field {key!r} must be a non-negative integer")
    for key in ("req_head", "resp_head"):
        if key in snapshot and not isinstance(snapshot[key], str):
            raise ArtexExportError(f"snapshot field {key!r} must be a string")
    return manifest


def verify_mdzip(path, expected_sha256=None, limits=None):
    """Verify ARTEX md-zip archive consistency without extracting any members.

    Returns a JSON-serializable result. A supplied expected digest is an
    independent pin only if the caller obtained it through a trusted channel.
    """
    bounds = dict(DEFAULT_LIMITS)
    if limits:
        unknown = set(limits) - set(bounds)
        if unknown:
            raise ValueError(f"unknown limit(s): {', '.join(sorted(unknown))}")
        bounds.update(limits)
    if any(isinstance(v, bool) or not isinstance(v, int) or v <= 0 for v in bounds.values()):
        raise ValueError("all limits must be positive integers")

    try:
        with open(path, "rb") as stream:
            digest = hashlib.sha256()
            total = 0
            while True:
                chunk = stream.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > bounds["max_archive_bytes"]:
                    raise ArtexExportError("archive exceeds configured byte limit")
                digest.update(chunk)
        archive_sha = digest.hexdigest()
        if expected_sha256 is not None:
            if not isinstance(expected_sha256, str):
                raise ValueError("expected_sha256 must be a string")
            expected = expected_sha256.removeprefix("sha256:").strip().lower()
            if not _SHA256.fullmatch(expected):
                raise ValueError("expected_sha256 must be 64 hexadecimal digits")
            pin = "matched" if expected == archive_sha else "mismatched"
        else:
            pin = "absent"

        with zipfile.ZipFile(path, "r") as archive:
            infos = archive.infolist()
            if len(infos) > bounds["max_entries"]:
                raise ArtexExportError("archive exceeds configured entry-count limit")
            expanded = sum(info.file_size for info in infos)
            if expanded > bounds["max_expanded_bytes"]:
                raise ArtexExportError("archive exceeds configured expanded-size limit")

            names = set()
            groups = defaultdict(dict)
            for info in infos:
                parts = _safe_name(info.filename)
                normalized = info.filename.rstrip("/")
                if normalized in names:
                    raise ArtexExportError(f"duplicate ZIP member: {normalized!r}")
                names.add(normalized)
                if info.is_dir():
                    if info.file_size:
                        raise ArtexExportError("directory ZIP member carries data")
                    continue
                if not _regular_file(info):
                    raise ArtexExportError(f"non-regular ZIP member: {info.filename!r}")
                if "evidence" not in parts:
                    _read_limited(archive, info, bounds["max_member_bytes"])
                    continue
                if len(parts) != 4 or parts[0] != "evidence":
                    raise ArtexExportError(f"unsupported evidence path: {info.filename!r}")
                finding_id, binding_id, filename = parts[1:]
                if not _ID.fullmatch(finding_id) or not _ID.fullmatch(binding_id):
                    raise ArtexExportError(f"non-canonical evidence IDs in {info.filename!r}")
                if filename not in _EVIDENCE_FILES:
                    raise ArtexExportError(f"unknown evidence member: {info.filename!r}")
                groups[(finding_id, binding_id)][filename] = info

            checked = 0
            for (finding_id, binding_id), members in groups.items():
                missing = _EVIDENCE_FILES - set(members)
                if missing:
                    raise ArtexExportError(
                        f"finding {finding_id} binding {binding_id} is missing: {', '.join(sorted(missing))}"
                    )
                raw_manifest = _read_limited(
                    archive, members["manifest.json"],
                    min(bounds["max_manifest_bytes"], bounds["max_member_bytes"]),
                )
                manifest = _parse_manifest(raw_manifest, bounds["max_json_depth"])
                if manifest["id"] != binding_id:
                    raise ArtexExportError("manifest id does not match binding directory")
                if manifest["finding_id"] != finding_id:
                    raise ArtexExportError("manifest finding_id does not match finding directory")
                snapshot = manifest["snapshot"]
                if manifest["snapshot_id"] != snapshot["id"]:
                    raise ArtexExportError("snapshot_id does not match nested snapshot id")

                for side in ("request", "response"):
                    body = _read_limited(archive, members[side + ".bin"], bounds["max_member_bytes"])
                    head_key = "req_head" if side == "request" else "resp_head"
                    hash_key = "req_hash" if side == "request" else "resp_hash"
                    length_key = "req_len" if side == "request" else "resp_len"
                    if len(body) != snapshot[length_key]:
                        raise ArtexExportError(f"{side}.bin length does not match manifest")
                    body_hash = hashlib.sha256(body).hexdigest()
                    if body_hash != snapshot[hash_key]:
                        raise ArtexExportError(f"{side}.bin SHA-256 does not match manifest")
                    head = snapshot.get(head_key, "").rstrip("\r\n").encode("utf-8")
                    rendered = _read_limited(
                        archive, members[side + ".http"], bounds["max_member_bytes"]
                    )
                    if rendered != head + b"\n\n" + body:
                        raise ArtexExportError(f"{side}.http does not match manifest headers and body")
                checked += 1

        if pin == "mismatched":
            outcome = "fail"
        elif checked == 0:
            outcome = "no-bound-traffic"
        else:
            outcome = "pass"
        return {
            "outcome": outcome,
            "archive_sha256": archive_sha,
            "archive_bytes": total,
            "pin": pin,
            "entries": len(infos),
            "bindings_checked": checked,
            "snapshot_identity": "not_recomputed",
            "notes": [
                "A self-consistent archive does not prove finding completeness or capture authenticity.",
                "Without a trusted external digest, sender-byte authenticity is not established.",
                "Snapshot identity is not recomputed; the nested ID is compared with snapshot_id only.",
            ],
        }
    except (OSError, zipfile.BadZipFile) as exc:
        raise ArtexExportError(f"cannot read ARTEX md-zip archive: {exc}") from exc
