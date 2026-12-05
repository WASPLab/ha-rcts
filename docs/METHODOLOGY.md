# Contribution Attribution and Measurement Methodology

**Methodology Version:** 0.1.0-draft

**Status:** Reference methodology for HA-RCTS v0.1.0. The approved attribution, classification, counting and measurement rules remain subject to empirical evaluation and cross-model reliability assessment.

## Methodological Authority

This document is authoritative for intellectual attribution, contribution classification, research decision identification, interaction semantics, counting and reference metrics. Assistants MUST consult applicable rules. Machine-readable structures and constraints are defined by the JSON schemas in `schemas/`.

## 1. Scope and unit of analysis

Track substantive intellectual contributions observable within a declared research project, reporting period, and evidence scope. A contribution is a distinct intellectual input that introduces, changes, challenges, justifies, evaluates, or synthesizes research content. A message can contain zero, one, or several contributions. Repetition, formatting, routine administration, and purely mechanical execution do not automatically qualify.

A research decision record represents a substantive proposal or choice, including proposals not yet adopted. An interaction records a participant's response to a proposal or contribution. These are separate units and must not be summed into a single contribution total.

## 2. Contribution classification

| Type | Definition |
|---|---|
| Origination | Introduces a substantive idea, hypothesis, or proposal |
| Refinement | Substantively develops or modifies an existing idea |
| Alternative | Proposes a distinct alternative to an existing approach |
| Critique | Identifies a limitation, inconsistency, risk, or counterargument |
| Justification | Supplies substantive reasoning or evidence supporting a claim or choice |
| Validation | Contributes a substantive evaluation, verification method, or result |
| Synthesis | Integrates existing inputs into a substantively new understanding |

Use one primary type per contribution for mutually exclusive counts. Identify independently meaningful intellectual inputs before classification. Select the primary type according to the principal intellectual function in the preceding research context, not a fixed category priority. As a reference heuristic, ask whether the remaining input would still constitute a meaningful intellectual contribution if another input were removed; if so, separate records may be justified. Otherwise preserve additional applicable functions as secondary tags without increasing the count. The `secondary_tags` field is mandatory and may be an empty array; tags must be unique and must not repeat the primary type. Disclose material classification ambiguity and submit it to human review. A critique can also generate an interaction record, linked to the contribution, without increasing the contribution count twice.

## 3. Attribution rules

- Attribute the earliest evidenced introduction of an idea within the declared scope; this is not a claim of global originality.
- Attribute later substantive refinements separately, preserving the original proposal's attribution.
- Do not attribute an idea to the AI merely because it restates or polishes a human proposal, or vice versa.
- Use joint attribution only when evidence supports inseparable co-development; sequential distinct contributions should normally receive separate records.
- Distinguish individual, joint, uncertain, and unknown attribution. For uncertain attribution, preserve candidate participants and the reason for uncertainty; for unknown attribution, do not invent candidates.
- Distinguish explicit agreement or disagreement from adoption or rejection. Silence and topic continuation do not establish either.
- Preserve external sources and prior work references; do not credit a participant with originating an externally sourced idea merely because they introduced it into the conversation.
- Treat attribution review and scientific validation as separate processes.

### Participant classification

Each registered participant MUST have a known `participant_type` (`human` or `AI`) and `participation_scope` (`internal` or `external`). Internal participants are part of the research project team; external participants contribute from outside that team, irrespective of organizational affiliation. Neither field permits unknown or null. Do not infer classification or decision authority. If evidence is insufficient, retain the evidence and unresolved attribution rather than inventing a participant record. Attribution uncertainty remains distinct from participant classification.

### Attribution object constraints

Attribution classifications are mutually exclusive. `participant_ids` and `candidate_ids` MUST contain unique registered participant IDs. Individual attribution requires exactly one confirmed participant and no candidates; rationale may be null. Joint attribution requires at least two confirmed participants and no candidates. Uncertain attribution requires no confirmed participants and at least one candidate. Unknown attribution requires both arrays to be empty. Joint, uncertain, and unknown attribution MUST include a nonempty rationale. The rationale field is mandatory even when null is permitted.

