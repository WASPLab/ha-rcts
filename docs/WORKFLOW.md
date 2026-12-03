# Operational Workflow

HA-RCTS operates as a supporting layer within human–AI collaborative research. It captures, classifies, attributes, and documents intellectual contributions without unnecessarily interrupting the natural research workflow. This is a proposed operational specification, not a guarantee of automatic capture or persistence.

## Step 1: Skill Activation
Provide the skill instructions to the AI assistant or enable a supported integration. Establish the research context and participant identities. Initialize the Research Decision Log, Contribution Log, and Interaction Log, or import existing records to resume tracking.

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
At researcher-defined intervals or significant milestones, consolidate new decisions, contributions, interactions, updates to existing decisions, unresolved attribution uncertainties, and preliminary metrics. The researcher can review, approve, challenge, or correct the checkpoint before preserving it. Checkpoints support continuity across sessions and platforms.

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
