# Runtime resource map

Version: 0.1.0-draft. Routing only; normative requirements remain in their owning resources. Consult this map for each operation, reusing applicable accessible content. Required dependencies must be consulted; conditional dependencies become required when triggered; optional resources never substitute for normative ones. Resolve all referenced schemas and applicable methodological and procedural dependencies recursively. For compound operations take the union of dependencies. Section retrieval is optional where supported; otherwise read the relevant file. Do not assume that a retrieved fragment covers omitted requirements.

## Required dependencies by operation

M = [METHODOLOGY.md](METHODOLOGY.md), W = [WORKFLOW.md](WORKFLOW.md), CV = [CONTEXTUAL_VALIDATION.md](CONTEXTUAL_VALIDATION.md), L = [LIMITATIONS.md](LIMITATIONS.md). Schema names below refer to `../schemas/<name>.schema.json`. W detailed operational instructions delegated from the core apply to the corresponding operation in every row.

| Operation | M sections | W procedure | Schemas / other |
|---|---|---|---|
| Initialize | 1, 3, 4, 11, 14 | Step 1; operational state | participant, checkpoint; checkpoint template; privacy guidance when triggered |
| Pause, resume, end | 14 | Operational state and persistence | Import/export dependencies if performed |
| Identify decision | 1, 3, 4, 8 | Step 3 | None until recording |
| Identify/classify contribution | 1–3, 9 | Step 4 | None until recording |
| Record decision or status transition | 3, 4, 8, 14 | Steps 3, 6; approval scope | decision |
| Record contribution | 2–4, 9 | Step 4 | contribution |
| Track interaction | 3, 4, 10 | Step 5 | interaction when recording |
| Record evidence or participant | 3, 4 | Step 1; delegated instructions | evidence or participant |
| Audit or correct record | 3, 7–10, 12–14 as applicable | Step 9; approval scope | affected schemas; CV |
| Identify duplicates | 12 | Duplicate reconciliation procedure | None until recording |
| Propose/approve/reject/revoke reconciliation | 12–14 | Duplicate reconciliation; reconciliation commands; approval scope | reconciliation, affected schemas; CV |
| Reconciliation status | 12–14 | Duplicate reconciliation; formal report transparency as applicable | affected schemas; CV as applicable |
| Reference metrics / contribution status / interaction analysis | 5, 12–14; 3 for attribution metrics; 2 for contribution classification metrics; 8 for decision-status metrics; 10 for interaction analysis | Step 8; validation outcomes | applicable record schemas; CV; L |
| Research status | 4, 8, 12, 14 | Steps 3, 6 | decision and affected schemas when inspecting structured records |
| Checkpoint generation / export | 11–14 and applicable record semantics (2–4, 8–10) | Step 7; detailed checkpoint and recovery; validation configuration; operational state | checkpoint; [template](../templates/checkpoint.json); CV; privacy guidance when triggered |
| Import / recovery / migration | 11–14 | Detailed checkpoint and recovery; conservative import; validation outcomes | checkpoint; CV; [VERSIONING.md](VERSIONING.md) |
| Structural validation | 13 | Validation configuration; validation outcomes | applicable schemas |
| Contextual validation | 13 and applicable record semantics | Validation outcomes | CV; applicable schemas |
| Formal contribution report | 5–7, 12–14 | Step 10; formal report transparency | applicable schemas; CV; L |
| AI disclosure | 6–7, 14 | Step 10; delegated reporting instructions | supporting records; L; metric dependencies if counts used |
| Preserve records | 11, 14 | Step 11; operational state | export dependencies if generating structured export; privacy guidance when triggered |

## Conditional dependencies

- Any new or modified structured record requires its schema and every transitive `$ref`; referenced participant, evidence and decision/contribution records must be checked where applicable. Consult CV for contextual checks and M for their semantics.
- New decision relationships, attribution changes, conditional interactions, status transitions, revisions, historical cutoffs and reconciliation require the corresponding M sections (3, 8–10, 5, 12–14 as applicable), CV and W procedures. Do not treat the table as exhaustive of compound operations.
- Checkpoint generation always requires the checkpoint template and all referenced schemas. Imports require applicable version and migration checks; incompatible versions cannot be silently accepted.
- Consult [PRIVACY.md](PRIVACY.md) during initialization, preservation or export involving confidential research data. Import, recovery and migration require VERSIONING.md. Checkpoint generation requires all applicable record-level semantics, including evidence, attribution, classification, decision status and interaction rules.
- Reports containing reference metrics inherit metric dependencies. Reports with historical cutoffs inherit reconstruction requirements. Consult L whenever limitations affect interpretation.
- Examples are optional illustrations. Development resources (CHANGELOG, DESIGN_DECISIONS, DESIGN_PRINCIPLES, OBJECTIVES, ROADMAP, CONTRIBUTING, validation reports) are accessible on demand, not default runtime inputs. README and LICENSE are distribution resources.

## Missing resources and authority

Disclose missing required knowledge and the affected operation. Continue unaffected operations without claiming full conformance; do not invent rules. Missing examples do not block normative operations. Missing schemas block claims of structurally conformant export, not evidence collection. Missing metric methodology blocks reference calculation, not normal discussion. Report actual validation outcomes under W. Resource authority is responsibility-based as defined in SKILL.md; this map never overrides normative requirements.