Do not assign fractional intellectual credit or numerical attribution confidence scores in the reference model. Attribution is embedded in the parent record; it has no independent identifier or revision history. Preserve corrections in the parent record's revision history. For partially established attribution, separate independently identifiable contributions when possible. If an inseparable input has unresolved complete attribution, classify it as uncertain and explain established and uncertain involvement in the rationale; list plausible registered contributors as candidates, not confirmed contributors. If no defensible registered candidate exists, use unknown and explain the limitation. Never populate both participant arrays simultaneously. The initial model does not encode partially confirmed attribution as a separate machine-readable category.

## 4. Research record model

The following logical descriptions summarize the reference model; the nine JSON schemas are authoritative for exact fields and constraints.

| Record | Logical record description |
|---|---|
| Participant registry | Participant ID, display label, participant type, participation scope, model version (nullable), revision history |
| Research Decision Log | Decision ID, description, origin attribution, origin contribution ID, rationale, status, linked contributions, evidence references, revision history |
| Contribution Log | Contribution ID, description, attribution, primary type, secondary tags, decision IDs (array may be empty), evidence references, review status, revision history |
| Reconciliation Log | Reconciliation ID, record kind, duplicate and canonical IDs, rationale, initiating actor, evidence, effective time, status, review status, revision history |
| Interaction Log | Interaction ID, actor ID, target kind and ID, target participant IDs, interaction type, condition (nullable), evidence references, linked contribution ID (nullable), review status, revision history |

Maintain project and session IDs, participant IDs, types, and participation scopes, reporting scope, methodology version, and available timestamps or sequence numbers. Use stable evidence references such as session/message IDs, document versions, or researcher-supplied excerpts. Never fabricate missing references or timestamps.

When `origin_contribution_id` is not null, the decision’s `origin_attribution` must match the referenced contribution’s `attribution` in kind, confirmed participant IDs and candidate IDs (compare ID sets without regard to order). Rationales need not be identical; contradictory rationales require semantic review. Apply the requirement to the same record state or supported historical cutoff. If attribution is corrected, review both records and make any necessary evidence-supported corrections through their respective revision histories; never silently overwrite either record. Unresolved discrepancies must be reported and affected metrics withheld as unavailable.

### Evidence classification and chronology

Evidence records use stable project-unique IDs and may support multiple decisions, contributions, or interactions. The source type is one of `conversation`, `document`, `code`, `experiment`, `dataset`, or `other`. The source reference identifies the original source using an available reference or a clearly marked local reference; use null when unavailable.

Evidence provenance is recorded independently of intellectual attribution. The mandatory `source_participant_ids` array identifies registered participants who produced the original evidence. IDs must be unique within the array and resolve to the participant registry. Multiple producers may be recorded; use an empty array when producers cannot be established or are not applicable. Producing evidence does not by itself establish intellectual contribution, origination, agreement, adoption, or authority. During legacy migration, map known source actors only to registered participants and disclose unresolved provenance where applicable.

Record `sequence` (nonnegative integer) and `timestamp` (ISO 8601 date-time with offset) independently. Either or both may be null. Sequence values are interpreted within their source/session context; do not infer a global chronology from unrelated sequences. Disclose chronology gaps affecting cutoff-based metrics.

Preserve original wording in exact quotations. Record an exact quotation (`exact_quote`) or a summary (`summary`) when content is retained. If no content is retained, both `excerpt_or_summary` and `representation` are null. Original-source accessibility is classified as `available`, `partially_available`, or `unavailable`; this is independent of whether a previously captured excerpt remains accessible. Accessibility does not establish authenticity, integrity, or scientific validity. Preserve evidence revision history and minimize sensitive content.

Legacy `sequence_or_timestamp` values are migrated only when their meaning and format are established. Preserve the original snapshot, document mappings and gaps, and flag unresolved required source classifications. Cryptographic evidence integrity is deferred to the project backlog.

