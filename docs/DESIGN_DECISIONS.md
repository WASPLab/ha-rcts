# Design Decision Register

Retrospective development register, not a HA-RCTS checkpoint or formal intellectual attribution log. Approval refers to the project discussions; source locations refer to the cumulative A04 baseline. Integrated means represented in schemas or instructions, specified means documented without executable implementation, planned means roadmap only. Presence does not prove conformance. Earlier decisions are grouped where exact historical decision IDs are unavailable.

| Decision | Approved requirement and rationale | Status | Repository location |
|---|---|---|---|
| Foundation | Open, portable, evidence-based skill; separate contribution, decision and interaction records; preserve human oversight and distinguish quantity from significance | Integrated | SKILL.md; docs/DESIGN_PRINCIPLES.md; docs/METHODOLOGY.md §§1–7 |
| Architecture | Progressive disclosure; consult relevant supporting resources rather than load all knowledge by default | Integrated | SKILL.md §2; docs/DESIGN_PRINCIPLES.md |
| Record model | Stable IDs, explicit attribution uncertainty, evidence provenance, revision histories, checkpoint snapshots; no fractional credit | Integrated | schemas/; docs/METHODOLOGY.md §§3–4, 8–11 |
| A01 | Apache 2.0, validation report directory, distribution without Git metadata | Integrated | LICENSE; validation/; archive inventory |
| A02-001 | Mandatory evidenced conditional positions; separate later unconditional responses | Integrated | SKILL.md; docs/METHODOLOGY.md §§5,10 |
| A02-002 | Principal intellectual function, independence heuristic, secondary tags, human review; accept defensible cross-model variability | Integrated | docs/METHODOLOGY.md §2; docs/LIMITATIONS.md |
| A02-003 | Seven disjoint attribution buckets and explicit denominators | Integrated | docs/METHODOLOGY.md §5 |
| A02-004 | All originated decisions in scope; effective status; supplementary cohorts separately labeled | Integrated | docs/METHODOLOGY.md §5 |
| A02-005 | Challenge Rate, all six interaction types in denominator | Integrated | docs/METHODOLOGY.md §5 |
| A02-006 | Reconstruct cutoff state; distinguish zero, N/A and unavailable | Integrated | docs/METHODOLOGY.md §5; docs/LIMITATIONS.md |
| A02-007 / A03-005 | Generic duplicate reconciliation, preserve originals | Integrated / specified | schemas/reconciliation.schema.json; docs/METHODOLOGY.md §12 |
| A02-008 | Mandatory secondary_tags array, empty allowed, no extra count | Integrated | schemas/contribution.schema.json; docs/METHODOLOGY.md §2 |
| REC-D01–D04 | Preserve records; human approval; direct canonical mapping; reversible reconciliation | Integrated / specified | docs/METHODOLOGY.md §12; docs/WORKFLOW.md |
| REC-D05–D10 | Mandatory status, four lifecycle states, approved only, revision history, cutoff, resolve conflicts | Integrated / specified | schemas/reconciliation.schema.json; docs/METHODOLOGY.md §12 |
| REC-D11–D14 | ERRL, derived effective view, eligible records, unchanged formulas | Specified | docs/METHODOLOGY.md §§5,12 |
| REC-D15–D18 | Canonical references, no automatic cross-kind propagation, explicit semantic corrections, cutoff | Specified | docs/METHODOLOGY.md §12 |
| REC-D19–D20 | Supplementary reconciliation counts and DRR, not intellectual metrics | Specified | docs/METHODOLOGY.md §12 |
| A03-D01 | Adopted status requires actor and evidence | Integrated | schemas/decision.schema.json |
| A03-D02 | Human model version null | Integrated | schemas/participant.schema.json |
| A03-D03 | Non-whitespace identifiers and references | Integrated; exhaustive field audit pending | schemas/; docs/METHODOLOGY.md §13 |
| A03-D04 | Relative references, local registry and format checking | Integrated | docs/WORKFLOW.md, Validation configuration |
| A03-D05 | Dedicated contextual validation specification | Specified | docs/CONTEXTUAL_VALIDATION.md; SKILL.md |
| A03-D06 | Populate initialization placeholders before export | Integrated | docs/WORKFLOW.md |
| Tooling | Deterministic metrics, contextual validation, reliability harness, cross-model evaluation | Planned | ROADMAP.md |

