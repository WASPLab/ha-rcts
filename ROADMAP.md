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
