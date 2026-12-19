# Source Inventory and Provenance

This document records the source projects used to establish MTLI. URLs identify
canonical repositories; they are not copies or submodules.

| Project | Canonical source | Intended MTLI role | Current evidence and caveats |
|---|---|---|---|
| AICE | https://github.com/Interested-Deving-1896/Agnostic-Infrastructure-Core-Engine | Agnostic architectural foundation | The public tree currently contains only a README with a heading and short description. No API, implementation, contract, or license has been verified. MTLI therefore treats AICE as a contract-first foundation reference, not a working runtime dependency. |
| BDFS | https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework | First concrete infrastructure implementation reference | The repository has a substantial source tree and publishes BDFS JSON Schemas, including the directory-tree manifest v1.0 contract. MTLI has independently implemented a narrow read-only adapter against that documented contract. The root MIT LICENSE conflicts with the REUSE .reuse/dep5 blanket GPL-3.0-only declaration; see licensing-assessment.md. No BDFS source or schema is vendored. |
| ARTEX | https://github.com/Interested-Deving-1896/ARTEX | Optional security-assessment and evidence component | Fork of https://github.com/BaaRai/ARTEX; both main refs compared identical at inspected commit 2da648a86574281a769bf7016abb595cc202842f. Both repositories declare AGPL-3.0. ARTEX is an autonomous penetration-testing platform; MTLI currently records it as a reference only. No source, schema, binary, runtime, or target execution is integrated. See artex-integration-contract.md. |

## Provenance rules

- Keep each source project's history, maintainers, issue tracking, and release
  process independent.
- Record exact source commit SHAs for adapter contract inspections.
- Do not treat a default branch name such as main as a reproducible dependency
  pin.
- Do not copy source code, schemas, or binaries without reviewing their license,
  notices, dependencies, and maintenance implications.
- Re-check upstream documentation and compatibility before claiming support.
- Record generated, vendored, or adapted material explicitly, including origin
  and update procedure.

## Follow-up inspection

- [x] Inspect AICE public tree and current contract maturity.
- [x] Inspect BDFS JSON Schema contracts and identify a narrow read-only adapter.
- [x] Inspect ARTEX upstream/fork relationship, repository layout, README, and security policy.
- [ ] Confirm BDFS file-level licensing and reconcile MIT / REUSE metadata.
- [ ] Obtain AICE contract direction and license clarification from maintainers.
- [ ] Identify and confirm a documented/versioned ARTEX export contract before implementing an adapter.
- [ ] Complete ARTEX AGPL-3.0 compatibility review before any code reuse, linking, or distribution.
- [ ] Add adapters for additional BDFS profile schemas only after independent
      compatibility fixtures and review.
