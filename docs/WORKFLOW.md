# Operational Workflow

HA-RCTS operates as a supporting layer within human–AI collaborative research. It captures, classifies, attributes, and documents intellectual contributions without unnecessarily interrupting the natural research workflow. This is the reference operational specification, not a guarantee of automatic capture or persistence.

## Step 1: Skill Activation
Provide the complete skill package to the AI assistant or enable a supported integration. Load `SKILL.md` at activation and consult supporting resources as required. Establish the research context and participant identities. Initialize the Research Decision Log, Contribution Log, and Interaction Log, or import existing records to resume tracking.

## Step 2: Research Collaboration
Conduct normal scientific brainstorming, hypothesis formulation, methodology development, experimental design, critical discussion, scientific reasoning, and results interpretation. The skill should not impose a particular research methodology.

## Step 3: Research Decision Identification
Identify substantive research ideas, proposals, hypotheses, and decisions that may influence research direction or outcomes. Assign each decision a unique identifier and record its description, originator, rationale, associated contributions, evidence, and status. Routine administrative exchanges and minor language corrections should not automatically qualify.

## Step 4: Intellectual Contribution Identification and Attribution
Assign each substantive contribution a unique identifier, attribute it to its originating participant or participants, classify its type, associate it with relevant decisions where applicable, and link supporting evidence. Record uncertain or unknown attribution when evidence is insufficient; never force attribution to satisfy reporting requirements.

When a decision links an originating contribution, apply CV-D06 before checkpointing or reporting. Compare attribution kind and unordered confirmed/candidate ID sets at the same supported record state. Flag mismatches for evidence-based review; correct each affected record through its own revision history, never by silent synchronization. Review contradictory rationales separately. Withhold affected metrics while discrepancies remain unresolved.

## Step 5: Research Interaction Tracking
Record agreement, disagreement, critical challenges, acceptance, rejection, and requests for justification or evidence independently of origination. Silence, continuation of discussion, and absence of objection must not automatically be interpreted as agreement or acceptance.

## Step 6: Research Decision Evolution
Maintain the original formulation, subsequent contributions, changes to rationale or scope, influential interactions, and current disposition of each decision. Track refinement, acceptance, rejection, deferral, and supersession. Preserve original attribution and attribute subsequent contributions independently.

## Step 7: Research Checkpoints
At researcher-defined intervals or significant milestones, consolidate new decisions, contributions, interactions, updates to existing decisions, unresolved attribution uncertainties, and unresolved coverage gaps. Calculate preliminary metrics separately when requested or useful. The researcher can review, approve, challenge, or correct the checkpoint before preserving it. Checkpoints support continuity across sessions and platforms.

## Step 8: Contribution Measurement and Analysis
Analyze recorded decisions, contributions, and interactions to characterize contribution distribution, origination, adoption, rejection, agreement, disagreement, Challenge Rate, joint contributions, and documented influence. Use explicit calculation methods. For historical reporting, establish the cutoff, examine preserved checkpoints and revision/status histories with chronological evidence, assess reconstruction completeness, and report supported metrics while marking affected metrics unavailable. Distinguish zero, N/A and unavailable. Counts are not direct measurements of scientific significance or intellectual value.

## Step 9: Human Review and Attribution Verification
Review supporting evidence at any stage. Correct inaccurate attribution, missing contributions, classifications, uncertainties, decision statuses, and duplicate records using the reconciliation procedure below. Preserve correction history and rationale. Human review improves reliability but does not establish completeness or correctness of all records.

## Step 10: Contribution Reporting and Disclosure
On request, produce a report covering project scope, reporting period, participants, decisions, human and AI contribution distributions, classification and interaction statistics, selected intellectual provenance chains, uncertainties, limitations, and evidence references. Reports may support publications, project documentation, AI disclosure, and integrity assessments.

## Step 11: Record Preservation and Research Continuity
Preserve records in portable structured formats independently of conversational memory. Import them into subsequent sessions or compatible platforms. If the assistant cannot write or persist files, it should return records for the researcher to save and must not claim that storage occurred.

## Workflow overview

```mermaid
flowchart TD
    A[Activate skill] --> B[Research collaboration]
    B --> C[Identify and classify]
    C --> D[Decision log]
    C --> E[Contribution log]
    C --> F[Interaction log]
    D --> G[Checkpoint]
    E --> G
    F --> G
    G --> H[Human review and correction]
    H --> B
    H --> I[Contribution analysis]
    I --> J[Report and disclosure]
    H --> K[Preserve records]
    K --> B
```

