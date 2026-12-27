# MTLI Governance and Change Safety

## Repository roles

- MTLI: cross-project architecture, integration contracts, component registry, and system-level documentation.
- AICE: agnostic core project, with concrete scope to be confirmed from its source and maintainer direction.
- BDFS: canonical implementation of its filesystem and Linux-specific capabilities.
- FSA: repository automation and lifecycle tooling; it is not a grant of permission to execute every available workflow.

## Change lifecycle

1. Open a scoped proposal with rationale, impact, affected contracts, and source provenance.
2. Implement on a dedicated feature branch.
3. Validate with offline tests, fixtures, and static checks.
4. Open a draft pull request to record the proposed change and validation evidence.
5. Keep merge authorization separate from development authorization; this project phase does not authorize merging.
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

## Review-requirement deferral

By project direction, all review requirements are deferred for the current development phase. No independent reviewer identity or reviewer request is required to continue scoped development. Contributors should still perform technical self-checks and report validation honestly, but those checks are not represented as independent approval. This deferral does not approve a change, waive any future review decision, override repository protection settings, or authorize merging. Review requirements can be reinstated by a later explicit project decision.
