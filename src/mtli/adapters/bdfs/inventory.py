"""Read-only adapter for BDFS directory-tree manifests.

This module consumes parsed manifest data only. It never walks a filesystem,
follows symlinks, invokes BDFS, mounts devices, or performs privileged work.
"""
from __future__ import annotations

import re
from pathlib import PurePosixPath
from typing import Any

ROOT_KINDS = {
    "repository-source", "kernel-source", "kernel-build", "distro-source",
    "package-staging", "target-rootfs", "btrfs-metadata",
}
ENTRY_TYPES = {"directory", "file", "symlink", "special"}
ROOT_FIELDS = {"schema_version", "manifest_id", "root_kind", "profile_id", "entries"}
ENTRY_FIELDS = {
    "path", "type", "mode", "size", "sha256", "symlink_target",
    "device_id", "owner", "generated",
}
_HEX_SHA256 = re.compile(r"^[a-f0-9]{64}$")
_MANIFEST_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{2,95}$")
_MODE = re.compile(r"^[0-7]{3,4}$")


class ManifestError(ValueError):
    """Raised when a BDFS manifest violates the supported input contract."""


def _safe_relative_path(value: Any) -> str:
    if not isinstance(value, str) or not value or value.startswith("/") or "\\" in value:
        raise ManifestError("entry path must be a non-empty POSIX relative path")
    parts = value.split("/")
    if any(part in {"", ".", ".."} for part in parts):
        raise ManifestError("entry path contains an empty, dot, or parent segment")
    path = PurePosixPath(value)
    if path.is_absolute() or str(path) != value:
        raise ManifestError("entry path is not in canonical relative form")
    return value


def normalize_manifest(manifest: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalize a BDFS v1.0 directory-tree manifest."""
    if not isinstance(manifest, dict):
        raise ManifestError("manifest must be an object")
    unknown = set(manifest) - ROOT_FIELDS
    if unknown:
        raise ManifestError(f"unsupported manifest fields: {sorted(unknown)}")
    if manifest.get("schema_version") != "1.0":
        raise ManifestError("unsupported BDFS manifest schema_version")
    manifest_id = manifest.get("manifest_id")
    if not isinstance(manifest_id, str) or not _MANIFEST_ID.fullmatch(manifest_id):
        raise ManifestError("manifest_id is invalid")
    root_kind = manifest.get("root_kind")
    if not isinstance(root_kind, str) or root_kind not in ROOT_KINDS:
        raise ManifestError("root_kind is not supported")
    if "profile_id" in manifest and not isinstance(manifest["profile_id"], str):
        raise ManifestError("profile_id must be a string")
    entries = manifest.get("entries")
    if not isinstance(entries, list):
        raise ManifestError("entries must be an array")

    normalized_entries = []
    seen_paths = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ManifestError(f"entry {index} must be an object")
        extra = set(entry) - ENTRY_FIELDS
        if extra:
            raise ManifestError(f"entry {index} has unsupported fields: {sorted(extra)}")
        path = _safe_relative_path(entry.get("path"))
        if path in seen_paths:
            raise ManifestError(f"duplicate entry path: {path}")
        seen_paths.add(path)

        kind = entry.get("type")
        if not isinstance(kind, str) or kind not in ENTRY_TYPES:
            raise ManifestError(f"entry {index} has an unsupported type")
        mode = entry.get("mode")
        if not isinstance(mode, str) or not _MODE.fullmatch(mode):
            raise ManifestError(f"entry {index} has an invalid mode")

        item = {"path": path, "kind": kind, "mode": mode}
        if kind == "file":
            size = entry.get("size")
            digest = entry.get("sha256")
            if not isinstance(size, int) or isinstance(size, bool) or size < 0:
                raise ManifestError(f"file entry {index} requires a non-negative size")
            if not isinstance(digest, str) or not _HEX_SHA256.fullmatch(digest):
                raise ManifestError(f"file entry {index} requires a lowercase SHA-256 digest")
            item.update({"size": size, "sha256": digest})
        elif kind == "symlink":
            target = entry.get("symlink_target")
            if not isinstance(target, str):
                raise ManifestError(f"symlink entry {index} requires symlink_target")
            # Preserve the target as data; never resolve or follow it.
            item["symlink_target"] = target

        if "device_id" in entry:
            value = entry["device_id"]
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ManifestError(f"entry {index} has an invalid device_id")
            item["device_id"] = value
        if "owner" in entry:
            if not isinstance(entry["owner"], str):
                raise ManifestError(f"entry {index} owner must be a string")
            item["owner"] = entry["owner"]
        if "generated" in entry:
            if not isinstance(entry["generated"], bool):
                raise ManifestError(f"entry {index} generated must be a boolean")
            item["generated"] = entry["generated"]
        normalized_entries.append(item)

    result = {
        "adapter": "mtli.bdfs.directory-tree-manifest",
        "adapter_version": "0.1.0",
        "source_schema_version": "1.0",
        "manifest_id": manifest_id,
        "root_kind": root_kind,
        "entries": normalized_entries,
    }
    if "profile_id" in manifest:
        result["profile_id"] = manifest["profile_id"]
    return result