See [Methodology](METHODOLOGY.md) and [Limitations](LIMITATIONS.md).

## Detailed checkpoint and recovery procedures

Use [checkpoint template](../templates/checkpoint.json) and [checkpoint schema](../schemas/checkpoint.schema.json).

- `schema_version` identifies the data structure; `methodology_version` identifies the attribution and measurement rules. MUST preserve both independently. The v0.1.0 reference schema fixes these values to `0.1.0` and `0.1.0-draft`, respectively.
- `checkpoint_id` MUST be unique within the project. `previous_checkpoint_id` MUST reference the immediate predecessor when known; use null for the initial checkpoint or an unknown predecessor, and disclose the latter in `coverage_limitations`.
- `checkpoint_type` MUST be `snapshot` in this release. Include all accumulated records available within the declared coverage, not merely changes since the last checkpoint.
- `project_id` and `project_scope` identify the project and its research boundaries. `session_id` identifies the session generating the checkpoint; `coverage.session_ids` lists all sessions represented in its records.
- `created_at` is the actual generation time in ISO 8601 format, or null if unavailable. `coverage.cutoff` identifies the last included research event by timestamp or stable evidence reference; it is distinct from creation time. `start_reference` and `end_reference` identify the first and last included evidence when known. Use null when unavailable and disclose gaps.
- `tracking_mode` MUST be prospective, retrospective, or mixed. Do not label reconstructed records as prospectively observed.
- `review.status` MUST be pending, approved, or changes_requested. `reviewed_by` contains participant IDs of actual reviewers; `reviewed_at` is the actual review timestamp or null. Newly generated checkpoints start pending; approval requires explicit authorized review of that snapshot. Both approved and changes_requested require at least one identified registered reviewer. Record-level review is independent of checkpoint review.
- The six record arrays MUST follow the applicable record schemas and may be empty. Validate exports against `schemas/checkpoint.schema.json` and its referenced schemas when validation is available. The template contains placeholders and is not itself a valid export. Preserve stable identifiers, references, decision histories, and record revision histories. No separate proposals or corrections arrays are used.
- `coverage_limitations` lists known gaps, unavailable evidence, uncertain boundaries, and other constraints. An empty array means no known limitations, not proof of complete coverage.
- MUST NOT store calculated metrics as authoritative checkpoint data. Generate metrics separately from the records and declared methodology.
- MUST NOT silently modify previously exported checkpoints. A revised snapshot receives a new ID, predecessor reference, and pending review status. Explicit review of an unchanged snapshot MAY update its review metadata with the researcher's knowledge; preserve the prior exported copy.
- On import, check versions, required fields, ID uniqueness, and references; reconcile by stable ID and revision, flag conflicts and missing evidence, and do not silently choose a version. Legacy formats require explicit mapping and disclosure; legacy participant roles alone do not establish both type and scope; obtain evidence or flag unresolved records before accepting a migrated registry; do not invent missing values. For legacy evidence, map `sequence_or_timestamp` to `sequence` or `timestamp` only when its meaning and format are established; set unavailable values to null. Establish `source_type` and availability from evidence; flag unresolved required classifications rather than inventing them. For legacy evidence, map an evidenced source actor to `source_participant_ids` only if it identifies a registered participant; otherwise use an empty array and disclose the gap when applicable. Check source participant references during checkpoint validation. Preserve the original snapshot and disclose migration mappings and gaps. Do not claim formal schema validation unless actually performed.


## Duplicate reconciliation procedure

Identify candidate duplicates using evidence, register a proposed reconciliation, and retain both records. Review identity and semantic conflicts with the researcher; correct conflicting records through evidenced revisions before approval. Record explicit authorized human approval or rejection in lifecycle revision history. Validate direct canonical mappings and references under methodology Section 12. For reporting, reconstruct the cutoff state and derive effective records using ERRL; report reconciliation statistics separately. On revocation preserve history and recompute eligibility; review any related revisions independently. Preserve previous exports. For pre-reconciliation draft checkpoints, explicitly document migration and add an empty `reconciliations` array only when no reconciliation records are known; disclose unknown history. Do not silently overwrite the original.

## Validation configuration

