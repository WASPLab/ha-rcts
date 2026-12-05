# Limitations and Assumptions

**Status: Initial draft — non-exhaustive and subject to community review.**

HA-RCTS is an intended research documentation instrument, not a validated measure of intellectual merit or a guarantee of research integrity.

| Limitation | Implication and proposed mitigation |
|---|---|
| Incomplete evidence | Offline work, inaccessible conversations, and missing records may be omitted. Declare the evidence scope and identify gaps. |
| Instruction adherence | An AI assistant may overlook, misclassify, or fail to record contributions. Use checkpoints, human review, and future automated checks. |
| Attribution bias | AI and human reviewers may favor their own contributions or misinterpret others. Apply consistent criteria and enable independent review. |
| Ambiguous origination | Similar ideas may emerge independently or derive from earlier work. Preserve uncertainty and distinguish observed introduction from global originality. |
| Subjective classification | Reviewers may disagree on contribution boundaries and types. Document criteria, examples, and disagreements; evaluate inter-reviewer consistency. |
| Joint contribution ambiguity | Separating inseparable co-development may be impossible. Preserve joint attribution rather than inventing individual shares. |
| Quantity versus significance | Counts can be distorted by verbosity or record granularity. Report counting rules and qualitative influence separately. |
| Causal influence | Recorded links do not prove a contribution caused a discovery. Avoid causal claims without independent evidence. |
| Context and persistence | Context limits, session resets, and unavailable storage may lose records. Export and re-import checkpoints; verify actual persistence. |
| Platform variability | Models differ in instruction following, context access, and export capabilities. Test adapters independently; do not assume equivalent behavior. |
| Privacy and intellectual property | Research evidence may contain confidential or third-party material. Minimize collection, restrict access, and follow applicable policies. |
| Record integrity | Editable logs can be altered or fabricated. Preserve revision history and source evidence; cryptographic integrity mechanisms are not currently specified. |
| Disclosure and authorship | Contribution reports do not determine authorship, ownership, or compliance with institutional or publisher policies. Researchers must check applicable requirements. |
| Scientific validity | Correct attribution does not establish correctness of a scientific claim. Apply independent scientific evaluation. |
| Lack of empirical validation | Accuracy, completeness, reproducibility, and cross-domain applicability have not been established. Evaluate against independently annotated research sessions before making performance claims. |

## Cross-model interpretative variability

Intellectual contribution identification and classification involve contextual interpretation. Different AI models may produce different but methodologically defensible classifications of the same research interaction. Such variability is an acknowledged and acceptable limitation of HA-RCTS, provided that classifications remain evidence-based, follow the reference methodology, and are subject to human review. Cross-model interpretative consistency should be evaluated empirically rather than assumed.

## Historical reconstruction

Missing chronological evidence or historical records may prevent reconstruction of the effective state at a requested cutoff. Report affected metrics as unavailable, disclose the gaps, and calculate unaffected metrics. Do not substitute current values for unknown historical values.

## Reporting requirements

Disclose the project and reporting period, accessible evidence, missing sessions, unresolved attribution, review status, methodology version, and relevant platform limitations. Avoid presenting contribution percentages as precise estimates of total intellectual effort when evidence coverage is incomplete.

## Assumptions

Researchers can identify participants, access sufficient evidence for review, and preserve records in an appropriate location. These assumptions may not hold in every environment. When they fail, report the limitation rather than inventing records or claiming successful tracking.

See [Design Principles](DESIGN_PRINCIPLES.md) and [Methodology](METHODOLOGY.md).


### Reconciliation limitations

Duplicate identification is interpretative; approved canonical resolution is deterministic only with sufficient validated inputs. Revocation does not automatically undo related revisions. Participant reconciliation may require attribution corrections. Duplicate Record Rate measures identified duplicates, not true duplication. ERRL and contextual validation tooling are not yet implemented.

## Tracking and persistence limitations

Identification, structured recording and confirmed preservation are distinct. Conversation context may be incomplete or lost, and background capture, scheduled checkpoints and persistent storage depend on actual platform capabilities. Paused or inaccessible intervals must be disclosed; retrospective reconstruction cannot establish completeness without sufficient evidence. Formal reports distinguish actual validation and calculation methods from specified or unavailable procedures.
