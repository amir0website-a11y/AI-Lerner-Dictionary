# AI Learner Dictionary

An AI-first English-learning dictionary designed to help learners understand words and expressions in context, build vocabulary and grammar skills, and improve through evaluated practice.

The long-term system combines neural language understanding with a traceable lexical knowledge base, evidence-grounded explanations, and an adaptive learner model. Accuracy, transparent uncertainty, source licensing, privacy, and reproducible evaluation take priority over fluent but unsupported answers.

## Project status

**Foundation phase — Stage 007 complete (7 / 1,000 stages).**

This repository currently contains project specifications, requirements, and architecture documents. It does **not** yet contain an executable application, deployed AI model, production lexical database, or runtime test suite. A capability described in the documents is a planned requirement, not an implemented feature.

## Product scope

- Structured English lexical entries with sense-specific definitions, translations, pronunciation, forms, expressions, examples, and provenance.
- Neural contextual interpretation for word senses, idioms, phrasal verbs, grammar, and longer passages.
- Evidence-grounded explanations with explicit ambiguity and abstention behavior.
- CEFR-aware teaching and adaptive vocabulary/grammar practice.
- Versioned evaluation, regression testing, privacy controls, and learning-data governance.

## Project documents

- [Project charter and 1,000-stage roadmap](PROJECT_MASTER.md)
- [Requirements and acceptance-test catalogue](docs/requirements/REQUIREMENTS_AND_ACCEPTANCE_TESTS.md)
- [AI-first system architecture](docs/architecture/SYSTEM_ARCHITECTURE.md)
- [Machine-readable architecture contract](docs/architecture/architecture-contract.json)
- [Repository baseline audit](docs/repository/REPOSITORY_BASELINE_AUDIT.md)
- [Machine-readable repository baseline](docs/repository/repository-baseline.json)

## Engineering principles

1. Do not claim a capability is implemented until code exists and tests pass.
2. Keep canonical lexical facts separate from model inference and learner data.
3. Preserve source provenance and license constraints for lexical content.
4. Treat uncertainty and safe abstention as valid outcomes.
5. Evaluate models on representative, versioned task-specific datasets before selection or release.
6. Keep secrets and unnecessary personal data out of source control.
7. Complete one numbered stage at a time; verify committed files by reading them back from GitHub.

## Current implementation boundary

No language, framework, database, model provider, or hosting platform has been selected as the production stack. Those decisions must follow explicit requirements, feasibility checks, and reproducible comparisons rather than assumptions.


## Technology decisions

- [Technology selection criteria and decision framework](docs/decisions/TECHNOLOGY_SELECTION_FRAMEWORK.md)
- [Machine-readable technology selection rubric](docs/decisions/technology-selection-rubric.json)


## Lexical data model

- [Logical lexical data model and storage design](docs/data/LOGICAL_LEXICAL_DATA_MODEL.md)
- [Machine-readable lexical data contract](docs/data/lexical-data-model.json)


## API contracts

- [API and inter-module contract specification](docs/api/API_AND_INTERMODULE_CONTRACTS.md)
- [OpenAPI 3.1 machine-readable specification](docs/api/openapi-v1.json)

## 2,000-stage roadmap alignment

- [Alignment review and legacy-stage mapping](docs/roadmap/2000_STAGE_PRODUCT_ALIGNMENT.md)
- [Machine-readable 2,000-stage map](docs/roadmap/2000_stage_alignment.json)
