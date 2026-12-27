# MTLI Component Integration Contract

This is the initial integration policy. It is deliberately implementation-neutral and does not claim that an adapter already exists.

## Required component metadata

Every integrated component must declare:

- stable component ID and human-readable name;
- canonical source repository and maintainership;
- component role and capability identifiers;
- supported contract/API versions;
- source commit or release pin for reproducible builds;
- runtime/build dependencies and supported platforms;
- license and required notices;
- health/diagnostic interface, where applicable;
- side-effect classification and required authorization;
- conformance tests and known limitations.

## Adapter requirements

An adapter must:

1. translate explicit MTLI contract types to a source component's documented interface;
2. validate inputs and reject unknown or unsupported contract versions;
3. distinguish planning, read-only inspection, and mutation;
4. expose errors and partial results without silently converting failure into success;
5. support deterministic tests using synthetic fixtures;
6. document timeouts, retries, idempotency, and rollback behavior where relevant;
7. avoid embedding credentials or depending on ambient privileged access;
8. declare compatibility rather than guessing it from a repository name.

## Operation classes

| Class | Examples | Default policy |
|---|---|---|
| Discover | enumerate capabilities, inspect versions | Read-only |
| Plan | calculate intended changes, render a plan | No external mutation |
| Validate | schema checks, compatibility checks, dry-run | No external mutation |
| Apply | modify filesystem, host, cloud, repository, or provider state | Explicit authorization required |
| Publish | release, deploy, mirror, distribute artifacts | Separate explicit authorization required |

A successful plan or dry-run is not authorization to apply it. A CI pass is not authorization to publish or deploy.

## Compatibility

Use semantic versions for MTLI-owned contracts. A breaking contract change requires a major version increment and a migration note. Adapters should declare tested contract ranges and fail closed outside those ranges.

## Initial AICE/BDFS mapping

AICE is the intended owner or coordinator of agnostic concepts, subject to source inspection and agreement. BDFS is the initial implementation reference. The first concrete mapping should be proposed as a separate design change after identifying stable BDFS interfaces in its schemas, protocol definitions, CLI/API, and tests.
