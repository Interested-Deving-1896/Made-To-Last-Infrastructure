# Contributing to MTLI

## Scope

Contributions should strengthen agnostic architecture, component contracts, provenance, integration quality, testability, accessibility, or long-term maintainability.

## Before implementation

- Identify the owning repository: MTLI, AICE, or BDFS.
- Prefer a contract or adapter over copying another project's implementation.
- Link the source issue/design and record affected components.
- Check licensing and compatibility before incorporating external code.

## Validation

- Keep tests deterministic and offline wherever possible.
- Use synthetic fixtures; never use real credentials or production data in tests.
- Document platform assumptions, failure modes, and side effects.
- Separate read-only inspection and planning from mutation.

## Pull requests

Use a focused feature branch and describe: motivation, design, source references, tests performed, limitations, and any authorization still required. Draft pull requests are appropriate while design or validation remains incomplete.

## Safety

A contribution or successful CI run does not authorize a merge, live provider mutation, credential operation, release, deployment, or mirror write.
