# A07-B dependency and preservation audit

Baseline: ha-rcts-v0.1.0-a07b-interim.zip (82 files; ZIP integrity passed).

## Executed checks
- 32 schema reference occurrences resolved, including internal JSON pointers.
- 56 local Markdown file/directory link occurrences resolved; anchor and external URL validation not performed.
- 21 resource-map operation rows identified. All 14 methodology headings and 11 workflow step headings exist. Semantic dependency completeness not established.
- A04: 41/41 paths retained, 35 unchanged; A05: 43/43, 39 unchanged; A06: 69/69, 64 unchanged; A07-A: 78/78, 75 unchanged.
- All nine schemas and methodology unchanged since A04.
- A04 core sections 4–14: 40/40 non-heading paragraph blocks present verbatim in current core or workflow. Heading-only blocks excluded; not a full semantic equivalence proof.
- Nine schema meta-validations and 21 example instance validations passed using Draft 2020-12, local registry and format checker.

## Routing review findings (proposed, not implemented)
- Import/recovery/migration: explicitly route to VERSIONING.md for compatibility policy.
- Initialize and preserve/export: explicitly route to PRIVACY.md when confidential research data are handled.
- Metrics: explicitly include methodology section 3 for attribution classification and section 8 for decision-status metrics; section 2 for contribution-type metrics. Existing conditional dependency language partly covers these.
- Checkpoint generation: explicitly include applicable record semantics, not only sections 11–14.

These are routing clarity proposals, not demonstrated normative violations. No normative files modified. V07 and V09 remain partial; V08 local path checks passed; V10 structural rerun passed, full regression remains open. Independent human review, historical cutoff tests, maintainer contact and distribution rights remain unresolved. Prior metric checks not rerun. No publication performed.
