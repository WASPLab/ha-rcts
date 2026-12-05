#  HA-RCTS
Human–AI Research Contribution Tracking Skill (v0.1.0)

An open, model-agnostic protocol for documenting intellectual contributions in human–AI collaborative research.

## Human–AI Research Contribution Tracking Skill

*Making intellectual contributions in human–AI collaborative research
transparent, measurable, attributable, and auditable.*

HA-RCTS is an open, model-agnostic, and platform-independent research
skill designed to systematically document, measure, and attribute
human and AI intellectual contributions throughout the scientific
research process.

The skill enables researchers to track the origin and evolution of
research ideas, hypotheses, design decisions, scientific arguments,
and discoveries while preserving evidence of the intellectual
contributions made by each participant.

## Mission

Our mission is to empower the scientific community with an open,
accessible, and evidence-based methodology for documenting, measuring,
and attributing intellectual contributions in human–AI collaborative
research.

HA-RCTS is a community-driven initiative that promotes research
transparency, scientific integrity, intellectual provenance,
responsible AI adoption, and open science.

## Motivation

AI is increasingly involved in intellectual activities that influence
the direction, methodology, and outcomes of scientific research.

This evolving form of human–AI collaboration introduces several
important questions:

- Who originated a research idea or hypothesis?
- Who proposed a particular methodology or design decision?
- How did human and AI participants refine or challenge each other's ideas?
- How did individual contributions influence research outcomes?
- To what extent did AI contribute to a scientific discovery?
- How can these contributions be supported by evidence?

Conventional AI usage disclosure statements often provide limited
insight into the nature, extent, and influence of AI intellectual
contributions.

HA-RCTS seeks to move from retrospective, descriptive AI usage
disclosure toward continuous, systematic, and evidence-based
intellectual contribution tracking.

## Key Features

- **Research Decision Tracking:** Document the origin, evolution,
  rationale, and status of substantive research decisions.

- **Intellectual Contribution Attribution:** Identify and attribute
  contributions to individual human and AI participants.

- **Contribution Classification:** Distinguish between origination,
  refinement, critique, alternative proposals, justification,
  validation, and synthesis.

- **Research Interaction Tracking:** Record agreement, disagreement,
  acceptance, rejection, and challenge interactions independently
  of contribution origination.

- **Contribution Measurement:** Generate quantitative and qualitative
  insights into human–AI research collaboration.

- **Intellectual Provenance:** Trace research outcomes to the
  intellectual contributions that influenced their development.

- **Research Checkpoints:** Consolidate, review, and preserve
  contribution records across research sessions.

- **AI Contribution Disclosure:** Generate structured, evidence-based
  reports describing AI contributions to scientific research.

## Getting Started

HA-RCTS is designed to work with AI assistants that support custom instructions,
reusable skills, uploaded files, or project-level knowledge.

See the [quick-start guide](docs/QUICK_START.md), [versioning policy](docs/VERSIONING.md) and [privacy guidance](docs/PRIVACY.md).

### Installation

1. Download or clone the HA-RCTS repository.
2. Make [SKILL.md](SKILL.md) and its supporting knowledge files accessible to your AI assistant.
3. Instruct the AI assistant to follow `SKILL.md` as the primary operational instructions.

The complete skill package should be accessible to the AI assistant, but its
supporting resources do not need to be loaded simultaneously. Consult the [runtime resource map](docs/RESOURCE_MAP.md) for operation-specific dependencies.

### Using HA-RCTS

1. Activate the skill using `Initialize HA-RCTS`.
2. Identify your research project, scope, and participants.
3. Conduct your research collaboration as usual.
4. Request research checkpoints, contribution reports, or attribution reviews when needed.
5. Review and preserve exported research records independently of the AI assistant's conversational memory.

To continue an existing research project, provide the latest available checkpoint
and use `Resume HA-RCTS`.

### Example Commands

| Command | Purpose |
|---|---|
| `Initialize HA-RCTS` | Initialize contribution tracking |
| `Resume HA-RCTS` | Continue an existing research project |
| `Research status` | Review recorded research decisions |
| `Contribution status` | Review intellectual contributions |
| `Checkpoint session` | Generate a research checkpoint |
| `Generate contribution report` | Report recorded intellectual contributions |
| `Generate AI disclosure` | Draft an evidence-based AI contribution disclosure |

