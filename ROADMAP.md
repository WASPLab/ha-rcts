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
