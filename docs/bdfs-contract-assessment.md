# BDFS Contract Assessment for MTLI

**Assessment basis:** public BDFS `main` source tree and the files listed below, inspected for the initial MTLI foundation. This is a source-level inventory, not a compatibility certification. Record exact commit SHAs before implementing an adapter.

## AICE finding

The AICE repository currently contains only `README.md`, whose content is a project heading and a short description. No source interfaces, schemas, tests, or versioned contracts were present in its inspected tree. Therefore MTLI cannot yet bind to a concrete AICE API. The next AICE step is a reviewed contract proposal, not an invented adapter.

## BDFS candidate contracts

| BDFS source | What it describes | MTLI use candidate | Boundary |
|---|---|---|---|
| `schemas/bdfs/directory-tree-manifest.schema.json` | Deterministic directory-tree inventory, entry types, modes, hashes, and symlink records | Inventory/artifact provenance contract | Relative paths are rooted; symlinks are recorded rather than traversed. Do not assume it is a generic filesystem mutation plan. |
| `schemas/bdfs/filesystem-hierarchy-profile.schema.json` | Target RootFS path ownership/state and path policies | Target filesystem policy adapter | Describes installed RootFS hierarchy, not repository layout or BTRFS subvolume topology. |
| `schemas/bdfs/linux-distribution-profile.schema.json` | Distribution, release, architecture, deployment, package manager, init system, and RootFS profile | Linux platform profile adapter | BDFS currently enumerates Debian, Devuan, and Ubuntu. MTLI must not silently generalize this list. |
| `schemas/bdfs/linux-kernel-profile.schema.json` | Kernel source revision, build system, output paths, artifacts, and delegated engines | Kernel build/artifact capability adapter | Build, install, and boot activation are explicitly separate lifecycle concerns. |
| `include/btrfs_dwarfs/types.h` | BDFS partition, subvolume, image, mount, and event structures | BDFS-specific implementation adapter | Linux kernel C types and BDFS identifiers must not leak into the agnostic core contract. |
| `include/uapi/bdfs_ioctl.h` | Control-device and partition ioctl operations | Low-level BDFS adapter reference | Registration, mount, export, and other ioctl calls can mutate host state; never invoke them during discovery or planning. |

## Proposed first adapter boundary

Implement an MTLI-owned, platform-neutral **Filesystem Inventory and Profile Adapter** first. It should initially be read-only and translate:

- directory-tree manifests into normalized MTLI inventory records;
- BDFS filesystem hierarchy profiles into normalized target path-policy records;
- Linux distribution and kernel profiles into descriptive capability/profile records.

Keep BDFS-native schema documents as source inputs and preserve their schema versions. Do not rewrite or fork their meaning. Any normalized MTLI model must retain the source component ID, source schema identifier/version, and source revision.

A later BDFS runtime adapter may expose partition/image/mount events and operations, but it must separate:
- read-only enumeration and status;
- plan/validation;
- privileged host mutations such as register/unregister, mount/unmount, export/import, snapshot, prune, and writeback.

Every mutating operation requires explicit policy authorization, a visible plan, and appropriate privilege checks. Tests must use synthetic manifests and mocked interfaces; they must not access real block devices or mount filesystems.

## Licensing and ABI caution

BDFS source files include SPDX identifiers such as `GPL-2.0-or-later` and `GPL-2.0-or-later WITH Linux-syscall-note`. The README also advertises an MIT license. Before copying or redistributing any BDFS implementation code, inspect the root LICENSE, file-level notices, dependencies, and applicable compatibility obligations. Prefer a clean adapter that calls documented interfaces over copying implementation internals.

## Follow-up work

- [ ] Agree on AICE's agnostic capability vocabulary and contract ownership.
- [ ] Pin the BDFS source revision used for adapter development.
- [ ] Validate the four candidate JSON schemas with a Draft 2020-12 validator.
- [ ] Define normalized MTLI inventory/profile models and compatibility tests.
- [ ] Implement read-only adapter and synthetic fixtures.
- [ ] Design a separate authorization model before any privileged BDFS runtime operation.