No specialized software is required for basic AI-assisted operation. Resource
access, persistence, and automated validation capabilities may vary across AI platforms.

## Skill Architecture

HA-RCTS adopts a modular knowledge architecture based on progressive disclosure.
The `SKILL.md` file provides the core behavioral and operational instructions,
while supporting resources provide detailed methodology, data structures,
procedures, templates, and illustrative examples.

```text
ha-rcts/
├── SKILL.md
├── docs/
├── schemas/
├── templates/
└── examples/
```

The AI assistant consults relevant supporting resources according to the requirements
of the current research operation. This architecture is intended to improve context
efficiency, maintainability, extensibility, and platform independence without
compromising methodological consistency.

Full HA-RCTS operation requires access to the applicable supporting resources.
When required resources are unavailable, the assistant must disclose the resulting limitations.

## Documentation

| Resource | Description |
|---|---|
| [Skill instructions](SKILL.md) | Core behavioral and operational instructions |
| [Objectives](docs/OBJECTIVES.md) | Project objectives |
| [Design Principles](docs/DESIGN_PRINCIPLES.md) | Fundamental design principles |
| [Methodology](docs/METHODOLOGY.md) | Authoritative attribution and measurement methodology |
| [Contextual Validation](docs/CONTEXTUAL_VALIDATION.md) | Contextual verification specification |
| [Operational Workflow](docs/WORKFLOW.md) | Detailed operational procedures |
| [Limitations](docs/LIMITATIONS.md) | Known limitations and assumptions |
| [Schemas](schemas/) | Nine reference JSON schemas |
| [Templates](templates/) | Standardized research record templates |
| [Examples](examples/) | Illustrative research records and sessions |
| [Design Decision Register](docs/DESIGN_DECISIONS.md) | Approved decisions and implementation traceability |
| [Changelog](CHANGELOG.md) | Cumulative development changes |
| [Roadmap](ROADMAP.md) | Planned development and future extensions |

## Project Status

HA-RCTS v0.1.0 is being prepared as an initial public experimental release. Specification and distribution readiness do not establish empirical reliability. Publication remains subject to the [release gate](docs/RELEASE_GATE.md). This archive is RC1, an unpublished candidate; see [draft release notes](RELEASE_NOTES.md) and [candidate assessment](validation/VALIDATION-A07C.md).

The current skill package includes:

- Core research skill instructions.
- Modular knowledge architecture based on progressive disclosure.
- Reference contribution attribution and measurement methodology.
- Nine machine-readable JSON schemas.
- A research checkpoint template and illustrative examples.
- Evidence-based duplicate reconciliation and effective-record measurement specification.
- Research continuity, review, and correction procedures.

Future development will focus on contextual validation, deterministic metric
calculation, automated reporting, reliability assessment, and cross-model
consistency evaluation.

The methodology and operational instructions remain subject to community feedback
and empirical evaluation.

Contribution measurements should not be interpreted as direct measurements of
scientific significance or intellectual value. Human researchers retain
responsibility for scientific validity, research integrity, and published outcomes.

## Contributing

HA-RCTS is an open community initiative. We welcome contributions
from researchers, developers, AI practitioners, and anyone interested
in advancing transparent and responsible human–AI scientific
collaboration.

Contributions may include methodological improvements, attribution
criteria, measurement metrics, practical examples, platform
integrations, and empirical evaluations.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## Contact and maintainers

Official project contact and private reporting: [ha-rcts@wasplabs.ca](mailto:ha-rcts@wasplabs.ca). See [maintainers](MAINTAINERS.md) and [private reporting](SECURITY.md).

## License

HA-RCTS is licensed under the Apache License, Version 2.0.

The project may be used, modified, extended, and redistributed for academic,
research, and commercial purposes, subject to the terms of the license.

See the [LICENSE](LICENSE) file for details.

The framework license does not automatically license researcher-generated checkpoints, private conversations or research discoveries.
