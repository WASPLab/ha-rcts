# HA-RCTS Analytics — AN01 prototype

Optional offline validation-only CLI. No metrics, ERRL or graphs yet.

```sh
python -m pip install -r analytics/requirements.txt
python analytics/ha_rcts_analytics.py examples/basic-research-session.json --output validation.json
python -m unittest discover -s analytics/tests -v
python validation/scripts/verify_structural.py
```

Output must not already exist. Exit 0 means pre-ERRL checks found no failure, not complete validation; exit 1 means blocked; CLI/output errors exit 2. All detected contextual failures conservatively block processing in AN01. Metric-specific dependency routing is deferred until the metrics engine exists. No input modification. Reports may contain sensitive identifiers and invalid values; keep local.

## Rule allocation

Stored-record checks: P01, E01, D01–D03, D06, C01, I01, R01, CP03, REC01–REC04, REC07. D06 is not applicable if no origin reference exists. Mixed or incomplete checks: A01, D04, I02, R03, CP01, REC08. Remaining rules explicitly unavailable. CP02 needs aggregate reference validation; CP06 needs cutoff verification. AN02: A01, C02, REC05, REC06, REC10 and effective-reference rechecks. Prior snapshots: R02, CP01, CP05, REC09. Human or source review: P02, E02, E03, A02, D04, D05, C02, I02, I03, R03, CP04, CP05, REC08, REC11, REC12. No claim of complete contextual verification. Rule-level pass applies to stored checks only; effective checks remain pending.

## Limitations

AN01 is an initial implementation, not a release-gate assessment. Negative tests cover selected rules, not all rule branches. Missing checker simulated, not dependency uninstallation. Revision values are not replayed. No historical cutoff reconstruction. No metric-specific eligibility yet. Existing release documentation remains the RC2 baseline; this is a development extension.

## AN01-R interim refactoring

See [coding standards](CODING_STANDARDS.md) and [executed tests](../validation/VALIDATION-AN01-R.txt). The entry point follows the user-supplied refactoring; shared configuration and input reading are centralized. Error categories are additive. D01 now checks related decision references and D06 avoids passing when decision IDs are ambiguous. Contextual decomposition, full normative audit, full behavioral equivalence testing and style conformance remain outstanding. This is an interim development archive, not completion of AN01-R.
