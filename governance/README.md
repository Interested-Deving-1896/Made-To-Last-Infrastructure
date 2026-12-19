# MTLI Governance and Change Safety

## Repository roles

- MTLI: cross-project architecture, integration contracts, component registry, and system-level documentation.
- AICE: agnostic core project, with concrete scope to be confirmed from its source and maintainer direction.
- BDFS: canonical implementation of its filesystem and Linux-specific capabilities.
- FSA: repository automation and lifecycle tooling; it is not a grant of permission to execute every available workflow.

## Change lifecycle

1. Open a scoped proposal with rationale, impact, affected contracts, and source provenance.
2. Implement on a dedicated feature branch.
3. Validate with offline tests, fixtures, static checks, and review.
4. Open a draft pull request for review.
5. Merge only after the required review and authorization.
6. Treat live operations, publishing, deployment, credential changes, and downstream propagation as separate authorization decisions.

## Default-deny operational boundary

Documentation, schemas, synthetic fixtures, deterministic local code, and pull-request CI can be developed within the approved scope. This repository scaffold does not authorize:

- merging pull requests;
- changing live infrastructure or external provider state;
- dispatching privileged/live workflows;
- creating, modifying, or rotating credentials or tokens;
- activating production integrations;
- releases, deployments, or publishing;
- writes to OSP/OOC or other mirrors.

Secrets must not be committed. Use least privilege and explicit, auditable approvals for any future operational execution.

## Review

The contributor should review their own contribution to understand and verify it. Additional human or automated reviewers may be requested separately; self-review does not replace required independent review or repository protection rules.