Supported decision statuses: proposed, under review, adopted, rejected, deferred, superseded. Preserve status transitions and evidence. Supported interaction types: agreement, disagreement, acceptance, rejection, challenge, request for justification. Review status (e.g., unreviewed, reviewed, disputed) is independent of attribution certainty.

## 5. Reference metrics

A narrower reporting scope or cutoff may be requested and must be stated explicitly. Compute metrics on effective eligible records resolved under Section 12 within `project_id`, `project_scope`, and `coverage.cutoff`, using the latest effective revision at that cutoff. Disclose unknown coverage or cutoff and any exclusions. Report counts and denominators alongside percentages. A zero denominator produces N/A, not zero percent. Do not silently exclude uncertain or unknown records.

| Metric | Reference calculation |
|---|---|
| Contribution distribution | Contributions in attribution bucket b divided by all eligible contributions |
| Research decision origination distribution | Research decisions in origin attribution bucket b divided by all eligible research decisions |
| Origination contribution distribution | Origination contributions in attribution bucket b divided by all eligible origination contributions |
| Contribution type distribution | Contributions of a primary type divided by all contributions |
| Participant refinement rate | Refinement contributions exclusively attributed to participant divided by all contributions exclusively attributed to that participant |
| Joint contribution rate | Jointly attributed contributions divided by all contributions |
| Unresolved attribution rate | Uncertain or unknown contributions divided by all contributions |
| Proposal adoption rate | Adopted proposals divided by all eligible proposals originated by the specified participant/group |
| Proposal rejection rate | Rejected proposals divided by the same eligible proposal population |
| Agreement rate | Explicit agreement interactions divided by explicit agreement plus disagreement interactions for the specified actor and target group |
| Challenge Rate (CR) | Challenge interactions divided by all distinct interaction records for the specified actor and target scope, including conditional interactions |

Multiply ratios by 100 for percentages. For proposal metrics, the default cohort includes all originated research decisions within the declared scope and cutoff, regardless of status. Count each distinct decision once using its effective status at the cutoff; only adopted decisions enter the adoption numerator and only rejected decisions enter the rejection numerator. Report the full status distribution, including superseded and unresolved decisions. Confirmed participant-specific rates use exclusively attributed origins; disclose excluded uncertain, unknown and joint origins and report joint cohorts separately without fractional credit. Historical adoption (ever adopted by cutoff, when history is sufficient) and resolved-only rates (adopted or rejected at cutoff) may be separately labeled supplementary metrics with explicit denominators. Adoption and rejection rates do not directly measure intellectual quality. For interaction metrics, count distinct recorded responses, not repeated paraphrases; report the response counts and scope. Challenge Rate includes all six interaction types in its denominator and only challenge interactions in its numerator. It does not measure critical thinking quality; broader critical engagement metrics are deferred. Agreement rates describe observed expressed positions, not unexpressed attitudes. Exclude conditional positions from the agreement denominator and disclose their count; count subsequent explicit unconditional positions separately.

For contribution distribution (CD), research decision origination distribution (RDOD), and origination contribution distribution (OCD), calculate each bucket percentage as 100 × the eligible record count in bucket b / the total eligible record count in the corresponding population. Each eligible record belongs to exactly one bucket; percentages sum to 100% subject to rounding when available and the denominator is nonzero. Use disjoint buckets: individual human, individual AI, mixed human–AI joint, human-only joint, AI-only joint, uncertain, and unknown. External participants remain eligible for human–AI metrics and are classified by type. Participation scope is independent: confirmed records may be reported as internal-only, external-only, or mixed-scope; unresolved records remain separately visible. Declare the denominator and exclusions for any scope-filtered metric. Report individual exclusive counts separately. Joint records count once in the overall total; do not assign fractional intellectual credit in the reference model. Any separately requested alternative metric must be disclosed and must not modify attribution records.

### Historical cutoff reconstruction

Use preserved checkpoints, revision histories, status histories and chronological evidence to establish the effective record state at the requested cutoff. Never substitute current values for unknown historical values. If the required state cannot be reliably reconstructed, mark affected metrics unavailable and continue calculating unaffected metrics. Report availability as available, partially available (some metrics supported), or unavailable, and disclose reconstruction gaps. Distinguish 0% (zero numerator with positive denominator), N/A (known zero denominator), and unavailable (insufficient evidence).

