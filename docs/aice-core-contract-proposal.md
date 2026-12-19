# AICE Core Contract Proposal (MTLI-side)

**Status:** proposal for maintainer review; not an existing AICE API or an upstream commitment.

AICE currently publishes only a project-identification README. MTLI therefore records the following proposed minimum contracts as a discussion artifact. They must not be treated as implemented or stable until AICE maintainers accept, version, and publish them in AICE itself.

## Design goals

- Platform-neutral vocabulary; no BDFS, Linux, BTRFS, cloud-vendor, or provider assumptions in the core.
- Declarative capability discovery separated from execution.
- Versioned, machine-readable contracts with explicit compatibility rules.
- Deterministic planning and structured results.
- Side effects visible in the contract and denied by default.
- Adapters own translation to implementation-specific APIs and report their provenance.

## Proposed contract surfaces

| Surface | Minimum responsibility | Must not imply |
|---|---|---|
| Component descriptor | Stable ID, name, version, contract versions, capabilities, provenance, supported platforms | That a component is installed, trusted, or executable |
| Capability descriptor | Typed inputs/outputs, constraints, prerequisites, side-effect classification | That a capability has been invoked |
| Plan | Ordered operations, dependencies, preconditions, expected effects, rollback/compensation notes | Authorization to execute |
| Policy decision | Allow/deny/defer, policy ID/version, reasons, scope | A credential or permission grant outside its scope |
| Execution request | Explicit plan digest, target, requested scope, authorization reference | Permission to exceed the approved scope |
| Result/observation | Status, timestamps, output references, evidence, warnings, failure details | That an operation is safe to repeat |
| Compatibility declaration | Contract version range, adapter version, migration/deprecation policy | Silent compatibility across breaking changes |

## Required invariants

1. Discovery and planning are read-only.
2. Execution is a separate operation requiring an explicit policy decision and authorization reference.
3. Every operation declares whether it is read-only, reversible, destructive, externally visible, privileged, or credential-bearing.
4. Unknown contract versions and unknown operation types fail closed.
5. Secrets are referenced through an approved secret-provider abstraction; they are never embedded in descriptors, plans, logs, or fixtures.
6. Plans and results are serializable and deterministic apart from explicitly identified runtime evidence.
7. Implementations expose structured errors and do not silently downgrade guarantees.
8. Adapters preserve source identity, source version, and the exact contract revision they implement.

## Suggested initial versioning

Use independent semantic versions for the core contract bundle and each adapter contract. A major version may introduce incompatible semantics; a minor version may add optional fields or operations; a patch version may clarify behavior without changing the contract. Define canonical JSON serialization and digest rules before using plan digests for authorization.

## Acceptance path

AICE maintainers should review this proposal, decide which responsibilities belong in AICE, publish normative schemas and conformance fixtures in the AICE repository, and define a release/version policy. MTLI should then implement bindings against those upstream artifacts rather than treating this proposal as normative.

## Non-goals

This proposal does not create an AICE runtime, define a universal infrastructure DSL, authorize live operations, or claim upstream endorsement.
