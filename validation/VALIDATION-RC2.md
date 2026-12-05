# RC2 — consolidated candidate assessment

Baseline: `ha-rcts-v0.1.0-rc2-val01.zip`. This assessment supersedes the contact-only RC2 assessment; [RC1 assessment](VALIDATION-A07C.md) remains historical.

| Release criterion | Status and evidence |
|---|---|
| Structure and license | Present; distribution rights pending |
| Schemas and examples | VAL-01: 9/9 and 21/21 passed |
| Date-time enforcement | VAL-01: 7/7 cases and missing-checker simulation passed |
| Contextual verification | 14 pass, 25 unavailable (39 rules); 5 unavailable rules partially checked; 20 untested |
| CV-D06 | 25 linked comparisons and 10 targeted cases passed; snapshot scope |
| Metric fixtures | Prior numerical results reported; not rerun here |
| Historical reconstruction | Partial; arbitrary cutoff and unavailable timing remain limitations |
| Reconciliation | Partial contextual/lifecycle verification |
| Resource routing | Prior audit and approved routing changes; not a behavioral guarantee |
| Requirement preservation | Prior textual checks; exhaustive historical traceability pending |
| Privacy, quick start, versioning and community guidance | Present |
| Independent human review | Pending; no change to approved gate |
| Maintainer contact | Owner confirmed ha-rcts@wasplabs.ca ready; delivery not independently tested; no GitHub configuration performed |
| Governance | Maintainer designation, alternate contact and detailed enforcement process pending |
| Institutional distribution rights | Pending owner confirmation |
| Empirical reliability | Roadmap; not established |
| Publication authorization | Pending |

Evidence: [VAL-01 results](VALIDATION-VAL01.txt), [contextual matrix](CONTEXTUAL_MATRIX.md), [CV-D06 tests](CV-D06_TESTS.md), [release gate](../docs/RELEASE_GATE.md).

Publication gate: OPEN. No public release authorized. No normative changes in REL corrections. Draft version identifiers retained; earlier records require revalidation.

## REL documentation regression

Structural script rerun passed in this packaging step (9 schemas, 21 examples, 7 date-time cases and missing-checker simulation). Local Markdown path checks: 78 passed; anchors not checked. Contextual and metric tests were not rerun.

```text
PASS date-time '2026-12-05T12:00:00Z': expected valid=True
PASS date-time '2026-12-05T12:00:00-05:00': expected valid=True
PASS date-time '2026-02-30T12:00:00Z': expected valid=False
PASS date-time '2026-12-05': expected valid=False
PASS date-time '2026-12-05T12:00:00': expected valid=False
PASS date-time 'not-a-date': expected valid=False
PASS date-time '': expected valid=False
PASS missing checker rejected by preflight
Python 3.13.5
jsonschema 4.26.0
rfc3339-validator 0.1.4
referencing 0.37.0
PASS schema attribution.schema.json
PASS schema checkpoint.schema.json
PASS schema contribution.schema.json
PASS schema decision.schema.json
PASS schema evidence.schema.json
PASS schema interaction.schema.json
PASS schema participant.schema.json
PASS schema reconciliation.schema.json
PASS schema revision.schema.json
PASS example examples/attribution-research-session.json
PASS example examples/attribution.example.json
PASS example examples/basic-research-session.json
PASS example examples/checkpoint-lifecycle/01.json
PASS example examples/checkpoint-lifecycle/02.json
PASS example examples/checkpoint-lifecycle/03.json
PASS example examples/checkpoint-lifecycle/04.json
PASS example examples/checkpoint.example.json
PASS example examples/contribution.example.json
PASS example examples/critical-research-discussion.json
PASS example examples/decision-evolution.json
PASS example examples/decision.example.json
PASS example examples/evidence.example.json
PASS example examples/interaction.example.json
PASS example examples/participant.example.json
PASS example examples/reconciled-research-session.json
PASS example examples/reconciliation-lifecycle/01-approved.json
PASS example examples/reconciliation-lifecycle/02-revoked.json
PASS example examples/reconciliation-lifecycle/rejected.json
PASS example examples/reconciliation.example.json
PASS example examples/revision.example.json
PASS totals: 9 schemas; 21 examples; 7 date-time cases; 1 missing-checker simulation
```