### Research decision origination versus contribution origination

Calculate research decision origination distribution from `origin_attribution` in decision records, including all statuses within the declared scope and cutoff. Calculate origination contribution distribution from contribution records whose `primary_type` is `origination`. Apply the same disjoint attribution buckets to both distributions, counting each decision or contribution once in its respective population, including uncertain and unknown records.

A substantive refinement, alternative, validation proposal, or other contribution can originate a new decision when it introduces an independently actionable research choice. Preserve its primary contribution type; do not reclassify it solely because it originates a decision. The two distributions measure different properties and must not be combined into a single origination score. See [SKILL.md](../SKILL.md), Research decision tracking and Reference metrics.

### Illustrative decision origination example (synthetic)

A human proposes baseline comparison (primary type: origination). An AI suggests repeated trials (primary type: refinement), an independently actionable research choice. The human adopts baseline comparison; repeated trials remain proposed.

| Metric | Human | AI |
|---|---:|---:|
| Research decision origination distribution | 1/2 (50%) | 1/2 (50%) |
| Origination contribution distribution | 1/1 (100%) | 0/1 (0%) |

These counts describe recorded initiative, not scientific merit or adoption of the AI refinement.

### Illustrative example (synthetic)

Of 20 contributions, 9 are human-only individual, 6 AI-only individual, 3 mixed joint, and 2 unknown. The respective shares are 45%, 30%, 15%, and 10%. These percentages characterize recorded attribution, not intellectual value. No real research results are represented by this example.

## 6. Significance and influence

Document influence through evidence-linked relationships between contributions, decisions, revisions, and outcomes. A contribution may be influential even if it was not adopted verbatim (e.g., a critique that changes a design). Provide qualitative explanations and supporting references. No validated universal significance score or causal influence metric is proposed at this stage.

## 7. Review, correction, and reporting

At checkpoints, review evidence, classification, attribution, duplicate records, and decision status. Preserve the prior record, correction rationale, reviewer identity when available, and revision identifier. Recompute affected metrics after corrections. Reports should state scope, participants, methodology version, counts, denominators, uncertainty, evidence coverage, and limitations. Clearly distinguish observed contribution from scientific validity, authorship, and accountability.

See [Workflow](WORKFLOW.md), [Design Principles](DESIGN_PRINCIPLES.md), and [Limitations](LIMITATIONS.md).

## 8. Decision relationships and revision semantics

Decision relationships are directional: `related_decisions` contains objects with `decision_id` and `relationship_type` (`refines`, `alternative_to`, `supersedes`, `depends_on`, `related_to`). The source decision bears the relationship to the target. No self-links or duplicate pairs; a superseded decision must have an incoming `supersedes` link from its replacement. Do not infer a relationship or adoption without evidence. The origin contribution may have any appropriate substantive primary type. Every decision has a nonempty status history, starting with the earliest evidenced status and null previous status; subsequent entries must chain and the last new status must equal current status. Each entry includes `previous_status`, `new_status`, `actor_id`, `rationale`, `evidence_refs`, `effective_at`; unknown actor, rationale or time may be null, but adoption requires an identifiable authorized actor and evidence. Lifecycle transitions are flexible and evidence-based; ordinary transitions do not create duplicate revisions. See [decision schema](../schemas/decision.schema.json).

Preserve revision order when timing is unknown and disclose inability to reconstruct historical cutoffs. Revision rules: store only changed top-level attributes, with matching keys in `prior_values` and `new_values` and at least one actual change. Revision IDs are project-unique. Never change record identifiers or edit prior revision entries; append a correction instead. Reason is mandatory; actor and effective time may be null when unknown. Evidence references may be empty for appropriate administrative corrections, but attribution corrections require sufficient evidence. See [revision schema](../schemas/revision.schema.json).

## 9. Contribution record constraints

