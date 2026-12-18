# Source Inventory and Provenance

This document records the initial source projects used to establish MTLI. URLs identify canonical repositories; they are not copies or submodules.

| Project | Canonical source | Intended MTLI role | Current evidence and caveats |
|---|---|---|---|
| AICE | https://github.com/Interested-Deving-1896/Agnostic-Infrastructure-Core-Engine | Agnostic architectural foundation | Public repository and README are present. The README currently contains only a project heading and short description. Concrete APIs, contracts, implementation maturity, and license must be inspected and confirmed before integration. |
| BDFS | https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework | First concrete infrastructure implementation | Public repository with a substantial source tree, including kernel, userspace, integrations, packaging, schemas, and tests. Its README describes a BTRFS/DwarFS hybrid filesystem framework. MIT is declared in its README; confirm the repository LICENSE file for legal reuse decisions. |

## Provenance rules

- Keep each source project's history, maintainers, issue tracking, and release process independent.
- Record the exact commit or release used by an adapter when implementation work begins.
- Do not treat a default branch name such as `main` as a reproducible dependency pin.
- Do not copy source code into MTLI without reviewing its license, notices, dependencies, and maintenance implications.
- Re-check upstream documentation and compatibility before claiming support.
- Record generated, vendored, or adapted material explicitly, including origin and update procedure.

## Follow-up inspection

- [ ] Inspect AICE complete tree, issues, and proposed API/contract direction with maintainers.
- [ ] Inspect BDFS schemas, protobuf definitions, public interfaces, and relevant tests to identify stable adapter points.
- [ ] Record source commit SHAs and compatibility ranges for the first adapter proposal.
- [ ] Confirm license and notice files for every component included or redistributed.
