# Made-To-Last-Infrastructure

**Made-To-Last-Infrastructure (MTLI)** is an evolving, agnostic architecture for building, integrating, operating, and maintaining durable domestic and global infrastructure systems.

MTLI coordinates reusable infrastructure capabilities while preserving the independence, provenance, and release lifecycles of its component projects.

## Foundation

| Layer | Project | Responsibility |
|---|---|---|
| Agnostic core | [Agnostic-Infrastructure-Core-Engine (AICE)](https://github.com/Interested-Deving-1896/Agnostic-Infrastructure-Core-Engine) | Intended home for platform-neutral concepts, contracts, and orchestration boundaries. Its implementation scope is to be specified and validated before adoption. |
| First implementation | [btrfs-dwarfs-framework (BDFS)](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework) | Filesystem and Linux infrastructure implementation, including BTRFS/DwarFS capabilities and its existing kernel, userspace, integration, packaging, schema, and test areas. |
| Assembly and governance | [fork-sync-all (FSA)](https://github.com/Interested-Deving-1896/fork-sync-all) | Repository lifecycle and contribution automation, subject to its authorization gates. |

AICE and BDFS remain independently maintained repositories. MTLI initially integrates them through documented contracts, source references, and versioned component metadata—not by copying their full histories or silently vendoring their code.

## Repository map

- `architecture/` — system boundaries, principles, and reference architecture.
- `components/` — machine-readable component inventory and source mappings.
- `docs/` — integration, lifecycle, and contribution contracts.
- `schemas/` — schemas for component metadata and future interfaces.
- `tests/` — lightweight validation of repository-owned metadata.
- `governance/` — change control, provenance, and safety boundaries.

## Design principles

1. **Agnostic by contract:** keep the core independent of any one operating system, filesystem, cloud, vendor, or provider.
2. **Composable, not monolithic:** integrate independently useful engines through stable interfaces.
3. **Source of truth stays explicit:** each component has a canonical repository and independently managed lifecycle.
4. **Reproducible and auditable:** record versions, compatibility, provenance, tests, and decisions.
5. **Safe by default:** discovery and planning precede mutation; destructive or externally visible operations require explicit authorization.
6. **Long-lived maintainability:** favor documented interfaces, modularity, accessibility, portability, and sustainable operations.

## Current status

This is the initial foundation scaffold. The component registry records the two source projects and their intended roles; it does not claim that AICE interfaces, BDFS integration adapters, or end-to-end deployment workflows are already implemented or validated.

See [Architecture](architecture/README.md), [Component Registry](components/registry.json), [Integration Contract](docs/integration-contract.md), [Source Inventory](docs/source-inventory.md), and [Governance](governance/README.md).

## Contributing

Start with [CONTRIBUTING.md](CONTRIBUTING.md). Changes should be proposed on feature branches and reviewed before integration. MTLI does not authorize live infrastructure changes, credentials, releases, deployments, or downstream mirror writes merely by documenting an integration.

## License

No project-wide license has been selected in this foundation change. Component licenses remain those declared by their respective canonical repositories; see [Source Inventory](docs/source-inventory.md). A root license should be added only after the intended MTLI licensing and compatibility policy is explicitly decided.
