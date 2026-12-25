# Licensing and Provenance Assessment

## Current finding: BDFS license metadata is inconsistent

The BDFS repository currently contains:
- a root LICENSE file stating the MIT License;
- a .reuse/dep5 declaration assigning GPL-3.0-only to Files: *;
- a LICENSES/GPL-3.0-only.txt license text.

The top-level MIT license and the REUSE blanket GPL declaration are not
consistent enough to support an unqualified repository-wide license claim.

Inspected source revision:
7e38f8ab69b4bf7f010f5d03a8be1f260a7b3fd2

## MTLI handling

- MTLI does not copy BDFS implementation source, schemas, or license files.
- The initial adapter is independently authored against the documented
  manifest fields and uses a synthetic fixture.
- The registry records the license as requiring upstream clarification.
- Any future vendoring, submodule distribution, binary redistribution, or
  derivative work must wait for a file-level licensing decision and notices
  review with the BDFS maintainers.
- AICE's license remains unverified; its current public repository contains
  only a placeholder README.

This is a technical provenance note, not legal advice or a final legal opinion.
