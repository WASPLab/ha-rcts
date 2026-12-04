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

## Step 5: Research Interaction Tracking
Record agreement, disagreement, critical challenges, acceptance, rejection, and requests for justification or evidence independently of origination. Silence, continuation of discussion, and absence of objection must not automatically be interpreted as agreement or acceptance.

## Step 6: Research Decision Evolution
Maintain the original formulation, subsequent contributions, changes to rationale or scope, influential interactions, and current disposition of each decision. Track refinement, acceptance, rejection, deferral, and supersession. Preserve original attribution and attribute subsequent contributions independently.

## Step 7: Research Checkpoints
At researcher-defined intervals or significant milestones, consolidate new decisions, contributions, interactions, updates to existing decisions, unresolved attribution uncertainties, and unresolved coverage gaps. Calculate preliminary metrics separately when requested or useful. The researcher can review, approve, challenge, or correct the checkpoint before preserving it. Checkpoints support continuity across sessions and platforms.

## Step 8: Contribution Measurement and Analysis
Analyze recorded decisions, contributions, and interactions to characterize contribution distribution, origination, adoption, rejection, agreement, disagreement, critical engagement, joint contributions, and documented influence. Use explicit calculation methods. Counts are not direct measurements of scientific significance or intellectual value.

## Step 9: Human Review and Attribution Verification
Review supporting evidence at any stage. Correct inaccurate attribution, missing contributions, classifications, uncertainties, decision statuses, and duplicate records. Preserve correction history and rationale. Human review improves reliability but does not establish completeness or correctness of all records.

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
- The five record arrays MUST follow the applicable record schemas and may be empty. Validate exports against `schemas/checkpoint.schema.json` and its referenced schemas when validation is available. The template contains placeholders and is not itself a valid export. Preserve stable identifiers, references, decision histories, and record revision histories. No separate proposals or corrections arrays are used.
- `coverage_limitations` lists known gaps, unavailable evidence, uncertain boundaries, and other constraints. An empty array means no known limitations, not proof of complete coverage.
- MUST NOT store calculated metrics as authoritative checkpoint data. Generate metrics separately from the records and declared methodology.
- MUST NOT silently modify previously exported checkpoints. A revised snapshot receives a new ID, predecessor reference, and pending review status. Explicit review of an unchanged snapshot MAY update its review metadata with the researcher's knowledge; preserve the prior exported copy.
- On import, check versions, required fields, ID uniqueness, and references; reconcile by stable ID and revision, flag conflicts and missing evidence, and do not silently choose a version. Legacy formats require explicit mapping and disclosure; legacy participant roles alone do not establish both type and scope; obtain evidence or flag unresolved records before accepting a migrated registry; do not invent missing values. For legacy evidence, map `sequence_or_timestamp` to `sequence` or `timestamp` only when its meaning and format are established; set unavailable values to null. Establish `source_type` and availability from evidence; flag unresolved required classifications rather than inventing them. For legacy evidence, map an evidenced source actor to `source_participant_ids` only if it identifies a registered participant; otherwise use an empty array and disclose the gap when applicable. Check source participant references during checkpoint validation. Preserve the original snapshot and disclose migration mappings and gaps. Do not claim formal schema validation unless actually performed.
