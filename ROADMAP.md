# HA-RCTS Roadmap

## Backlog

### Evidence Integrity and Verification

- Type: Feature enhancement
- Priority: Medium
- Status: Backlog
- Target release: Post-v0.1.0
- Labels: enhancement, evidence, integrity, security

Introduce mechanisms to detect unauthorized or unintended evidence modifications.

Proposed capabilities:

- Hash original evidence when accessible and stored excerpts or summaries.
- Verify integrity during checkpoint generation and import; report failures and preserve verification history.
- Investigate digital signatures for authenticity and cryptographic linking of successive checkpoints.

Design considerations: canonical representation, trusted reference hashes, original-source versus stored-representation integrity, unavailable sources, privacy, platform independence, and backward compatibility. Integrity does not establish authenticity or scientific validity.

Acceptance criteria: modifications can be detected against trusted reference hashes; verification is reproducible; failures are reported; attribution rules remain unchanged; existing checkpoints remain importable.

### Partially Established Intellectual Attribution

- Type: Methodological enhancement
- Priority: Low
- Status: Backlog
- Target release: Post-v0.1.0

Investigate representations of confirmed contributors alongside uncertain additional contributors without compromising mutually exclusive metric categories or introducing double counting. Preserve compatibility with existing records and require evidence-based auditing.

### Contextual Validation Toolkit

- Type: Tooling enhancement
- Priority: High (proposed)
- Status: Backlog
- Target release: Post-v0.1.0 (proposed)
- Labels: enhancement, tooling, validation, interoperability

Develop an optional, platform-independent toolkit for deterministic validation of HA-RCTS research records and checkpoints against structural and contextual rules.

Proposed capabilities:

- Validate records against the version-appropriate JSON Schemas, including referenced schemas and date-time formats.
- Verify identifier uniqueness, participant and evidence references, and cross-record relationships.
- Check revision consistency: matching modified attribute names, actual value changes, stable record identifiers, valid resulting records, and consistent revision chains.
- Check decision lifecycle transitions, origin-contribution consistency, and attribution constraints across records.
- Check checkpoint continuity and preservation of historical records against previous checkpoints when available.
- Recalculate reference metrics and detect discrepancies when reported metrics are supplied.
- Produce reproducible, human-readable and machine-readable validation reports identifying affected records, violated rules, severity, and checks that could not be performed.

Design considerations: version-aware validation rules, offline operation, privacy, platform independence, and optional CLI/library interfaces. The toolkit must not silently modify records or claim to establish intellectual attribution correctness, evidence authenticity, or scientific validity. Missing historical inputs must be reported as unverified checks rather than successful validation.

Acceptance criteria: valid reference checkpoints pass applicable checks; deliberately inconsistent checkpoints are detected by automated tests; repeated validation of identical inputs and rule versions produces equivalent findings; unavailable inputs are reported explicitly; the core skill remains usable without the toolkit.

### Revision Type Classification

- Type: Data model and methodological enhancement
- Priority: To be determined
- Status: Backlog
- Target release: Post-v0.1.0

Investigate adding a `revision_type` attribute to revision records to support classification, filtering, auditing, and analysis of corrections.

Candidate categories include attribution correction, classification correction, evidence update, and administrative correction. These categories are illustrative, not an approved enumeration.

Design considerations: overlapping categories, classification consistency, backward compatibility, and migration of existing revisions without inventing historical classifications or modifying preserved history.

Acceptance criteria: define and document classification semantics; establish version-aware validation and migration rules; demonstrate useful revision filtering and reporting; preserve existing revision histories. The attribute remains excluded from v0.1.0.

### Research Decision and Intellectual Contribution Significance Assessment

- Status: Backlog (proposed)
- Target release: Post-v0.1.0 (proposed)
- Priority: To be determined

Investigate evidence-based significance assessment for research decisions and intellectual contributions, distinguishing frequency, significance, and impact without equating counts with intellectual merit. No significance field is introduced in v0.1.0.

### Deterministic Reference Metrics Engine

- Type: Tooling enhancement
- Priority: High (proposed)
- Status: Backlog
- Target release: Post-v0.1.0

Develop a deterministic, version-aware reference implementation of HA-RCTS metrics, integrated with the optional Contextual Validation Toolkit. Calculate metrics from fixed records using explicit scope, denominator, exclusion, rounding, and unresolved-attribution rules. Report discrepancies with AI-generated metrics.

Acceptance criteria: identical records, methodology versions, and calculation settings produce identical metric results; reference test cases pass; missing or invalid inputs are disclosed. Computational reproducibility does not establish the correctness of the underlying intellectual attribution.

### Reliability and Conformance Benchmark Suite

- Type: Testing and methodological enhancement
- Priority: High (proposed)
- Status: Backlog
- Target release: Post-v0.1.0

Develop standardized research conversations, human-reviewed reference annotations, expected operational behavior, and deterministic expected metrics. Evaluate decision and contribution identification, attribution, classification, instruction compliance, structural and contextual compliance, and metric accuracy. Include ambiguous cases with multiple defensible interpretations and document annotation and record-matching rules.

Acceptance criteria: versioned benchmark cases and scoring procedures support repeatable evaluation; results distinguish semantic interpretation errors from computational and operational errors.

### Cross-Model and Cross-Platform Consistency Evaluation

- Type: Empirical evaluation
- Priority: High (proposed)
- Status: Backlog
- Target release: Post-v0.1.0
- Dependencies: Reliability and Conformance Benchmark Suite; Deterministic Reference Metrics Engine

Evaluate variability across LLMs, AI assistants, platforms, and repeated executions of the same model. Measure agreement in decision and contribution identification, attribution, classification, and operational behavior. Record model and skill versions, available resources, execution settings when known, and coverage limitations. Distinguish computational reproducibility on fixed records from interpretive reproducibility on identical research evidence.

Acceptance criteria: publish reproducible evaluation protocols and measured variability, including within-model and between-model results. Do not claim identical execution behavior or cross-platform conformance without supporting evidence.

### Interaction Network Analysis

- Status: Backlog
- Target release: Post-v0.1.0
- Priority: To be determined

Define directional human–AI interaction metrics, including mixed and unknown targets, self-directed interactions, and deduplication. Evaluate interaction type distributions, disagreement, conditional and contribution-linked rates before adopting additional reference metrics.

### Conditional Interaction Resolution

- Status: Backlog
- Target release: Post-v0.1.0
- Priority: To be determined

Investigate explicit links between conditional positions and subsequent resolutions, preserving original evidence and history. Define resolution semantics and metric eligibility without inferring satisfaction from silence.

### AI Agreement Bias Assessment

- Status: Backlog
- Target release: Post-v0.1.0
- Priority: To be determined

Investigate excessive or unsupported AI agreement using controlled benchmarks and human-reviewed evidence. Distinguish agreement frequency from bias and scientific quality; do not infer bias from agreement rates alone.

### Incremental Checkpoints

- Status: Backlog
- Target release: Post-v0.1.0
- Priority: Medium (proposed)

Investigate delta snapshots to reduce storage and context consumption. Define reconstruction, ordering, missing predecessor handling and equivalence to cumulative snapshots before adoption.

### Schema and Methodology Migration Toolkit

- Status: Backlog
- Target release: Post-v0.1.0
- Priority: High (proposed)

Support explicit version-aware migrations, preserve original snapshots, document mappings and unresolved fields, and validate migrated records. Distinguish schema changes from methodology changes and disclose effects on metric comparability.