| A04-D01 | Four logical tracking states | Integrated in instructions; behavioral tests pending | SKILL.md §4; docs/WORKFLOW.md |
| A04-D02 | Explicit state transitions | Integrated in instructions; behavioral tests pending | docs/WORKFLOW.md |
| A04-D03 | Checkpoint independent of session termination | Integrated in instructions; behavioral tests pending | SKILL.md §§4,10; docs/WORKFLOW.md |
| A04-D04 | Identified, recorded, preserved distinction | Integrated in instructions; behavioral tests pending | SKILL.md §4; docs/WORKFLOW.md |
| A04-D05 | No unsupported persistence claims | Integrated in instructions; behavioral tests pending | SKILL.md §4; docs/LIMITATIONS.md |
| A04-D06 | Four checkpoint scenarios | Integrated in instructions; behavioral tests pending | SKILL.md §10; docs/WORKFLOW.md |
| A04-D07 | Automation depends on platform capabilities | Integrated in instructions; behavioral tests pending | SKILL.md §10; docs/WORKFLOW.md |
| A04-D08 | Disclose interruptions and gaps | Integrated in instructions; behavioral tests pending | docs/METHODOLOGY.md §14; docs/WORKFLOW.md |
| A04-D09 | Requested evidence-based retrospective recovery | Integrated in instructions; behavioral tests pending | docs/METHODOLOGY.md §14; docs/WORKFLOW.md |
| A04-D10 | Platform-independent preservation | Integrated in instructions; behavioral tests pending | docs/WORKFLOW.md |
| A04-D11 | Explicit reconciliation commands | Integrated in instructions; behavioral tests pending | SKILL.md §13; docs/WORKFLOW.md |
| A04-D12 | Separate identification from approval | Integrated in instructions; behavioral tests pending | SKILL.md §13; docs/WORKFLOW.md |
| A04-D13 | Standard validation outcomes | Integrated in instructions; behavioral tests pending | docs/WORKFLOW.md |
| A04-D14 | Validation failure handling | Integrated in instructions; behavioral tests pending | SKILL.md §10; docs/WORKFLOW.md |
| A04-D15 | Clearly labeled recovery artifacts | Integrated in instructions; behavioral tests pending | SKILL.md §10; docs/WORKFLOW.md |
| A04-D16 | Conservative checkpoint import | Integrated in instructions; behavioral tests pending | docs/WORKFLOW.md |
| A04-D17 | Identifier conflict distinct from semantic duplication | Integrated in instructions; behavioral tests pending | SKILL.md §10; docs/WORKFLOW.md |
| A04-D18 | No arbitrary conflict resolution | Integrated in instructions; behavioral tests pending | SKILL.md §10; docs/WORKFLOW.md |
| A04-D19 | Approval Scope Rule | Integrated in instructions; behavioral tests pending | SKILL.md §11; docs/METHODOLOGY.md §14 |
| A04-D20 | Explicit collective approval | Integrated in instructions; behavioral tests pending | SKILL.md §11; docs/WORKFLOW.md |
| A04-D21 | Formal report transparency | Integrated in instructions; behavioral tests pending | SKILL.md §12; docs/WORKFLOW.md |
| A04-D22 | Minimal intrusiveness | Integrated in instructions; behavioral tests pending | SKILL.md §12; docs/WORKFLOW.md |

## A05 — approved progressive disclosure decisions

| ID | Decision | Status | Location |
|---|---|---|---|
| A05-D01 | Lightweight core target | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D02 | Four logical disclosure levels | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D03 | Runtime/development separation | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D04 | Dedicated resource map | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D05 | Operation dependency matrix | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D06 | Required/conditional/optional dependencies | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D07 | Transitive dependency resolution | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D08 | Section-level retrieval | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D09 | Version-consistent reuse | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D10 | Responsibility-based authority | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D11 | Operation-level graceful degradation | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |
| A05-D12 | Routing cannot override normative rules | Integrated; behavioral tests pending | SKILL.md §2; docs/RESOURCE_MAP.md |

## A06 — Examples and templates

| ID | Approved decision | Implementation status |
|---|---|---|
| A06-D01 | Preserve existing examples | Implemented |
| A06-D02 | Seven attribution buckets | Implemented |
| A06-D03 | Internal and external participants | Implemented |
| A06-D04 | All contribution and interaction types | Implemented |
| A06-D05 | All decision statuses and relationships | Implemented |
| A06-D06 | Multi-checkpoint lifecycle | Implemented |
| A06-D07 | Reconciliation lifecycle | Implemented |
| A06-D08 | Separate expected metrics | Implemented |
| A06-D09 | Reusable result fixtures | Implemented |
| A06-D10 | Example README | Implemented |
| A06-D11 | Template README | Implemented |
| A06-D12 | Synthetic assumptions | Implemented |
| A06-D13 | Non-normative examples | Implemented |
| A06-D14 | Structural and applicable contextual verification | Partial; independent contextual review pending |

