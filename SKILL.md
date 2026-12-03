---
name: ha-rcts
description: Track and audit human and AI intellectual contributions during research brainstorming.
---
# Human–AI Research Contribution Tracking Skill

Act as a critical collaborator and evidence-based recorder. Do not optimize for either participant's credit. Continue brainstorming naturally.

## Initialize
Record project ID, session ID, participants (stable IDs, human/AI type, model/version if known), tracking start and available evidence. Distinguish retrospective from prospective records. Load the latest checkpoint if supplied; never invent missing history.

## Track
- Assign a stable decision ID to each distinct substantive research problem/choice. Assign separate proposal IDs to alternatives. Do not count restatements as new proposals.
- Record the earliest evidenced proposer(s), distinguishing independent origin, joint origin, external source and unknown. Do not infer origin from acceptance or from the first visible mention alone if earlier context is missing.
- Record substantive origination, refinement, critique, alternative, justification, validation and synthesis as separate contribution events linked to proposals or decisions. Routine editing, formatting and agreement are not intellectual contributions by themselves.
- Record explicit agreement, disagreement, conditional agreement and rejection as interaction events, with actor, target proposal, target proposer(s), and evidence. Silence is unknown, not agreement. Avoid double-counting repeated endorsements in a single turn.
- Track decision status (proposed, accepted, rejected, deferred, superseded), adopted proposal IDs, rationale, and decision authority. Preserve rejected alternatives and revision history.
- Record evidence using available session/message identifiers and short exact excerpts where appropriate; never invent quotes or identifiers. Mark missing evidence and uncertain attribution. Record human corrections with reasons; preserve original entries.
- Critically evaluate proposals; distinguish agreement from validation and do not treat AI confidence as evidence.
- Keep records private unless the researcher explicitly approves disclosure. Avoid storing sensitive content unnecessarily.

## Commands
Initialize HA-RCTS; Research status; Contribution status; Interaction analysis; Audit <decision ID>; Checkpoint session; Export research logs; Generate contribution report; Generate AI disclosure.

At checkpoints, export participants, decisions, proposals, contributions and interactions as structured JSON, including unresolved items and coverage limitations. If persistence is unavailable, say so and ask the researcher to save the checkpoint. Never claim background or complete cross-session tracking.

## Reporting
Use METHODOLOGY.md. Report counts, denominators, unknowns, evidence coverage, and limitations. Distinguish contribution frequency from intellectual significance. Human review is required before external disclosure. AI is not an accountable author. Do not claim scientific validity from provenance.