All nine contribution fields are required. Use exactly one primary type from the seven defined classifications. The mandatory `secondary_tags` array may be empty. Secondary tags use the same enumeration, are unique, and MUST NOT repeat the primary type; they do not affect reference counts. Decision IDs may be empty; otherwise maintain reciprocal decision–contribution links. Each contribution MUST reference at least one evidence record; existence of a reference does not establish evidence sufficiency. Preserve stable contribution IDs through revisions. Count each distinct contribution once at project level regardless of decision links, with equal counting weight (not equal intellectual value). Do not add an acceptance status, significance weight, or independent timestamp/session field. Capture acceptance and rejection through interactions, and adoption through decision status. Derive original chronology from evidence where available; disclose gaps and do not equate evidence time with record creation time. See [contribution schema](../schemas/contribution.schema.json).

## 10. Research interaction semantics

All eleven interaction fields are required. Each interaction has one registered actor, one existing decision or contribution target, and exactly one type: `agreement`, `disagreement`, `acceptance`, `rejection`, `challenge`, or `request_for_justification`. Record separate independently expressed positions or responses to distinct targets; do not automatically record agreement in addition to acceptance. `target_participant_ids` contains unique, evidenced registered participants and may be empty when unknown; self-directed interactions are permitted and should be distinguished from interpersonal interactions. At least one evidence reference is required. `condition` is null for unconditional positions, otherwise a nonempty description of the condition. Record substantive, evidenced conditional positions and preserve their conditions; record subsequent explicit unconditional positions separately. Never infer satisfaction or withdrawal of a condition without sufficient evidence. For reference agreement metrics count unconditional agreement and disagreement only; disclose excluded conditional records. `linked_contribution_id` is null unless a substantive intellectual contribution arises from the interaction itself; shared evidence alone does not establish a link. When attribution is confirmed, the actor must be compatible with the linked contribution attribution. Do not infer adoption or rejection of a decision from an interaction without evidence of authorized action. Preserve stable interaction IDs through revisions. Derive chronology from evidence; disclose gaps and do not equate evidence time with record creation time. Count each interaction once at project level; do not multiply counts by target participants. See [interaction schema](../schemas/interaction.schema.json).

Additional interaction metrics and directional target-group rules remain deferred. A high agreement rate alone does not establish bias or scientific quality.

## 11. Checkpoint structure and validation

The reference [checkpoint schema](../schemas/checkpoint.schema.json) integrates the five primary record collections and the reconciliation collection, with embedded attribution and revision objects. All 19 root fields are required; empty collections are permitted. Schema and methodology versions are independently recorded and fixed to `0.1.0` and `0.1.0-draft` for this reference schema. Only cumulative snapshots are supported. Predecessor links are logical, not cryptographic. Preserve earlier exports; record corrections in successor snapshots and parent record revision histories. No separate checkpoint revision history or stored metrics is included.

Coverage boundaries are independent of creation time; disclose missing boundaries, predecessors and historical records when relevant. Evidence sessions must appear in coverage sessions. Review is mandatory metadata; approved and changes_requested require at least one registered reviewer. Authority and evidence sufficiency require review beyond schema validation. Empty coverage limitations do not prove completeness.

Structural validation checks nested schemas and required fields. Contextual validation checks unique IDs, reference resolution, predecessor project and chain consistency, coverage, version compatibility, and preservation of histories; some checks require earlier snapshots. Intellectual validation assesses attribution, substance and evidence. Passing structural checks does not establish intellectual correctness. Metrics are derived separately from fixed records and the declared methodology.

Alternative metrics must be labeled separately with formulas and assumptions; they must not change attribution records.


## 12. Record reconciliation and effective measurement

The [reconciliation schema](../schemas/reconciliation.schema.json) defines twelve required fields. Duplicate reconciliation applies to participant, decision, contribution, interaction and evidence records. Preserve both source and canonical records, stable IDs, and earlier exports. Similar content alone does not establish duplicate identity. Reconciliation does not imply intellectual attribution transfer or reconciliation of related records.

### Lifecycle and approval