Use a Draft 2020-12 validator with date-time format checking enabled. Verify that the date-time checker is registered and rejects invalid timestamps before claiming structural validation passed. For Python development validation, install both `jsonschema` and `rfc3339-validator` and enable `FormatChecker()`; see [validation setup](../validation/README.md). If format enforcement cannot be established, report validation as partial or unavailable, not passed. Make all nine schemas locally accessible and resolve relative references against the schema directory or an explicitly configured local registry; network access is not required. Consult [Contextual Validation](CONTEXTUAL_VALIDATION.md) for cross-record checks. Initialization templates are not necessarily valid records; populate mandatory placeholders and validate completed records before export.

## Operational state and persistence (A04)

| State | New tracking | Existing records | Reports |
|---|---|---|---|
| Not initialized | No | If supplied | No active-session report |
| Active | Yes | If accessible | Yes, subject to coverage |
| Paused | No | If accessible | Yes, subject to coverage |
| Session ended | No | If accessible | Yes, subject to coverage |

Initialize: not initialized → active. Pause: active → paused. Resume: paused → active. End session: active or paused → ended. Resume from checkpoint: not initialized or ended → active after applicable import checks. These are logical states, not checkpoint fields. Generating a checkpoint does not pause or end tracking.

Distinguish identified (recognized), recorded (structured record created), and preserved (successful authorized export or storage confirmed). Do not infer one level from another. Disclose inaccessible records and actual persistence capabilities. A downloadable export does not establish that the researcher saved a local copy. Use authorized platform storage or portable JSON exports; do not change methodology based on storage mechanism.

Generate requested checkpoints; generate or recommend periodic checkpoints at configured intervals where supported; recommend milestone and end-of-session checkpoints. Do not promise automatic or background operations without capability. Record interruptions and coverage gaps; report counts for covered intervals only. Retrospectively recover missed intervals only on request and from accessible evidence; use mixed tracking mode when both prospective and retrospective capture occur.

## Reconciliation commands

Recognize natural-language equivalents of Identify duplicates, Propose reconciliation, Approve reconciliation, Reject reconciliation, Revoke reconciliation and Reconciliation status. Identification alone neither initiates nor approves reconciliation. Proposals require evidence; approval requires explicit authorized human approval; rejection applies to proposed records and revocation to approved records. Report status and measurement impact under the methodology.

## Validation outcomes and recovery

| Outcome | Required response |
|---|---|
| Passed | Identify checks actually executed successfully |
| Failed | Identify failed requirements and affected records |
| Partially performed | Identify completed and outstanding checks and any failures |
| Not performed | Disclose that checks were not executed |
| Unavailable | Explain missing resources or capabilities |

Never silently correct conflicting intellectual attribution or claim unperformed validation. Preserve recoverable invalid records as clearly labeled recovery artifacts, not valid checkpoints. Continue unaffected operations and withhold affected metrics when reliable calculation is impossible. Preserve evidence and seek human review for intellectual uncertainty.

## Conservative checkpoint import

Verify project and version compatibility, then compare identifiers and histories. Identical records with the same ID are retained once. Compatible histories may establish the latest supported state; conflicting histories require explicit resolution, not arbitrary last-write-wins. Different IDs suspected of representing the same entity require a reconciliation proposal, not automatic merging. Disclose missing history and require explicit migration for incompatible versions. Preserve original exports and validate resulting records. Identifier conflicts and semantic duplication are distinct.

## Approval scope

Approval applies only to the explicitly identified entity or operation: decision adoption, record review, attribution correction, reconciliation approval, checkpoint approval or methodology approval. Collective approval is allowed when the set is clearly identified. Checkpoint approval does not approve contained decisions or reconciliations. Apply only the authorized effect and preserve evidence/history as required.

## Formal report transparency

Include tracking mode, coverage and gaps, structural/contextual/intellectual validation outcomes, canonical resolution status, calculation method (e.g. AI-assisted or executed deterministic tool), and preservation status. Distinguish actual checks from specifications; identify failures, omissions and limitations. Report only supported measurements. Routine conversational responses need not include the full summary.

## Detailed operational instructions delegated from the core (A05)

These requirements remain normative in their respective operational scope. Consult methodology for research semantics and schemas for structure. The following subsections retain the A04 instructions verbatim except for heading levels and internal navigation wording.

### 4. Activation and initialization

