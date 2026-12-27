# Men's Shed Community Building Integration Contract

**Status:** Planning/reference integration; not an adopted policy or operational programme.  
**Canonical project:** [Interested-Deving-1896/Men-s-Shed-Community-Building](https://github.com/Interested-Deving-1896/Men-s-Shed-Community-Building)  
**Local context:** Cowichan Valley, British Columbia, Canada.  
**Integration class:** Community and social infrastructure.

## 1. Purpose and architectural placement

MTLI covers durable infrastructure systems and the human, organizational, physical, and digital foundations needed to sustain them. The Men's Shed Community Building project adds a community/social-infrastructure workstream: a structured way to support belonging, participation, skills-sharing, mentorship, member-led projects, partnerships, safe facilities, governance, and long-term sustainability.

This is a **peer workstream in MTLI's wider infrastructure portfolio**, not a low-level AICE engine, a BDFS filesystem implementation, or a security-assurance component. It should retain its own repository, identity, governance, and delivery lifecycle. MTLI provides the cross-project architecture, provenance, integration boundaries, and reusable governance patterns.

## 2. Source status and provenance

At the time of this integration proposal, the canonical repository's main branch contains only a minimal README. Its substantive foundation and DRIPA/accessibility integration material are present in open draft PRs:

- [Men's Shed foundation PR #1](https://github.com/Interested-Deving-1896/Men-s-Shed-Community-Building/pull/1) proposes a foundation brief, source register, staged roadmap, and governance/safeguards.
- [DRIPA and accessibility bridge PR #2](https://github.com/Interested-Deving-1896/Men-s-Shed-Community-Building/pull/2) is stacked on PR #1 and proposes a carefully bounded connection to FSA policy-reference work.

Neither PR is merged. MTLI therefore records the project and its proposed workstreams as a planning reference; it does not claim the PR content is adopted, operational, or approved by the Cowichan Men's Shed.

The project repository currently declares no license. No source files, policies, logos, photographs, member data, or other creative materials are copied into MTLI. Resolve licensing and provenance before any reuse or redistribution.

## 3. Workstream map

The proposed community-building scope is organized into these complementary areas:

1. **Community, welcome, and participation:** welcoming pathways, orientation, volunteering, inclusion, feedback, and member-defined participation.
2. **Skills, projects, and mentorship:** member-led making, peer learning, mentorship, training, and consent-based skills sharing.
3. **Workshop, facilities, and safety:** facility requirements, equipment stewardship, risk assessment, training, supervision, maintenance, and emergency readiness.
4. **Partnerships and community connections:** mutually agreed relationships with local organizations, other Sheds, funders, educational institutions, service groups, and Indigenous participants/communities.
5. **Governance and sustainability:** decision rights, financial controls, succession, funding readiness, continuity, and accountable operations.
6. **Communications and digital access:** accurate public information, accessible content, privacy-conscious collaboration, and maintainable digital tooling.
7. **Indigenous engagement and accessibility:** relationship-led engagement with appropriate authority, consent, reciprocity, fair compensation and recognition, cultural-material stewardship, plus a distinct disability-accessibility workstream.

These are planning categories, not statements that any activity, partnership, facility, funding, or service currently exists.

## 4. Authority, consent, and local ownership

The repository is a planning and collaboration resource. It is not the official website, legal entity, governing body, or authorized spokesperson of Cowichan Men's Shed unless authorized representatives explicitly establish that relationship.

The Shed's authorized members or governing body retain authority over its identity, mission, membership, priorities, governance, policies, public communications, facilities, activities, partnerships, fundraising, and commitments. MTLI contributors and automation must not make decisions or representations in the Shed's name.

Any real-world implementation must be locally validated and explicitly authorized. No external contact, consultation, fundraising, publication, or operational commitment is performed by this integration.

## 5. Indigenous engagement: invitation, not presumption

A public expression of interest in Indigenous carvers or mentors is not permission, partnership, representation, consultation, or consent. Any future relationship must be invited and shaped through appropriate community-recognized channels, with the relevant people and rights-holders retaining authority over their participation, protocols, knowledge, and permissions.

Safeguards include:
- no inference of Indigenous identity, Nation membership, title, authority, consent, or consultation outcomes;
- voluntary participation, including the ability to decline, pause, set conditions, or withdraw;
- specific agreement on purpose, attribution, recording, storage, reuse, compensation, and recognition before activity;
- no copying, publishing, adapting, or training on cultural knowledge/material without appropriate authorization;
- no sensitive engagement records or cultural material in public Git repositories;
- no claims of Indigenous endorsement or partnership without explicit confirmation.

FSA's proposed DRIPA policy-reference tooling, if and when accepted and available, may help preserve source provenance and validate public policy metadata. It cannot interpret law, determine legal applicability, establish consent or cultural safety, conduct consultation, or assess disability accessibility. DRIPA, UNDRIP, disability-accessibility law, WCAG, and community protocols must remain distinct.

## 6. Safety, privacy, and data boundaries

- Workshop and tool activities require locally confirmed facility suitability, risk assessment, training, competency, supervision, emergency procedures, and insurance. Repository documents are not safety approvals.
- Collect the minimum personal information necessary. Do not place member lists, contact details, health information, attendance records, incident reports, private correspondence, consent records, or sensitive cultural material in public source control.
- Obtain informed permission before publishing identifiable names, photographs, stories, quotations, or project contributions.
- Keep private engagement and operational records in an appropriate, access-controlled stewardship environment outside this public repository.
- Do not treat health, wellbeing, or social-connection outcomes as performance metrics without an appropriate, consent-based evaluation design.

## 7. Relationship to MTLI, AICE, BDFS, and FSA

| Project | Relationship |
|---|---|
| MTLI | Holds the cross-project architecture, component provenance, integration contract, and portfolio-level governance boundary. |
| AICE | May eventually provide platform-neutral planning or orchestration concepts, but no AICE runtime/API is assumed or required for community decisions. Human authority remains primary. |
| BDFS | May provide optional, independently governed digital storage/backup or infrastructure capabilities only if a concrete need, privacy model, security model, licensing, and local authorization are established. No member or sensitive engagement data is routed into BDFS by this proposal. |
| FSA | May support repository maintenance, documentation checks, source/provenance validation, and CI within explicit authorization gates. It must not contact people, publish in the Shed's name, infer consent, submit grants, accept funds, adopt policy, or trigger real-world activities. |
| ARTEX | No direct integration is proposed. Security-assessment tooling is not a community engagement or safeguarding mechanism. |

No technical subsystem should be introduced merely because it is available. Use the least complex, privacy-preserving capability that the Shed explicitly wants and can govern.

## 8. Staged integration and exit gates

| Stage | Work | Exit gate |
|---|---|---|
| 0 — Repository foundation | Preserve project identity, provenance, scope, and safeguards | Canonical project scope and licensing status are accurately recorded |
| 1 — Local relationship validation | Confirm whether and how authorized Shed representatives want this project associated with the Shed | Explicit confirmation from authorized representatives |
| 2 — Member-led discovery | Identify priorities, capacity, barriers, facilities, and desired outcomes through appropriate processes | Locally validated, member-defined priorities |
| 3 — Operating foundations | Prepare welcome, governance, safety, facilities, privacy, and sustainability options | Each adopted document approved by the appropriate Shed authority and qualified people |
| 4 — Partnerships and activities | Develop mutually agreed partnerships and member-selected activities | Explicit permissions, resources, safety/insurance, and partner agreements |
| 5 — Digital/MTLI integration | Add only justified adapters, automation, or shared services | Privacy/security/licensing review and explicit authorization for each capability |
| 6 — Sustain and improve | Review outcomes, continuity, accessibility, and stewardship | Member-approved review cycle and correction/withdrawal routes |

CI success, repository merges, schema validation, or FSA metadata checks never advance a real-world stage automatically.

## 9. Initial integration acceptance criteria

- [ ] Canonical repository remains independently maintained and linked as the source of truth.
- [ ] Open draft PRs are not described as merged or adopted.
- [ ] Project licensing is clarified before content reuse.
- [ ] Authorized local representatives confirm the relationship and scope before any public or operational representation.
- [ ] Member-defined priorities and local facts are confirmed before implementation planning is treated as authoritative.
- [ ] Indigenous engagement safeguards are retained; no identity, consent, partnership, or cultural knowledge is inferred.
- [ ] Disability accessibility is addressed separately from DRIPA metadata validation.
- [ ] Workshop safety, insurance, and facility claims receive qualified local confirmation.
- [ ] Personal and sensitive records remain outside public Git repositories.
- [ ] Any future AICE/BDFS/FSA integration has a concrete use case, contract, privacy/security boundary, and separate authorization.

## 10. Current limitations

This integration is documentation and registry work only. It does not establish endorsement by Cowichan Men's Shed, a legal or organizational relationship, a confirmed facility or operating schedule, current insurance, active partnerships, funding, Indigenous participation, accessibility conformance, or a delivered community programme. Those matters require confirmation and decisions by the appropriate people.
