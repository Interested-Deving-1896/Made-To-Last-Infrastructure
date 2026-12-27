# MTLI Architecture

## Purpose

MTLI is the system-level architecture and integration layer for durable infrastructure capabilities. It should make independently developed engines work together without requiring them to share implementation languages, operating systems, vendors, or release schedules.

## Initial logical layers

1. **Agnostic foundation (AICE):** owns or coordinates platform-neutral vocabulary, capability descriptions, contracts, policy boundaries, and orchestration abstractions. These responsibilities are proposed boundaries, not claims about the current AICE implementation.
2. **Infrastructure engines (initially BDFS):** implement concrete capabilities behind explicit contracts. BDFS is the first implementation reference, particularly for storage/filesystem and Linux integration concerns.
3. **Adapters:** translate between MTLI contracts and implementation-specific APIs, CLIs, formats, and providers. Adapters should be independently testable and must not conceal side effects.
4. **Orchestration and lifecycle:** plan, validate, sequence, observe, and report work. Execution permissions remain separate from planning permissions.
5. **Operator and developer surfaces:** documentation, CLI/TUI/GUI/web interfaces, diagnostics, and accessible status reporting may be added as independently scoped components.

## Boundary rules

- MTLI owns cross-project architecture and integration contracts; it does not automatically own the internals of AICE or BDFS.
- AICE should not import BDFS-specific assumptions into agnostic contracts.
- BDFS remains authoritative for its filesystem implementation, build, packaging, and supported-platform claims.
- Integration adapters declare the source API/version they support and fail closed when compatibility is unknown.
- No adapter may turn a read-only discovery operation into a mutation without an explicit execution policy.
- Secrets are never stored in component manifests, test fixtures, logs, or documentation examples.

## Initial integration sequence

1. Establish terminology, component metadata, provenance, and compatibility rules.
2. Inspect AICE source and agree on concrete contracts before implementing bindings.
3. Map BDFS capabilities to those contracts using its existing schemas, protocols, APIs, and tests.
4. Implement offline adapters and synthetic fixtures first.
5. Validate compatibility and failure behavior in CI.
6. Only after review, separately authorize any live integration, workflow activation, release, deployment, or mirror operation.

## Non-goals of this scaffold

This foundation does not merge source repositories, vendor their full code, claim production readiness, enable live workflows, or change provider state.
