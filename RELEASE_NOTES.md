# HA-RCTS v0.1.0 — Initial Public Experimental Release (draft)

Candidate: RC2 (cumulative corrections). Publication gate OPEN; not authorized for public distribution yet.

## Included
- Evidence-based decision, contribution and interaction tracking; seven attribution buckets.
- Reference methodology, nine JSON schemas, progressive disclosure and checkpoint procedures.
- Synthetic examples and expected metric fixtures, privacy and community guidance.

## Verification and limitations
VAL-01 rerun: 9/9 schema meta-validations, 21/21 example validations, 7/7 date-time cases and the missing-checker simulation passed. The contextual matrix records 14 pass and 25 unavailable rule outcomes (39 total), including CV-D06; passes are limited to documented test scope. prior numerical checks are reported in development history, not independently rerun here. General historical cutoff reconstruction, exhaustive contextual verification and independent human review are incomplete. No executable metrics engine or general ERRL implementation is included. Counts do not measure scientific significance, authorship or causality. Model conformance and empirical reliability are unestablished.

See [release gate](docs/RELEASE_GATE.md), [candidate assessment](validation/VALIDATION-RC2.md) and [limitations](docs/LIMITATIONS.md).

## Cumulative corrections
- CS-01: reject whitespace-only decision identifiers.
- WF-01: replace workflow self-references with internal navigation.
- README-01: correct candidate identification.
- CV-01: add mandatory CV-D06 origin attribution consistency; 25 linked decision comparisons and 10 targeted cases passed in its verification report.
- VAL-01: document validation dependencies, enforce fail-fast date-time preflight and record execution environment.
- REL-01–04: synchronize release documentation, assessment, chronology and compatibility disclosure.

## Pre-release methodology changes and compatibility
CV-D06 introduces a mandatory contextual constraint. The methodology version remains `0.1.0-draft`, and schema version remains `0.1.0`, under the [pre-release versioning policy](docs/VERSIONING.md). CV-D06 itself requires no schema change; CS-01 separately tightened identifier validation. Matching draft identifiers do not guarantee compatibility. Revalidate earlier draft records against current structural and contextual requirements before measurement or reporting; preserve original snapshots.

## Proposed GitHub metadata
Repository: `ha-rcts`; branch: `main`; tag: `v0.1.0`; pre-release: yes; license: Apache-2.0. Do not publish until the release gate is satisfied.
