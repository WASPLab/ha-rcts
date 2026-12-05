# Contextual Validation Specification

This document translates the [reference methodology](METHODOLOGY.md) into verification requirements. It does not introduce new attribution or measurement rules. Apply structural validation first, then contextual checks and intellectual review. D = deterministic with required inputs; D* = deterministic when prior snapshots are available; M = mixed deterministic and interpretative; H = human-reviewed interpretation. Missing required inputs must be reported as unavailable, not passed. Record rule ID, applicable record IDs, result (pass, fail, unavailable or not applicable), and evidence or explanation.

## P rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-P01 | Unique participant IDs; resolve all participant references | Index registry and compare references | D |
| CV-P02 | Participant type, scope and identity are evidenced; do not infer authority | Review evidence and role | H |

## E rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-E01 | Unique evidence IDs; source participant IDs resolve; sessions belong to coverage | Index evidence and registry; compare session IDs | D |
| CV-E02 | Exact quotes preserve wording; provenance and availability are supported | Compare original source when available | H |
| CV-E03 | Sequence is local; chronology gaps disclosed | Compare source/session ordering and evidence | M |

## A rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-A01 | Confirmed and candidate IDs resolve; effective identities preserve attribution cardinality | Resolve registry and canonical identities; check cardinality | D |
| CV-A02 | Attribution and rationale supported; joint input inseparable; no invented candidates | Review evidence and research context | H |

## D rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-D01 | Unique decision IDs; origin contribution, linked contributions and evidence resolve | Index collections and check references | D |
| CV-D02 | Directional relationships resolve; no self links or duplicate pairs; superseded decision has incoming supersedes | Inspect relationship graph | D |
| CV-D03 | Status history begins with null previous status, chains and ends at current status | Compare adjacent entries and current status | D |
| CV-D04 | Adoption actor resolves and is authorized; evidence supports action | Resolve actor and evidence; review authority | M |
| CV-D05 | Origin and relationships supported by evidence | Review research context | H |

| CV-D06 | Non-null origin contribution reference has matching attribution kind, confirmed ID set and candidate ID set | Resolve referenced contribution at the same state/cutoff; compare kind and unordered ID sets; mismatch fails, null reference is not applicable, missing required state is unavailable | D |

Contradictory attribution rationales require semantic review under CV-A02/CV-D05; CV-D06 does not establish intellectual correctness.

## C rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-C01 | Unique contribution IDs; evidence and decision references resolve; reciprocal links | Index collections and compare links both ways | D |
| CV-C02 | Primary classification and independence supported; no duplicate counting by decision links | Review intellectual inputs; count distinct effective IDs | M |

## I rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-I01 | Unique interaction IDs; actor, target, target participants, evidence and linked contribution resolve | Index by target kind and check references | D |
| CV-I02 | Linked contribution arises from interaction and confirmed attribution is compatible | Compare actor and attribution; review evidence | M |
| CV-I03 | Conditional and independent responses preserved; no inferred agreement or adoption | Review evidence and response identity | H |

## R rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-R01 | Revision IDs project-unique; changed top-level keys match and at least one value differs | Traverse histories; compare keys and values | D |
| CV-R02 | Stable record IDs; prior entries preserved; revisions append in order | Compare earlier snapshots and histories | D* |
| CV-R03 | Actor and evidence references resolve when present; attribution corrections evidenced | Resolve references and review evidence sufficiency | M |

## CP rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-CP01 | Unique checkpoint ID; predecessor not self, same project and acyclic | Compare available checkpoint chain | D* |
| CV-CP02 | Supported versions and all collection references resolve | Check versions and indexed references | D |
| CV-CP03 | Evidence sessions included in coverage; reviewers registered | Compare coverage and registry | D |
| CV-CP04 | Coverage boundaries, historical gaps and review authority supported | Review evidence and available snapshots | M |
| CV-CP05 | Prior snapshots preserved; revisions use successor ID and pending review except explicit unchanged review | Compare snapshots and review evidence | M |
| CV-CP06 | No stored authoritative metrics; report historical state only when reconstructable | Check structure and cutoff evidence | M |

## REC rules

| Rule | Requirement | Verification procedure | Mode |
|---|---|---|---|
| CV-REC01 | Reconciliation IDs are project-unique. | Index reconciliation IDs | D |
| CV-REC02 | Source and canonical records exist. | Resolve both record IDs | D |
| CV-REC03 | Both records belong to the specified record kind. | Check record collection kind | D |
| CV-REC04 | Source and canonical IDs differ. | Compare IDs | D |
| CV-REC05 | Effective mappings are acyclic. | Inspect effective mapping graph | D |
| CV-REC06 | Each duplicate has one effective destination, directly referencing an effective canonical record; no effective chains. | Check unique destination and absence of chains | D |
| CV-REC07 | Supporting evidence references resolve. | Resolve evidence IDs | D |
| CV-REC08 | Initiating and lifecycle actors resolve; approval, rejection and revocation require authorized human actors and evidence. | Resolve actors and evidence; review human authority | M |
| CV-REC09 | Earlier exported checkpoints remain unchanged. | Compare earlier exported snapshots | D* |
| CV-REC10 | Effective mappings prevent duplicate counting. | Compare effective counts with mapping exclusions | D |
| CV-REC11 | Attribution is not silently altered; semantic conflicts require explicit correction before approval. | Review conflicting semantics and correction evidence | H |
| CV-REC12 | Reversal is auditable through lifecycle revisions. | Inspect lifecycle revisions and approval/revocation evidence | M |