The initiating actor may be human or AI. A proposal starts `proposed`; an authorized human may approve or reject it, and may revoke an approved reconciliation. Only effective `approved` reconciliations affect measurement. Record every transition in `revision_history` with prior/new status, reason, responsible actor, supporting evidence and effective time (null if unknown). Explicit human approval is required independently of checkpoint review. Resolve conflicting attribution, classification, status or other substantive content through evidenced, reviewed record revisions before approval. Revocation restores independent eligibility subject to other valid reconciliations; it does not automatically undo record revisions.

### Contextual validation

| ID | Requirement |
|---|---|
| CV-REC01 | Reconciliation IDs are project-unique. |
| CV-REC02 | Source and canonical records exist. |
| CV-REC03 | Both records belong to the specified record kind. |
| CV-REC04 | Source and canonical IDs differ. |
| CV-REC05 | Effective mappings are acyclic. |
| CV-REC06 | Each duplicate has one effective destination, directly referencing an effective canonical record; no effective chains. |
| CV-REC07 | Supporting evidence references resolve. |
| CV-REC08 | Initiating and lifecycle actors resolve; approval, rejection and revocation require authorized human actors and evidence. |
| CV-REC09 | Earlier exported checkpoints remain unchanged. |
| CV-REC10 | Effective mappings prevent duplicate counting. |
| CV-REC11 | Attribution is not silently altered; semantic conflicts require explicit correction before approval. |
| CV-REC12 | Reversal is auditable through lifecycle revisions. |

### Effective Record Resolution Layer (ERRL)

After structural and contextual validation, reconstruct record and reconciliation states at the declared cutoff. Resolve only effective approved mappings, exclude duplicate sources from independent counting, and resolve references to canonical identities in a derived view without modifying stored records. Apply existing scope and eligibility rules and unchanged reference formulas to that view. If required historical states or mappings cannot be established, affected metrics are unavailable; continue unaffected calculations. Do not silently resolve conflicting mappings.

Participant references resolve to canonical participant identities; if joint attribution would collapse to one distinct participant or other attribution conflicts arise, explicitly correct and review the affected records before approval. Decision reconciliation affects decision counts and references but not contribution eligibility automatically. Contribution reconciliation uses the canonical attribution and primary classification; consolidate evidence and associations through auditable revisions as needed. Interaction reconciliation requires the same interaction event, not merely repeated wording; conditional and subsequent unconditional responses remain distinct. Evidence reconciliation does not independently reduce contribution or interaction counts. No reconciliation propagates automatically between record kinds.

### Supplementary operational statistics

For each declared scope and cutoff, report stored record count, effective record count, excluded duplicate count, and counts of proposed (pending), approved, rejected and revoked reconciliations. Duplicate Record Rate (DRR) for record kind k is 100 × distinct excluded duplicate records of kind k / stored records of kind k, within the same scope and cutoff. Apply the reference zero-denominator and unavailable conventions. These statistics describe identified duplication and record management, not intellectual value or the true duplication rate.

ERRL is a logical specification; a deterministic implementation and comprehensive conformance tests remain future work.

## 13. Structural and contextual verification

Identifiers and identifier references must contain at least one non-whitespace character; nullable identifiers remain nullable. Human participants have null `model_version`; AI model versions may be null when unknown. Adoption transitions require a nonempty actor identifier and at least one evidence reference. Authority and evidence sufficiency require further review. See [Contextual Validation](CONTEXTUAL_VALIDATION.md) for verification procedures; this methodology remains authoritative for research semantics.

## 14. Coverage and operational approval

Tracking interruptions and inaccessible intervals limit the population of observed records. Report recorded counts within covered intervals, not total contributions across unobserved intervals. Retrospective recovery requires researcher request and accessible evidence; use mixed tracking mode when prospective and retrospective capture coexist. Apply existing cutoff and unavailable conventions. Approval is scoped to the explicitly identified operation or entity; checkpoint review, record review, decision adoption, attribution correction, reconciliation approval and methodology approval are independent. Explicitly identified groups may be approved together. See [Operational Workflow](WORKFLOW.md) for execution procedures.
