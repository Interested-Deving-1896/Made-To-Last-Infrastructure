"""Offline structural adapters for BDFS v1.0 profile documents.

These functions validate parsed data only. They never inspect paths, invoke BDFS,
or perform filesystem, package, kernel, or boot operations.
"""
from __future__ import annotations

import copy
import re
from collections.abc import Mapping
from typing import Any


class ProfileValidationError(ValueError):
    """Raised when a profile violates the supported MTLI adapter contract."""


_PROFILE_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{2,95}$")
_MODE = re.compile(r"^[0-7]{3,4}$")
_SHA256 = re.compile(r"^[a-f0-9]{64}$")
_PATH_SEGMENT_BAD = re.compile(r"(^|/)\\.{1,2}(/|$)")


def _object(value: Any, name: str) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ProfileValidationError(f"{name} must be an object")
    return dict(value)


def _keys(data: Mapping[str, Any], required: set[str], allowed: set[str], name: str) -> None:
    missing = required - data.keys()
    unknown = data.keys() - allowed
    if missing:
        raise ProfileValidationError(f"{name} missing required fields: {sorted(missing)}")
    if unknown:
        raise ProfileValidationError(f"{name} has unknown fields: {sorted(unknown)}")


def _text(value: Any, name: str) -> None:
    if not isinstance(value, str) or not value:
        raise ProfileValidationError(f"{name} must be a non-empty string")


def _enum(value: Any, choices: set[str], name: str) -> None:
    # JSON Schema enum validation rejects arrays/objects cleanly. Guard the
    # membership test so unhashable Python values produce our stable error.
    if not isinstance(value, str) or value not in choices:
        raise ProfileValidationError(f"{name} must be one of {sorted(choices)}")


def _base(data: dict[str, Any], required: set[str], allowed: set[str], name: str) -> None:
    _keys(data, required, allowed, name)
    if data.get("schema_version") != "1.0":
        raise ProfileValidationError(f"{name} schema_version must be '1.0'")
    if not isinstance(data.get("profile_id"), str) or not _PROFILE_ID.fullmatch(data["profile_id"]):
        raise ProfileValidationError(f"{name} profile_id is invalid")


def normalize_filesystem_hierarchy_profile(profile: Mapping[str, Any]) -> dict[str, Any]:
    """Validate and copy a BDFS filesystem hierarchy profile v1.0."""
    data = _object(profile, "profile")
    allowed = {"schema_version", "profile_id", "description", "target", "path_policies"}
    _base(data, {"schema_version", "profile_id", "target", "path_policies"}, allowed, "profile")
    if "description" in data and not isinstance(data["description"], str):
        raise ProfileValidationError("description must be a string")

    target = _object(data["target"], "target")
    target_allowed = {"distribution", "release", "architecture", "deployment", "init_system", "usr_merge"}
    _keys(target, target_allowed, target_allowed, "target")
    _enum(target["distribution"], {"debian", "devuan", "ubuntu", "custom"}, "target.distribution")
    _text(target["release"], "target.release")
    _text(target["architecture"], "target.architecture")
    _enum(target["deployment"], {"minimal", "desktop", "server", "cloud", "incus-container", "immutable", "recovery", "custom"}, "target.deployment")
    _enum(target["init_system"], {"systemd", "sysvinit", "openrc", "runit", "other"}, "target.init_system")
    if not isinstance(target["usr_merge"], bool):
        raise ProfileValidationError("target.usr_merge must be boolean")

    policies = data["path_policies"]
    if not isinstance(policies, list) or not policies:
        raise ProfileValidationError("path_policies must be a non-empty array")
    seen: set[str] = set()
    policy_allowed = {"path", "owner", "state", "package", "mode", "symlink_policy", "mount_boundary", "notes"}
    for index, raw in enumerate(policies):
        policy = _object(raw, f"path_policies[{index}]")
        _keys(policy, {"path", "owner", "state"}, policy_allowed, f"path_policies[{index}]")
        path = policy["path"]
        if (not isinstance(path, str) or not path.startswith("/") or path.startswith("//")
                or "\\" in path or _PATH_SEGMENT_BAD.search(path)
                or "//" in path or path == "/"):
            raise ProfileValidationError(f"path_policies[{index}].path must be a normalized absolute path")
        if path in seen:
            raise ProfileValidationError(f"duplicate path policy: {path}")
        seen.add(path)
        _enum(policy["owner"], {"distribution", "bdfs", "administrator", "runtime", "shared"}, f"path_policies[{index}].owner")
        _enum(policy["state"], {"immutable", "mutable", "volatile", "generated"}, f"path_policies[{index}].state")
        for field in ("package", "notes"):
            if field in policy and not isinstance(policy[field], str):
                raise ProfileValidationError(f"path_policies[{index}].{field} must be a string")
        if "mode" in policy and (not isinstance(policy["mode"], str) or not _MODE.fullmatch(policy["mode"])):
            raise ProfileValidationError(f"path_policies[{index}].mode is invalid")
        if "symlink_policy" in policy:
            _enum(policy["symlink_policy"], {"forbid", "within-root", "allow-absolute-target", "profile-defined"}, f"path_policies[{index}].symlink_policy")
        if "mount_boundary" in policy:
            _enum(policy["mount_boundary"], {"same-filesystem", "may-cross", "must-not-cross"}, f"path_policies[{index}].mount_boundary")
    return copy.deepcopy(data)


