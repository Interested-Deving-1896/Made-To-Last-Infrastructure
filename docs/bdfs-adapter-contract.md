# BDFS Inventory Adapter Contract

## Scope

MTLI now contains a first **offline, read-only** adapter for the BDFS
directory-tree-manifest.schema.json v1.0 contract. The upstream contract
describes deterministic inventories rooted at an explicitly selected path.
Entries carry relative paths, types and modes; regular files additionally carry
size and SHA-256; symlinks carry their target as data and are not traversed.

Upstream source:
- Repository: https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework
- Schema: schemas/bdfs/directory-tree-manifest.schema.json
- Inspected upstream commit: 7e38f8ab69b4bf7f010f5d03a8be1f260a7b3fd2

## Adapter behavior

src/mtli/adapters/bdfs/inventory.py accepts an already-parsed manifest and
returns an MTLI-owned normalized data structure. It validates the supported
schema version, manifest identifier, root kind, canonical relative paths,
entry types, modes, file sizes/digests, duplicate paths and symlink targets.

The adapter does not:
- walk or inspect a host filesystem;
- resolve or follow symlinks;
- invoke BDFS commands or kernel interfaces;
- mount, snapshot, import, export, promote, demote, or modify storage;
- perform privileged operations or network access.

## Compatibility and limitations

This is a narrow v1.0 input adapter, not a complete implementation of BDFS.
It intentionally rejects unknown fields so upstream contract changes fail
closed. It does not yet ingest filesystem hierarchy, Linux distribution, or
kernel profiles. Those are separate contracts and should receive separate
adapters after independent fixtures and compatibility review.

The synthetic fixture is authored for MTLI tests. It is not copied from BDFS.
The adapter implementation is independently authored and does not vendor the
upstream schema or source files.

## Validation

Run with PYTHONPATH=src:
python -m unittest discover -s tests -v

The adapter tests cover valid normalization, immutability of input data,
symlink preservation, path traversal rejection, absolute-path rejection,
duplicate paths, malformed digests, unknown fields, and unsupported versions.
