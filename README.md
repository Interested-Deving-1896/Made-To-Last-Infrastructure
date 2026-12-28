# Made-To-Last-Infrastructure

**Made-To-Last-Infrastructure (MTLI)** is an evolving, agnostic architecture for building, integrating, operating, and maintaining durable domestic and global infrastructure systems.

MTLI coordinates reusable infrastructure capabilities while preserving the independence, provenance, and release lifecycles of its component projects.

## Foundation

| Layer | Project | Responsibility |
|---|---|---|
| Agnostic core | [Agnostic-Infrastructure-Core-Engine (AICE)](https://github.com/Interested-Deving-1896/Agnostic-Infrastructure-Core-Engine) | Intended home for platform-neutral concepts, contracts, and orchestration boundaries. Its implementation scope is to be specified and validated before adoption. |
| First implementation | [btrfs-dwarfs-framework (BDFS)](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework) | Filesystem and Linux infrastructure implementation, including BTRFS/DwarFS capabilities and its existing kernel, userspace, integration, packaging, schema, and test areas. |
| Security assurance | [ARTEX](https://github.com/Interested-Deving-1896/ARTEX) | Optional, separately operated security-assessment and evidence source. MTLI includes an offline, read-only verifier and metadata-only evidence-envelope normalizer for ARTEX's pinned `md-zip` format; no target execution or infrastructure mutation is enabled. |
| Community and social infrastructure | [Men's Shed Community Building](https://github.com/Interested-Deving-1896/Men-s-Shed-Community-Building) | Independent, Cowichan Valley community-building project covering participation, skills-sharing, member-led projects, facilities, partnerships, governance, accessibility, and sustainability. MTLI records a planning-level integration only; local authorization and operational facts remain unverified. |
| Assembly and governance | [fork-sync-all (FSA)](https://github.com/Interested-Deving-1896/fork-sync-all) | Repository lifecycle and contribution automation, subject to its authorization gates. |

AICE, BDFS, ARTEX, and Men's Shed Community Building remain independently maintained repositories. MTLI integrates them through documented contracts, source references, and versioned component metadata—not by copying their full histories or silently vendoring their code. The Men's Shed workstream is a community/social-infrastructure programme reference, not a technical engine. Its foundation and DRIPA/accessibility proposals were merged in the canonical repository on 2026-12-27; those repository merges do not imply endorsement, local authorization, consultation, or an operational relationship with the Cowichan Men's Shed.

## Repository map

- `architecture/` — system boundaries, principles, and reference architecture.
- `components/` — machine-readable component inventory and source mappings.
- `docs/` — integration, lifecycle, and contribution contracts.
- `schemas/` — schemas for component metadata and future interfaces.
- `src/mtli/adapters/` — independently authored offline component adapters.
- `tests/` — lightweight validation of repository-owned metadata and adapters.
- `governance/` — change control, provenance, and safety boundaries.

The [Men's Shed Community Building Integration Contract](docs/mens-shed-community-building-integration.md) defines the proposed community/social-infrastructure relationship, local authority and consent boundaries, Indigenous engagement safeguards, privacy, safety, and staged adoption gates.

## Design principles

1. **Agnostic by contract:** keep the core independent of any one operating system, filesystem, cloud, vendor, or provider.
2. **Composable, not monolithic:** integrate independently useful engines through stable interfaces.
3. **Source of truth stays explicit:** each component has a canonical repository and independently managed lifecycle.
4. **Reproducible and auditable:** record versions, compatibility, provenance, tests, and decisions.
5. **Safe by default:** discovery and planning precede mutation; destructive or externally visible operations require explicit authorization.
6. **Long-lived maintainability:** favor documented interfaces, modularity, accessibility, portability, and sustainable operations.

## Current status

This is the initial foundation scaffold with BDFS offline adapter prototypes and an ARTEX `md-zip` offline evidence-integrity verifier pinned to one inspected ARTEX commit. The ARTEX adapter now normalizes verified exports into a versioned, metadata-only MTLI evidence envelope. It omits raw bodies, HTTP headers, full URLs, and report contents; it still does not recompute ARTEX snapshot identity or establish evidence completeness/authenticity. The repository does not claim that AICE interfaces, full BDFS interoperability, full semantic ARTEX evidence import, cross-verifier interoperability, or end-to-end deployment workflows are implemented or validated.

See [Architecture](architecture/README.md), [Component Registry](components/registry.json), [Integration Contract](docs/integration-contract.md), [ARTEX Integration Contract](docs/artex-integration-contract.md), [ARTEX md-zip Format Assessment](docs/artex-mdzip-format-assessment.md), [Source Inventory](docs/source-inventory.md), and [Governance](governance/README.md).

## Contributing

Start with [CONTRIBUTING.md](CONTRIBUTING.md). Changes should be proposed on feature branches and reviewed before integration. MTLI does not authorize live infrastructure changes, credentials, releases, deployments, or downstream mirror writes merely by documenting an integration.

## License

No project-wide license has been selected in this foundation change. Component licenses remain those declared by their respective canonical repositories; see [Source Inventory](docs/source-inventory.md). A root license should be added only after the intended MTLI licensing and compatibility policy is explicitly decided.