def normalize_linux_distribution_profile(profile: Mapping[str, Any]) -> dict[str, Any]:
    """Validate and copy a BDFS Linux distribution profile v1.0."""
    data = _object(profile, "profile")
    allowed = {"schema_version", "profile_id", "distribution", "release", "architecture", "deployment", "package_manager", "init_system", "usr_merge", "multiarch", "rootfs_profile", "package_staging_root", "repository_metadata", "image_composition"}
    required = {"schema_version", "profile_id", "distribution", "release", "architecture", "deployment", "package_manager", "init_system", "usr_merge", "rootfs_profile"}
    _base(data, required, allowed, "profile")
    _enum(data["distribution"], {"debian", "devuan", "ubuntu"}, "distribution")
    _text(data["release"], "release")
    _text(data["architecture"], "architecture")
    _enum(data["deployment"], {"minimal", "desktop", "server", "cloud", "incus-container", "immutable", "recovery", "custom"}, "deployment")
    _enum(data["package_manager"], {"apt-dpkg"}, "package_manager")
    _enum(data["init_system"], {"systemd", "sysvinit", "openrc", "runit", "other"}, "init_system")
    if not isinstance(data["usr_merge"], bool):
        raise ProfileValidationError("usr_merge must be boolean")
    if "multiarch" in data and not isinstance(data["multiarch"], bool):
        raise ProfileValidationError("multiarch must be boolean")
    _text(data["rootfs_profile"], "rootfs_profile")
    for field in ("package_staging_root", "repository_metadata", "image_composition"):
        if field in data:
            _text(data[field], field)
    return copy.deepcopy(data)


def normalize_linux_kernel_profile(profile: Mapping[str, Any]) -> dict[str, Any]:
    """Validate and copy a BDFS Linux kernel profile v1.0."""
    data = _object(profile, "profile")
    allowed = {"schema_version", "profile_id", "family", "version", "architecture", "source", "build", "artifacts", "delegation"}
    required = {"schema_version", "profile_id", "family", "version", "architecture", "source", "build", "artifacts"}
    _base(data, required, allowed, "profile")
    _enum(data["family"], {"upstream", "downstream", "vendor", "bdfs-external-module"}, "family")
    _text(data["version"], "version")
    _text(data["architecture"], "architecture")

    source = _object(data["source"], "source")
    _keys(source, {"root", "revision"}, {"root", "revision", "patch_series", "config_fragments"}, "source")
    _text(source["root"], "source.root")
    if not isinstance(source["revision"], str) or len(source["revision"]) < 7:
        raise ProfileValidationError("source.revision must contain at least 7 characters")
    for field in ("patch_series", "config_fragments"):
        if field in source and (not isinstance(source[field], list) or any(not isinstance(x, str) for x in source[field])):
            raise ProfileValidationError(f"source.{field} must be an array of strings")

    build = _object(data["build"], "build")
    _keys(build, {"system", "output_root", "out_of_tree"}, {"system", "output_root", "out_of_tree", "toolchain", "config_sha256"}, "build")
    _enum(build["system"], {"kbuild", "other"}, "build.system")
    _text(build["output_root"], "build.output_root")
    if not isinstance(build["out_of_tree"], bool):
        raise ProfileValidationError("build.out_of_tree must be boolean")
    if "toolchain" in build:
        _text(build["toolchain"], "build.toolchain")
    if "config_sha256" in build and (not isinstance(build["config_sha256"], str) or not _SHA256.fullmatch(build["config_sha256"])):
        raise ProfileValidationError("build.config_sha256 must be lowercase SHA-256")

    artifacts = _object(data["artifacts"], "artifacts")
    _keys(artifacts, {"modules", "headers", "debug_symbols", "boot_artifacts"}, {"modules", "headers", "debug_symbols", "boot_artifacts", "package_format"}, "artifacts")
    for field, value in artifacts.items():
        _text(value, f"artifacts.{field}")

    if "delegation" in data:
        delegation = _object(data["delegation"], "delegation")
        _keys(delegation, set(), {"build_engine", "lifecycle_engine"}, "delegation")
        if "build_engine" in delegation and delegation["build_engine"] != "LKF":
            raise ProfileValidationError("delegation.build_engine must be 'LKF'")
        if "lifecycle_engine" in delegation and delegation["lifecycle_engine"] != "LKM":
            raise ProfileValidationError("delegation.lifecycle_engine must be 'LKM'")
    return copy.deepcopy(data)
