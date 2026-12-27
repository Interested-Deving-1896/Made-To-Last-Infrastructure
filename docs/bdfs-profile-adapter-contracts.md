# BDFS Profile Adapter Contracts

**Status:** MTLI-authored offline contract adapters, based on the BDFS v1.0 public schemas inspected on 2026-12-18. No upstream schema files are copied into this repository.

## Scope

This milestone adds strict, side-effect-free structural validation for three BDFS profile families:

- Filesystem hierarchy profile: target RootFS path ownership/state policy.
- Linux distribution profile: distribution, release, architecture, deployment and package/build image policy.
- Linux kernel profile: kernel source/build/artifact layout and optional LKF/LKM delegation identifiers.

These profiles are declarative metadata. They do not authorize filesystem changes, package installation, kernel builds, module installation, bootloader changes, or activation.

## Adapter behavior

The adapters accept already-parsed Python mappings and return normalized MTLI-owned mappings. They reject unsupported schema versions, missing required properties, unknown properties, invalid enumerations, malformed profile identifiers, and malformed path/mode/digest values. Input objects are not mutated.

The filesystem hierarchy adapter requires absolute normalized target paths and rejects dot segments, repeated separators, and duplicate policy paths. It does not resolve paths or inspect a host filesystem.

The distribution and kernel adapters validate only declared profile metadata. Paths such as source roots and output roots remain opaque strings because their interpretation is environment-specific; the adapter does not access them.

## Source contracts

Upstream BDFS schema paths:
- `schemas/bdfs/filesystem-hierarchy-profile.schema.json`
- `schemas/bdfs/linux-distribution-profile.schema.json`
- `schemas/bdfs/linux-kernel-profile.schema.json`

The upstream schema files are not redistributed here. MTLI's validators are independently authored and should be tested against upstream conformance fixtures when those are available.

## Limitations

This is not a JSON Schema implementation and does not replace BDFS validation. It intentionally implements a conservative subset of the published v1.0 structural constraints. Full parity requires conformance tests against the upstream schemas, including edge cases and future revisions. Any upstream schema change requires an adapter compatibility review.