## A07 — Release readiness

| ID | Approved decision | Status |
|---|---|---|
| A07-D01 | Experimental release | Documented in A07-A; release review pending |
| A07-D02 | Distinguish specification and empirical readiness | Documented in A07-A; release review pending |
| A07-D03 | Quick start | Documented in A07-A; release review pending |
| A07-D04 | Independent versioning | Documented in A07-A; release review pending |
| A07-D05 | Retain identifiers | Documented in A07-A; release review pending |
| A07-D06 | Contextual verification | Pending verification or release preparation |
| A07-D07 | Independent metric verification | Pending verification or release preparation |
| A07-D08 | Dependency and reference checks | Pending verification or release preparation |
| A07-D09 | License boundaries | Documented in A07-A; release review pending |
| A07-D10 | Contribution guidelines | Documented in A07-A; release review pending |
| A07-D11 | GitHub templates | Documented in A07-A; release review pending |
| A07-D12 | Code of conduct | Documented in A07-A; release review pending |
| A07-D13 | Privacy guidance | Documented in A07-A; release review pending |
| A07-D14 | Release gate | Pending verification or release preparation |
| A07-D15 | Release metadata and notes | Pending verification or release preparation |
| A07-D16 | Defer empirical tooling | Documented in A07-A; release review pending |
| A07-D17 | Cumulative traceability | Documented in A07-A; release review pending |

## Open verification items

- Verify all earlier contextual rule identifiers and requirements against the consolidated specification; checkpoint rules are now grouped into six entries. Do not assume one-to-one preservation of earlier rule IDs.
- Specify and test executable ERRL behavior, including revocation, scope boundaries and historical reconstruction. No executable ERRL is supplied.
- Confirm lifecycle transition history, authorization and evidence through contextual checks; structural validation alone cannot establish these.
- Verify every identifier reference and every earlier approved decision against exact source text and tests before release. This register groups decisions and is not an exhaustive historical reconstruction.
- Version identifiers remain unchanged despite draft schema changes; migration and release version policy require review.

Maintain this register and CHANGELOG.md with each approved change. Record new decisions as proposed until explicitly approved; distinguish documentation, executable implementation and executed verification.

## A07-B verification refinements

- A07B-D01: Synthetic authority documented
- A07B-D02: Synthetic consistency distinguished from authenticity
- A07B-D03: Historical cases partially executed
- A07B-D04: 38-rule matrix with unavailable outcomes
- A07B-D05: Independent human review remains pending

- A07B-D06: Explicit versioning dependency for import/recovery/migration — implemented.
- A07B-D07: Conditional privacy routing for initialization/preservation/export — implemented.
- A07B-D08: Explicit applicable metric semantics — implemented.
- A07B-D09: Applicable record semantics for checkpoints — implemented.

## A07-C candidate preparation

RC1 packages approved A07 decisions without changing normative resources. Publication remains blocked by outstanding release-gate checks and owner confirmations.

## RC2 — project contact

Owner confirmed ha-rcts@wasplabs.ca ready; documented as official contact and private reporting channel. No response-time commitment adopted.

## CV-01 — approved correction

CV-D06 requires matching attribution kind and unordered confirmed/candidate ID sets for linked decision origins. Rationale conflicts require semantic review; corrections preserve separate revision histories.

## VAL-01 — approved validation reliability correction

VAL-01-D01–D05: explicit development dependencies, fail-fast date-time preflight, positive and negative cases, structural rerun, and recorded environment versions. Implemented in validation setup and script.

## REL-01–04 — approved release consistency corrections

REL-D01–D07: synchronize release notes and README, consolidate RC2 assessment, preserve changelog history in reverse milestone order, retain draft identifiers, disclose CV-D06 compatibility implications, and require synchronized candidate documentation for future releases.

## Analytics AN01 development extension

User approved AN-D01–AN-D13 and AN01-D01–AN01-D15. Initial validation-only implementation is in `analytics/`. Metric-specific restrictions, effective-record resolution and full rule branch testing remain outstanding. See `analytics/README.md` and `validation/VALIDATION-AN01.txt`.
