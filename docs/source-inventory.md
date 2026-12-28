# Source Inventory and Provenance

This document records the source projects used to establish MTLI. URLs identify
canonical repositories; they are not copies or submodules.

| Project | Canonical source | Intended MTLI role | Current evidence and caveats |
|---|---|---|---|
| AICE | https://github.com/Interested-Deving-1896/Agnostic-Infrastructure-Core-Engine | Agnostic architectural foundation | The `main` branch currently contains only a project-identification README. Open, unmerged AICE PR #2 (head `07fb3f5e1d79c111d3eeb9438c9381f7e0f268097af782cf7aea1227e02a69ad`) proposes shared-core/profile architecture, a Draft 2020-12 profile schema, and OSP/OOC/FSA fixtures explicitly marked `fixture`; this is a candidate contract, not an accepted or operational interface. No execution/runtime API has been verified. GitHub reports no declared repository license; clarify before reuse or redistribution. MTLI therefore treats AICE as a contract-first foundation reference, not a working runtime dependency. |
| BDFS | https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework | First concrete infrastructure implementation reference | The repository has a substantial source tree and publishes BDFS JSON Schemas, including the directory-tree manifest v1.0 contract. MTLI has independently implemented narrow read-only adapters for the directory-tree manifest and selected filesystem-hierarchy, Linux-distribution, and Linux-kernel profile documents. These validate bounded metadata, not full BDFS behavior. The root MIT LICENSE conflicts with the REUSE .reuse/dep5 blanket GPL-3.0-only declaration; see licensing-assessment.md. No BDFS source or schema is vendored. |
| ARTEX | https://github.com/Interested-Deving-1896/ARTEX | Optional security-assessment and evidence component | Fork of https://github.com/BaaRai/ARTEX; both main refs compared identical at inspected commit 2da648a86574281a769bf7016abb595cc202842f. Both repositories declare AGPL-3.0. MTLI has an independently authored, offline/read-only integrity verifier and metadata-only evidence-envelope normalizer for the pinned md-zip export format. It is not a full semantic importer or runtime integration; no ARTEX source, schema, binary, runtime, or target execution is integrated. See artex-integration-contract.md and artex-mdzip-format-assessment.md. |
| Men's Shed Community Building | https://github.com/Interested-Deving-1896/Men-s-Shed-Community-Building | Community and social infrastructure reference | The canonical repository's foundation PR #1 and DRIPA/accessibility bridge PR #2 were both merged on 2026-12-27. The merged repository documents establish source status only; neither merge establishes endorsement, local authorization, consultation, legal compliance, or an operational relationship with the Shed. Repository metadata declares no license. MTLI adds only a planning-level integration contract; no project content, member data, cultural material, or creative assets are copied. Confirm local authority, source facts, and licensing before operational use or reuse. |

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
- [x] Inspect AICE PR #2 candidate profile schema and architecture at head `07fb3f5e1d79c111d3eeb9438c9381f7e0f268097af782cf7aea1227e02a69ad`; record its unmerged fixture-only status.
- [x] Inspect BDFS JSON Schema contracts and identify narrow read-only adapters.
- [x] Inspect ARTEX upstream/fork relationship, repository layout, README, and security policy.
- [x] Inspect ARTEX md-zip export structure at the pinned source revision and implement a narrow offline integrity verifier.
- [ ] Confirm BDFS file-level licensing and reconcile MIT / REUSE metadata.
- [ ] Obtain AICE contract direction and license clarification from maintainers.
- [ ] Complete ARTEX AGPL-3.0 compatibility review before any code reuse, linking, or distribution.
- [x] Add a versioned metadata-only ARTEX evidence-envelope normalizer with schema validation and privacy-focused synthetic tests.
- [ ] Complete semantic finding import and cross-verifier interoperability before describing the adapter as a full importer.
- [ ] Add further BDFS adapters only after independent compatibility fixtures and review.

## Men's Shed integration follow-up

- [x] Register the community/social-infrastructure project as an independent planning reference.
- [x] Add an MTLI integration contract covering local authority, member-led priorities, Indigenous engagement, accessibility, safety, privacy, and staged adoption.
- [ ] Confirm the repository license before reusing or redistributing any project material.
- [ ] Confirm the relationship and scope with authorized Cowichan Men's Shed representatives before operational or public representation.
- [x] Revisit the two upstream PRs after their status changed; both are merged. Continue to distinguish repository merge status from local authorization, endorsement, consultation, and operational adoption.
