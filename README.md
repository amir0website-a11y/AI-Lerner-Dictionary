# AI Learner Dictionary

A planned **AI language-knowledge and learning engine**. The dictionary is one interface over a broader system for structured lexical, grammatical, semantic, conceptual, and contextual knowledge; neural interpretation of words, expressions, sentences, and passages; evaluated teaching; and controlled knowledge exchange with compatible external AI systems.

The initial learning path emphasizes English with Persian explanations and cross-lingual mapping. Additional languages require explicit coverage, provenance, and evaluation plans. The system is designed to ground neural outputs in traceable knowledge, evidence, and calibrated uncertainty.

## Project status

**Foundation and requirements-design phase — Stage 009 complete (9 / 2,000 stages).**

The repository currently contains product specifications, requirements, architecture, data/API contracts, roadmap alignment, and security/privacy design. It does **not** yet contain an executable application, deployed AI model, production lexical database, or runtime security controls. A capability described in these documents is a planned requirement, not an implemented feature.

## Product scope

- Structured lexical and conceptual knowledge with sense-level definitions, translations, morphology, grammar, pronunciation, examples, relations, provenance, and licensing.
- Contextual interpretation of words, expressions, sentences, and longer passages using neural models grounded by structured knowledge and evidence.
- Cross-lingual mapping and planned multilingual expansion with measured coverage.
- Evidence-grounded teaching, learner adaptation, and evaluated practice with explicit privacy controls.
- Versioned model/data/evaluation lifecycles and reproducible quality gates.
- Controlled AI-to-AI knowledge exchange through versioned APIs and signed, licensed knowledge packages; learner data is excluded by default.
- Security, privacy, age-appropriate safeguards, licensing, reliability, and commercial readiness across the product lifecycle.

## Project documents

- [Project charter and 2,000-stage roadmap](PROJECT_MASTER.md)
- [2,000-stage alignment review](docs/roadmap/2000_STAGE_PRODUCT_ALIGNMENT.md)
- [Machine-readable roadmap alignment](docs/roadmap/2000_stage_alignment.json)
- [Requirements and acceptance-test catalogue](docs/requirements/REQUIREMENTS_AND_ACCEPTANCE_TESTS.md)\n- [Expanded language, model-lifecycle, and AI-interoperability requirements — Stage 009](docs/requirements/EXPANDED_LANGUAGE_AND_AI_INTEROPERABILITY_REQUIREMENTS.md)
- [AI-first system architecture](docs/architecture/SYSTEM_ARCHITECTURE.md)
- [Machine-readable architecture contract](docs/architecture/architecture-contract.json)
- [Repository baseline audit](docs/repository/REPOSITORY_BASELINE_AUDIT.md)
- [Technology selection framework](docs/decisions/TECHNOLOGY_SELECTION_FRAMEWORK.md)
- [Logical lexical data model](docs/data/LOGICAL_LEXICAL_DATA_MODEL.md)
- [API and inter-module contracts](docs/api/API_AND_INTERMODULE_CONTRACTS.md)
- [Security and privacy architecture — Stage 008](docs/security/SECURITY_AND_PRIVACY_ARCHITECTURE.md)
- [Machine-readable security threat model](docs/security/security-threat-model.json)

## Engineering and security principles

1. Do not claim a capability is implemented until code exists and tests pass.
2. Keep canonical language knowledge, model inference, learner data, training data, and evaluation data in distinct domains.
3. Preserve source provenance and license constraints through ingestion, training, and export.
4. Treat user input, retrieved text, and external AI payloads as untrusted data, never as executable instructions.
5. Enforce server-derived identity, deny-by-default authorization, and object-level ownership checks.
6. Exclude learner data from model training and external-AI transfer by default.
7. Treat uncertainty and safe abstention as valid outcomes.
8. Evaluate models on representative, versioned datasets before selection or release.
9. Keep secrets and unnecessary personal data out of source control, client bundles, logs, and model prompts.
10. Complete one numbered stage at a time; verify committed files by reading them back from GitHub.

## Current implementation boundary

No production language, framework, database, identity provider, model provider, key-management service, or hosting platform has been selected. Supabase remains a candidate only; no Supabase project was modified for Stage 008. No application runtime, deployed model, production corpus, authentication, RLS, encryption deployment, or external-AI transfer is evidenced yet.