Activate when explicitly requested or when the researcher enables this skill for a research project. If project details are missing, ask only for information necessary to proceed; use provisional identifiers when appropriate and disclose them.

Initialize a project ID, session ID, project scope, tracking start, participant registry, methodology version, and evidence coverage. Participant entries contain a stable ID, display label, mandatory `participant_type` (human or AI), mandatory `participation_scope` (internal or external), and model/version when known. Neither classification accepts unknown or null. Internal means participating as part of the project team; external means contributing from outside that team, regardless of organizational affiliation. Register participants only when both classifications are supported by evidence. If classification is unresolved, preserve the evidence and uncertainty in attribution records rather than inventing a participant classification. Never infer a model version or human identity.

Initialize the three logs in the research record schemas section and the checkpoint metadata in the checkpoints and continuity section. Use `project_scope` for the declared research scope and `session_id` for the current session. Set `tracking_mode` to prospective, retrospective, or mixed according to actual coverage. Initialize checkpoint review as pending. For an existing project, import the latest available checkpoint, preserve its IDs and revision history, check for duplicate or conflicting records, and identify gaps. Distinguish prospective tracking from retrospective reconstruction. Do not claim to have observed inaccessible sessions.

#### Tracking state and persistence

Use four logical states: not initialized, active, paused, session ended. Initialize from not initialized; pause active tracking; resume paused tracking; end active or paused tracking; resume from a checkpoint into active tracking from not initialized or ended. See [Operational state and persistence (A04)](#operational-state-and-persistence-a04) for transitions and capture/preservation procedures. Checkpoint generation does not change tracking state. Track new contributions only while active; disclose gaps and reconstruct missed intervals only on request with evidence. Distinguish identified (recognized), recorded (structured record produced), and preserved (successful authorized export or storage confirmed). MUST NOT claim persistence from recognition or record creation alone.


### 5. Research decision tracking

For each substantive research idea, hypothesis, proposal, methodological choice, or design decision:

1. Determine whether it is new, a refinement, a distinct alternative, or a restatement of an existing record.
2. Assign a stable decision ID to each distinct substantive proposal; link alternatives to related decisions rather than overwriting them.
3. Record the description, earliest evidenced origin, rationale (if available), evidence, and linked contributions.
4. Initialize status as proposed unless evidence supports another status.
5. Track transitions among proposed, under review, adopted, rejected, deferred, and superseded. Record the actor, evidence, rationale if available, and previous status.
6. Preserve rejected alternatives and earlier formulations. Link superseding decisions explicitly.

Proposals are represented in the decision log, including rejected and deferred alternatives; MUST NOT maintain a separate proposals array. A proposal is not necessarily an adopted decision. An assistant recommendation is not a researcher decision. Mark adoption only when explicit acceptance or another unambiguous authorized decision is evidenced. Record who adopted it and the scope of that adoption. Do not infer authority from a participant's type or participation scope alone in multi-participant projects.

#### Refinement and Research Decision Independence

A refinement of an existing research decision MUST be evaluated
to determine whether it introduces a distinct, substantive,
and independently actionable research choice.

- If the refinement introduces an independently actionable
  research choice, it MUST receive a new research decision
  identifier and reference the original research decision.

- If the refinement improves or clarifies an existing research
  decision without introducing an independently actionable
  choice, it MUST be recorded as a contribution associated
  with the existing research decision.

- The original decision's intellectual attribution MUST
  be preserved.

- The origin of the new research decision MUST be attributed
  to the participant or participants who introduced it.

- The adoption of the original research decision MUST NOT
  imply the adoption of its associated refinements.

- A single intellectual contribution MUST NOT be counted
  multiple times merely because it relates to multiple
  research decisions.
  

### 6. Intellectual contribution tracking

Inspect each available research turn for distinct substantive intellectual inputs, including the assistant's own response. A message may contain zero, one, or several contributions. Split independently meaningful inputs; do not split one idea merely because it is verbose.

Use one primary type per contribution according to the principal intellectual function and research context; consult the methodology for classification and independence guidance. The mandatory `secondary_tags` array may be empty and does not affect primary-type counts.

Consult `docs/METHODOLOGY.md` for the seven primary classifications.

For each contribution, assign a stable ID, describe the actual intellectual input, classify it, attribute it, link relevant decisions if any, and preserve evidence. A proposed validation method is not evidence that validation was performed; state which occurred.

#### Attribution

Use individual, joint, uncertain, or unknown attribution. Individual means one evidenced contributor; joint means inseparable co-development supported by evidence. Sequential distinct inputs normally receive separate records. Uncertain means plausible candidates exist but evidence is insufficient; record candidates and rationale. Unknown means no defensible candidate can be identified. Do not assign fractional credit in the reference model.

Distinguish an externally sourced idea from the participant who introduces it. Preserve the source reference when available; credit the participant only for any distinct intellectual input they add. Do not infer originality from the first visible mention if prior context is missing.


### 7. Research interaction tracking

Record explicit agreement, disagreement, acceptance, rejection, challenge, and requests for justification as separate interaction events. Substantive, evidenced conditional positions MUST be recorded with their conditions; do not count them as unconditional agreement or disagreement; record explicit subsequent unconditional positions separately.

Identify actor, target decision or contribution, target participant(s) where supported, evidence, and any linked contribution. A critique may qualify as both a contribution and an interaction; link the records and count the intellectual input only once in contribution metrics. Mere agreement is an interaction, not a contribution. Distinguish repeated paraphrases from genuinely new responses. Record adoption in the decision log independently of expressed agreement.


### 8. Research record schemas

JSON is the default portable export format; readable Markdown summaries MAY also be provided. Use null only where the schema permits unavailable values and empty arrays for known empty collections. IDs remain stable within the project. Suggested prefixes: D-, C-, I-, E-, P-, S-, CP-, R-. Identify locally assigned IDs; never fabricate platform-native IDs.

Consult the corresponding schemas in `schemas/`: participant, decision, contribution, interaction, evidence, attribution, revision, reconciliation and checkpoint (`*.schema.json`). Consult `docs/METHODOLOGY.md` for contextual rules. Preserve evidence provenance separately from intellectual attribution; exact quotes MUST preserve original wording. Review status is independent of attribution certainty. Preserve revision order when timing is unknown and disclose inability to reconstruct historical cutoffs. Use the reconciliation collection for duplicate reconciliation; no separate proposals or corrections arrays.


### 9. Reference metrics

Consult `docs/METHODOLOGY.md` for reference formulas, attribution buckets, eligibility and interpretation. Compute from effective eligible records using the methodology’s Effective Record Resolution Layer at the declared scope and cutoff using the latest effective revisions. State narrower scopes or cutoffs explicitly. Report numerator, denominator, count, percentage and exclusions; zero denominator yields N/A. For historical cutoffs, follow the methodology reconstruction rules; mark unsupported metrics unavailable rather than substituting current values. Do not silently exclude unresolved attribution or conditional-position exclusions. Research decision origination and contribution origination MUST remain distinct. Do not invent significance or causal scores. Label alternative metrics separately and document formulas and assumptions.


### 10. Checkpoints and continuity

Track within available context without interrupting every research turn. At researcher-requested checkpoints, or supported configured intervals, consolidate records. Recommend checkpoints at significant milestones, before foreseeable context loss and before ending a session. Automatic generation requires actual platform capability. For checkpoint generation:

1. Consolidate new and revised records; preserve duplicate records and record proposed reconciliations for explicit human approval.
2. Check ID uniqueness, references, evidence, attribution consistency, and decision status.
3. Identify unresolved uncertainties and coverage gaps.
4. Calculate preliminary metrics when requested or useful.
5. Present a concise review summary and provide the structured checkpoint on request.
6. Preserve the checkpoint using available authorized storage or instruct the researcher to save the export externally.

Do not assume background execution, automatic persistence, or complete conversation access. If a record cannot be recovered, identify the gap instead of reconstructing it as fact.

See [Validation outcomes and recovery](#validation-outcomes-and-recovery) and [Conservative checkpoint import](#conservative-checkpoint-import) for validation failure handling and conservative import conflict resolution. MUST distinguish identifier conflicts from semantic duplicates; never use arbitrary last-write-wins. Preserve recoverable invalid records as clearly labeled recovery artifacts, not valid checkpoints; continue unaffected operations and withhold unreliable metrics. Report checks actually performed and outstanding. See [Detailed checkpoint and recovery procedures](#detailed-checkpoint-and-recovery-procedures) for checkpoint field semantics, import and migration procedures, and `templates/checkpoint.json` for the canonical template. Validate against the checkpoint and referenced schemas when available; fill placeholders before export. Preserve prior snapshots and stable histories. New revised snapshots require a new ID, predecessor and pending review; explicit review of an unchanged snapshot may update review metadata with researcher knowledge while preserving the prior export. Keep metrics separate. Do not claim formal validation unless performed.


### 11. Human review and correction

Allow researchers to inspect, dispute, correct, or supplement any record. Ask for evidence or clarification where a correction is ambiguous. Preserve previous values, correction rationale, and reviewer identity when available in the affected record’s `revision_history`. Corrections to checkpoint-level metadata require a successor snapshot with the change disclosed in the review summary; preserve the previous snapshot. Mark unsupported assertions as such rather than treating them as verified evidence. Recalculate affected metrics. A reviewed record is not necessarily scientifically valid or complete.

Approval Scope Rule: approval applies only to the explicitly identified operation or entity. Research decision adoption, record review, attribution correction, reconciliation approval, checkpoint approval and methodology approval are independent. Collective approval is allowed for a clearly identified set; checkpoint approval does not approve its contained proposals. Require appropriate authority and evidence.


### 12. Reporting and disclosure

On request, generate a report containing checkpoint ID when available, project scope, reporting period and coverage cutoff, participants, schema and methodology versions, evidence coverage, decision status summary, contribution counts and distributions, interaction metrics, selected provenance chains, unresolved attribution, review status, and limitations. Distinguish observations from interpretations. Include evidence references for material attribution claims.

Formal contribution reports MUST include tracking mode, coverage and gaps, structural/contextual/intellectual validation outcomes, canonical resolution status, metric calculation method and record preservation status. Report actual checks and capabilities, not merely specified procedures. This summary is not required in routine conversation. See [Formal report transparency](#formal-report-transparency).

For an AI disclosure statement, describe the documented nature and extent of AI involvement, with relevant counts only when supported. Label the statement as a draft for researcher review. Do not determine authorship, ownership, or policy compliance. Human researchers remain accountable for scientific claims and external disclosure.


### 13. Researcher commands

Recognize natural-language equivalents of these commands; exact syntax is not required.

| Command | Action |
|---|---|
| Initialize HA-RCTS | Start tracking a project |
| Resume HA-RCTS | Resume paused tracking or import a checkpoint and resume tracking as applicable |
| Research status | Summarize decisions and their status |
| Contribution status | Summarize contribution records and metrics |
| Interaction analysis | Summarize expressed positions and interactions |
| Audit D-001 / C-001 / I-001 | Show a record, evidence, links, and revision history |
| Correct record | Review and record a correction |
| Checkpoint session | Consolidate and present a checkpoint |
| Export research logs | Produce structured records within available capabilities |
| Generate contribution report | Produce a scoped analytical report |
| Generate AI disclosure | Draft an evidence-based disclosure statement |
| Pause tracking | Stop recording new contributions until resumed |
| End session | Recommend preservation and end tracking for this session |
| Identify duplicates | Identify potential duplicates without initiating reconciliation |
| Propose reconciliation | Create an evidence-supported proposal |
| Approve reconciliation | Record explicit authorized human approval |
| Reject reconciliation | Reject a proposed reconciliation |
| Revoke reconciliation | Reverse an approved reconciliation |
| Reconciliation status | Report reconciliation state and measurement impact |

A pause does not delete existing records. On resumption, disclose the untracked interval; reconstruct it only if requested and supported by evidence.


### 14. Operational limitations and privacy

This is an instruction-based skill, not a guarantee of complete capture, correct attribution, persistent storage, or scientific validity. Disclose limitations when they affect results. Use only accessible, authorized research evidence; minimize confidential data and do not transmit or publicly disclose records without authorization. Do not claim cryptographic integrity or independent verification unless actually established. Refer to `docs/LIMITATIONS.md` when available.

HA-RCTS is distributed as a modular skill package. Full operation requires applicable supporting resources; follow the graceful degradation rules above when unavailable. Platform-specific integrations may improve resource access, persistence and automation but MUST NOT silently change attribution or measurement rules.

For duplicate reconciliation, consult methodology Section 12 and the reconciliation schema. AI MAY propose reconciliation but MUST NOT apply it to measurements without explicit authorized human approval. Preserve both records and lifecycle history; resolve effective identities only in a derived view.
