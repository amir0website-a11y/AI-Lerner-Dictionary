# AI Learner Dictionary — Project Charter

**Project:** AI Learner Dictionary  
**Repository:** `amir0website-a11y/AI-Lerner-Dictionary`  
**Default branch:** `main`  
**Document status:** 2,000-stage roadmap adopted; stages 001–009 verified; stage 010 not started  
**Last updated:** 2026-11-28

## 1. Product vision

Build a commercially usable **AI language-knowledge and learning engine**. The dictionary is a core interface over a broader system that represents lexical, grammatical, semantic, conceptual, and contextual language knowledge; interprets words, expressions, sentences, and passages; teaches language; and exposes portable knowledge to compatible external AI systems.

The initial product path gives strong support to English learning with Persian explanations and cross-lingual mapping, while the underlying architecture must be extensible to additional languages. Neural language understanding is a core capability, grounded by structured knowledge, retrieval, evidence validation, and calibrated uncertainty.

The product must support controlled AI-to-AI knowledge exchange through versioned APIs, structured knowledge packages, and adapters. Such exchange is not automatically model-weight training: retrieval, package consumption, adapter integration, and fine-tuning are separate mechanisms that require compatibility, permission, privacy, and evaluation evidence.

Correctness, provenance, transparent uncertainty, measurable teaching quality, reproducibility, and honest status reporting take priority over confident-sounding unsupported answers.

## 2. Intended users and learning range

- Primary users: language learners and developers/AI systems that consume licensed, versioned language knowledge.
- Initial learning path: English learning with Persian explanations and translation support; additional languages are added through explicit coverage and evaluation plans.
- Learner-facing explanations may be adapted to CEFR A1–C2 where that framework is appropriate.
- External AI consumers receive only documented, permissioned knowledge interfaces/packages; learner profiles and private learner data are excluded by default.
- The product must not assume every learner, language, dialect, or recipient model has the same needs or capabilities.

## 3. Product scope

The long-term product includes the following target capabilities. Listing a capability defines direction, not a claim that it has already been implemented.

### 3.1 Lexical dictionary
- Search exact words, inflected forms, common spelling variants, and supported partial queries.
- Separate a word's distinct senses instead of merging unrelated meanings.
- For each supported sense, provide part of speech, a learner-appropriate English definition, translation equivalents where available, natural examples, and usage notes.
- Support pronunciation data (including IPA and accent labels) when backed by a reliable source.
- Add synonyms, antonyms, collocations, word families, phrasal verbs, and idioms when relevant and verified.
- Distinguish sourced facts from generated examples, explanations, and model inferences.

### 3.2 Context understanding
- Interpret words and expressions within sentences and longer passages.
- Rank plausible senses using contextual evidence.
- Recognize supported multiword expressions, phrasal verbs, idioms, and grammatical forms.
- Explain why a particular interpretation fits the supplied context.
- Ask for clarification or abstain when the evidence is insufficient.

### 3.3 Teaching and practice
- Explain vocabulary and grammar at an appropriate CEFR level.
- Generate practice activities with answer explanations.
- Detect recurring learner difficulties from validated interaction data.
- Support review scheduling and progress tracking.
- Adapt practice difficulty without presenting uncertain inferences as established learner facts.

### 3.4 Evaluation and improvement
- Maintain a versioned evaluation set with expected answers and grading criteria.
- Measure lexical accuracy, sense selection, contextual interpretation, explanation quality, calibration, and learner-task performance.
- Run regression tests before releases and after material data or model changes.
- Record failures and corrections in a traceable way.

## 4. Explicit non-goals and boundaries

- This project is not intended to be a general-purpose chatbot unrelated to English learning.
- It must not claim that a model has permanently learned from a conversation or changed its neural weights unless a separately documented and verified training process did so.
- Learner feedback may update a learner profile or a reviewed data record; model fine-tuning is a separate, versioned, evaluated operation.
- It must not fabricate dictionary citations, pronunciations, etymologies, translations, or examples and label them as authoritative.
- It must not reproduce copyrighted dictionary content or datasets without a compatible license or permission.
- It must not collect personal data that is unnecessary for the learning purpose.

## 5. Core quality principles

1. **Accuracy before fluency:** a concise correct answer is better than a fluent unsupported answer.
2. **Sense separation:** meanings, grammatical roles, and usage contexts must remain distinguishable.
3. **Evidence and provenance:** externally sourced lexical facts must retain source and license metadata.
4. **Calibrated uncertainty:** the system must communicate ambiguity and abstain when appropriate.
5. **Learner-centred explanations:** language, detail, and difficulty should fit the task and learner level.
6. **Reproducibility:** datasets, prompts, models, evaluations, and releases should be versioned where practical.
7. **Privacy and security:** minimize collection, protect stored learner data, and document retention and deletion behavior.
8. **Accessibility:** provide readable layouts, keyboard-accessible interactions, and clear language.
9. **Maintainability:** prefer modular components, documented interfaces, and automated tests.
10. **Honest status reporting:** never describe a planned, drafted, or untested feature as completed.

## 6. Provisional architecture

The architecture is intentionally provisional until the existing codebase and requirements are assessed in later stages.

- **Presentation layer:** responsive dictionary and learning interface.
- **Application/API layer:** search, learner actions, exercise delivery, and progress operations.
- **Lexical data layer:** normalized entries, senses, forms, pronunciation, examples, relations, provenance, and license metadata.
- **Language intelligence layer:** contextual sense ranking, explanation, expression recognition, and controlled generation.
- **Learner model:** proficiency estimates, goals, activity history, and review state, with uncertainty and user controls.
- **Evaluation layer:** gold datasets, automated checks, regression reports, and human review workflows.
- **Operations layer:** observability, security controls, backups, and release management.

No specific database, framework, model provider, or hosting platform is mandated by this charter. Such decisions require evidence and documented trade-offs.

## 7. Data governance and copyright

Every external dataset or lexical source must be reviewed before use. Track at least:
- source name and version;
- source URL or stable identifier;
- license and permitted uses;
- retrieval or acquisition date;
- transformations applied;
- attribution requirements;
- fields or records derived from that source.

Do not bulk-copy proprietary dictionary definitions, examples, or pronunciation recordings without permission. Prefer openly licensed, public-domain, or independently authored material whose terms have been checked. Generated content must be labeled and evaluated appropriately.

## 8. Evaluation policy

A feature is not considered reliable merely because it works on a few hand-picked examples. Evaluation should include:
- representative ordinary cases;
- ambiguous words and multiple senses;
- inflected and misspelled inputs;
- idioms and phrasal verbs;
- varied sentence contexts;
- learner levels and language backgrounds;
- unsupported or insufficient-context cases;
- adversarial and regression cases.

Metrics and release thresholds must be defined from a documented baseline in the requirements and evaluation stages. Do not invent performance percentages before measurement.

## 9. Delivery protocol: one stage at a time

The project is organized into **2,000 numbered stages** to make progress auditable. The former 1,000-stage roadmap is superseded. The seven previously completed foundation deliverables are preserved as historical work and mapped to the expanded objective in docs/roadmap/2000_STAGE_PRODUCT_ALIGNMENT.md. This is a planning framework, not a claim that 2,000 stages or product capabilities have already been implemented.

For each stage:
1. Inspect the current repository state and relevant existing implementation.
2. State the stage objective, scope, dependencies, and acceptance criteria.
3. Implement only the current stage.
4. Run relevant tests and inspect their actual results.
5. Fix failures and rerun affected tests.
6. Update documentation and the stage ledger.
7. Commit changes to the intended branch.
8. Fetch the committed files again and verify their contents and commit state.
9. Mark the stage complete only when all acceptance criteria pass.

If a test, permission, or verification step fails, keep the stage open and report the blocker. Do not silently skip it or advance to a dependent stage.

## 10. High-level roadmap (2,000 stages)

| Stage range | Workstream |
|---|---|
| 001–100 | Product foundation, requirements, scientific method, architecture, repository and delivery governance |
| 101–200 | Linguistic scope, language inventory, linguistic ontology, concept taxonomy, and coverage policy |
| 201–300 | Source discovery, licensing, corpus acquisition, provenance, and data-rights governance |
| 301–400 | Data cleaning, normalization, deduplication, annotation, quality control, and ingestion |
| 401–500 | Lexical knowledge: entries, senses, expressions, definitions, translations, examples, and relations |
| 501–600 | Morphology, phonology, pronunciation, spelling variation, and language-specific forms |
| 601–700 | Grammar, syntax, dependency/constituency structures, and compositional analysis |
| 701–800 | Semantics, concepts, semantic relations, pragmatics, discourse, and cross-lingual alignment |
| 801–900 | Sentence and passage understanding, contextual interpretation, ambiguity, and word-sense disambiguation |
| 901–1000 | Neural model research, baselines, training data, training/adaptation pipelines, and model versioning |
| 1001–1100 | Retrieval, knowledge grounding, evidence validation, hybrid reasoning, and controlled generation |
| 1101–1200 | Teaching engine, explanations, curriculum, exercises, feedback, and learner adaptation |
| 1201–1300 | Evaluation science, gold/challenge sets, human review, calibration, regression, and error analysis |
| 1301–1400 | AI-to-AI knowledge exchange, knowledge packages, APIs, adapters, compatibility, and recipient-side evaluation |
| 1401–1500 | Multilingual expansion, transfer learning research, language-specific evaluation, and coverage certification |
| 1501–1600 | Application experience, developer platform, integrations, accessibility, and product workflows |
| 1601–1700 | Security, privacy, safety, legal/compliance review, licensing enforcement, and governance |
| 1701–1800 | Infrastructure, performance, reliability, observability, cost controls, backup, and recovery |
| 1801–1900 | Commercial readiness, packaging, documentation, support, pricing research, and customer validation |
| 1901–2000 | End-to-end acceptance, independent audits, release, deployment, monitoring, and iterative improvement |

The roadmap is a planning envelope, not a substitute for stage-level design. Every stage requires explicit scope, dependencies, deliverables, tests, acceptance criteria, and read-back evidence. The workstreams are cross-cutting where necessary; security, licensing, evaluation, and reproducibility apply throughout, not only in their named ranges.

The seven original foundation deliverables remain completed historical work. Their gaps against the expanded objective are recorded in docs/roadmap/2000_STAGE_PRODUCT_ALIGNMENT.md; future stages must close those gaps explicitly.

## 11. Architecture decision records

The following baseline decisions are adopted for planning and may be superseded through documented review:

- **ADR-001 — Separate lexical facts from model inference.** Store sourced dictionary data separately from generated or inferred content so their confidence and provenance remain clear.
- **ADR-002 — Model meanings as separate senses.** A lexical entry may contain multiple senses, each with its own grammatical, semantic, and usage metadata.
- **ADR-003 — Treat provenance and licensing as required data.** Data ingestion must not bypass source and license review.
- **ADR-004 — Make uncertainty a product behavior.** The system must be able to request context, present alternatives, or abstain.
- **ADR-005 — Separate learner adaptation from model training.** Updating a learner profile is not the same as changing model weights; training requires its own controlled pipeline and evaluation.

## 12. Stage ledger

| Stage | Name | Status | Evidence / exit condition |
|---|---|---|---|
| 001 | Project charter and delivery protocol | COMPLETE | Committed to `main`, fetched back, and all acceptance checks passed |
| 002 | Requirements and acceptance-test catalogue | COMPLETE | 74 requirement IDs, 30 initial acceptance tests; committed and read-back verified |
| 003 | AI-first system architecture and technical boundaries | COMPLETE | Architecture specification and machine-readable contract; 25 requirement links and final read-back checks passed |
| 004 | Repository baseline audit and development-foundation inventory | COMPLETE | Recursive tree, branch/repo metadata, README, missing runtime/tooling inventory, JSON baseline, and read-back verified |
| 005 | Technology selection criteria and decision framework | COMPLETE | Weighted 100-point rubric, mandatory gates, nine decision areas, AI-specific evidence protocol, JSON validation, and GitHub read-back verified |
| 006 | Logical lexical data model and storage design | COMPLETE | Vendor-neutral model with 18 entities, sense-level content, provenance/licensing, import lifecycle, typed relations, invariants, JSON validation, and GitHub read-back verified |
| 007 | API and inter-module contract design | COMPLETE | Versioned public routes, internal module boundaries, typed outcomes/errors, OpenAPI 3.1 specification, 33 local reference checks, README links, and GitHub read-back verified |
| 008 | Security architecture, authentication, authorization, and data protection design | COMPLETE | Vendor-neutral security/privacy architecture, 16-threat model, 36 controls, requirement traceability, JSON structural validation, and GitHub read-back verified |\n| 009 | Expanded language, conceptual knowledge, model-lifecycle, and AI-interoperability requirements | COMPLETE | Additive requirements specification; 40 stable requirement IDs, 20 expanded acceptance scenarios, reference/uniqueness checks, and GitHub read-back verified |

**Verified numbered stages completed:** 9 / 2,000  
**Legacy foundation deliverables retained:** 7 (original stages 001–007, completed under the former 1,000-stage plan)  
**Current roadmap:** 2,000 numbered stages  
**Current next numbered stage:** 010 (NOT STARTED)  
**Important:** stages 001–009 are documentation/design milestones; the product runtime, trained model, validated multilingual corpus, and external-AI knowledge transfer are not yet evidenced.

## 13. Stage 001 acceptance checklist

- [x] Confirm repository identity and owner.
- [x] Confirm default branch and connector-reported push permission.
- [x] Inspect the current README baseline.
- [x] Confirm that `PROJECT_MASTER.md` does not already exist on `main`.
- [x] Create and commit this charter to `main`.
- [x] Fetch the committed file from GitHub and verify its content.
- [x] Confirm the resulting commit SHA and final stage status.

Stage 001 is **COMPLETE**: the file was committed to `main`, fetched back from GitHub, and its title, roadmap, stage ledger, acceptance checklist, and stage count were verified. Stage 002 remains **NOT STARTED**.


## 14. Stage 002 acceptance record

- [x] Product requirements explicitly define an AI-first English learning dictionary.
- [x] Dictionary, contextual AI, teaching, learner adaptation, data, privacy, and evaluation requirements are separately identified.
- [x] Stable requirement IDs, priorities, and acceptance conditions are present.
- [x] Initial test catalogue contains T-001 through T-030.
- [x] Neural model training is distinguished from learner-state updates.
- [x] Requirements document committed to `main`.
- [x] Requirements document fetched back and key sections, 74 requirement IDs, and 30 test IDs verified.
- [x] Requirements document status updated and re-fetched successfully.

**Stage 002 result:** COMPLETE.  
**Evidence:** `docs/requirements/REQUIREMENTS_AND_ACCEPTANCE_TESTS.md`  
**Requirements document commit:** `3add4f5d13bc6d8bbbd9818c697547578580fdf3`


## 15. Stage 003 acceptance record

- [x] Inspect repository state and confirm that no application source code or runtime exists yet.
- [x] Define the AI-first hybrid neural/retrieval architecture and component boundaries.
- [x] Separate lexical, learner, inference, evaluation, and operations data domains.
- [x] Define the contextual AI request pipeline and explicit uncertainty/failure outcomes.
- [x] Define model gateway, model selection gates, data governance, security, privacy, and observability boundaries.
- [x] Add machine-readable architecture contract.
- [x] Parse the JSON contract and verify required modules, data domains, pipeline ordering, outcome states, and invariants.
- [x] Verify 25 requirement references against the requirements catalogue.
- [x] Commit both architecture artifacts to `main`.
- [x] Fetch both files back from GitHub and rerun the final consistency checks.
- [x] Record the stage result only after all artifact checks passed.

**Stage 003 result:** COMPLETE — architecture artifacts and consistency checks passed.  
**Architecture specification:** `docs/architecture/SYSTEM_ARCHITECTURE.md`  
**Machine-readable contract:** `docs/architecture/architecture-contract.json`  
**Architecture specification commit:** `3511343263d1ccc78fed4014891d4ef08db755c3`  
**Machine-readable contract commit:** `498ed04448a8b846afd25378ca7dae9813444050`

**Scope limitation:** Stage 003 validates architecture design artifacts, not a running AI implementation. The repository has no application source code yet. Model selection and executable prototypes remain future work and must be evaluated in their own stages.


## 16. Stage 004 acceptance record

- [x] Confirm repository identity, visibility, default branch, and connector permissions.
- [x] Inspect the complete recursive tree for `main`.
- [x] Inspect README contents and replace the placeholder with an accurate project overview.
- [x] Inspect branch inventory and branch-protection state.
- [x] Check for application source, tests, CI workflows, dependency manifests, lockfiles, ignore rules, license, and governance files.
- [x] Record repository facts separately from future recommendations.
- [x] Create the human-readable repository baseline audit.
- [x] Create and parse the machine-readable repository baseline inventory.
- [x] Reconcile the inventory with the recursive Git tree and GitHub metadata.
- [x] Commit the README and audit artifacts to `main`.
- [x] Fetch the committed files again and verify their contents.
- [x] Update this stage ledger only after all artifact checks passed.

**Stage 004 result:** COMPLETE — repository inventory and documentation-baseline checks passed.  
**Audit report:** `docs/repository/REPOSITORY_BASELINE_AUDIT.md`  
**Machine-readable inventory:** `docs/repository/repository-baseline.json`  
**README:** `README.md`  
**Audit report commit:** `9fef3a616b78bd676934b1fba4e6b3c70fb97ff8`  
**Machine-readable inventory commit:** `ff792e905355e9c956930680760fe3295d4ff857`  
**README commit:** `9705cf8a6ea02224533b11100ed557ebfe0b874c`

**Scope limitation:** The repository has no executable application, dependency manifest, test suite, or CI workflow yet. Stage 004 therefore verified repository structure and audit artifacts; it did not claim runtime tests, dependency vulnerability scans, or model execution.


## 17. Stage 005 acceptance record

- [x] Define weighted technology-selection criteria totaling 100.
- [x] Define a 1–5 score scale and explicit UNSCORED state.
- [x] Define mandatory rejection gates that override weighted scoring.
- [x] Separate client, backend, database, lexical search, vector retrieval, inference, jobs, hosting, and CI decisions.
- [x] Define a reproducible evidence protocol for candidate comparisons.
- [x] Include task-specific AI evaluation dimensions.
- [x] Create a machine-readable rubric and decision register.
- [x] Keep all technology choices OPEN or DEFERRED; make no unsupported selection.
- [x] Commit framework, rubric, and README links.
- [x] Fetch artifacts back from GitHub and verify content.
- [x] Validate JSON, score weights, IDs, gates, and README links.
- [x] Update the ledger only after verification passed.

**Stage 005 result:** COMPLETE — technology decision framework documented and structurally verified.  
**Framework:** `docs/decisions/TECHNOLOGY_SELECTION_FRAMEWORK.md`  
**Machine-readable rubric:** `docs/decisions/technology-selection-rubric.json`  
**Framework verification commit:** `e1200a9e990dca3279b0af56e51d4c1419d31a5c`  
**Rubric verification commit:** `0313a33fe44b5fdc4a74004915e859e54543bcd0`

**Scope limitation:** No technologies, models, databases, or providers were benchmarked or selected in this stage. The next stage must gather evidence for a bounded technology decision.


## 18. Stage 006 acceptance record

- [x] Define a vendor-neutral logical lexical data model.
- [x] Separate lexical entries, senses, expressions, and expression senses.
- [x] Model sense-specific definitions, translations, examples, pronunciation, labels, and relations.
- [x] Model source, dataset release, license, provenance, import batch, and editorial revisions.
- [x] Define identity, cardinality, language, provenance, versioning, and referential invariants.
- [x] Define staging, quarantine, validation, and publication lifecycle.
- [x] Separate canonical lexical facts from derived search data, model inference, learner state, and evaluation truth.
- [x] Include a conceptual ER diagram and an illustrative non-production record.
- [x] Map the design to the relevant requirements.
- [x] Create and validate a machine-readable contract with 18 entities and resolvable declared foreign-key targets.
- [x] Commit artifacts and README links; fetch them back and verify.
- [x] Update this ledger only after all artifact checks passed.

**Stage 006 result:** COMPLETE — logical data model and machine-readable contract structurally verified.  
**Logical model:** `docs/data/LOGICAL_LEXICAL_DATA_MODEL.md`  
**Machine-readable contract:** `docs/data/lexical-data-model.json`  
**Logical model verification commit:** `53fcab46a7d314bb6ea7d04b760706c4089980ad`  
**Contract verification commit:** `7495ed215d043ba7508f76d84adfe07417e7c193`

**Scope limitation:** This is a logical design, not a deployed database schema. No DBMS was selected, no migrations were executed, no production records were imported, and no query performance benchmark was run.


## 19. Stage 007 acceptance record

- [x] Define the public API surface and versioning policy.
- [x] Specify lexical search, entry retrieval, and contextual interpretation contracts.
- [x] Define typed uncertainty outcomes and stable error codes.
- [x] Define internal module contracts across API, orchestrator, lexical service, AI engine, model gateway, and validator.
- [x] Define request IDs, deadlines, bounded retries, rate limiting, and privacy-safe logging expectations.
- [x] Define authentication and authorization boundaries without prematurely exposing learner endpoints.
- [x] Create an OpenAPI 3.1 machine-readable contract with reusable schemas and examples.
- [x] Validate all 33 local schema references, route coverage, typed response payloads, and required contract invariants.
- [x] Commit artifacts and README links, then fetch them back from GitHub.
- [x] Update this ledger only after read-back verification.

**Stage 007 result:** COMPLETE — API and inter-module contract design structurally verified.  
**Contract specification:** `docs/api/API_AND_INTERMODULE_CONTRACTS.md`  
**OpenAPI document:** `docs/api/openapi-v1.json`  
**Contract verification commit:** `96c6400632c731c689b0a25a164490aef32ec520`  
**OpenAPI verification commit:** `49971c4b0a00ea19ee4c761f467c0f57c7aff472`

**Scope limitation:** No API server, executable endpoint, authentication integration, contract-test runner, or runtime behavior was implemented or tested in this stage. The OpenAPI server URL is a placeholder and must be replaced during deployment.

## 19. 2,000-stage alignment record

A one-time, non-numbered alignment review was completed on 2026-11-28 to reconcile the original seven foundation deliverables with the expanded product objective: a commercial AI language-knowledge engine with multilingual representation, contextual sentence understanding, neural learning/evaluation, teaching, and controlled AI-to-AI knowledge exchange.

- Alignment report: docs/roadmap/2000_STAGE_PRODUCT_ALIGNMENT.md
- Machine-readable mapping: docs/roadmap/2000_stage_alignment.json
- Review scope: all seven legacy stages and their governing artifacts.
- Outcome: the former roadmap is superseded by the 2,000-stage workstream plan; the seven original commits remain valid historical foundation evidence; capability gaps are assigned to explicit follow-up work.
- Accounting: this alignment review is not numbered and did not increment the product-stage counter. Stage 008 was subsequently completed as the security/privacy design milestone; Stage 009 is recorded below.
- Implementation truth: no runtime, trained model, large-scale corpus, or successful external-AI knowledge transfer is claimed by this alignment update.

## 20. Stage 008 acceptance record

- [x] Define product assets, trust boundaries, and STRIDE-like threat scenarios.
- [x] Classify public, internal, personal, and restricted data.
- [x] Define authentication/session requirements and defer provider selection.
- [x] Define deny-by-default authorization, server-derived identity, and tenant isolation.
- [x] Define AI prompt-injection, output-validation, and deterministic tool-authorization controls.
- [x] Define privacy minimization, consent, retention, deletion, and age-appropriate safeguards.
- [x] Define encryption, key management, secrets, logging, rate limiting, supply-chain, incident, and recovery controls.
- [x] Define AI-to-AI export boundaries, signed/versioned knowledge packages, recipient authorization, and recipient-side validation.
- [x] Record conditional Supabase implementation guardrails without modifying an unrelated Supabase project.
- [x] Map controls to existing requirement IDs.
- [x] Validate 16 unique threats, 36 unique controls, all threat-to-control references, requirement references, and machine-readable JSON.
- [x] Commit both artifacts to GitHub and fetch them back for read-back verification.
- [x] Update README and this stage ledger only after artifact checks passed.

**Stage 008 result:** COMPLETE — security and privacy design artifacts passed structural and repository read-back checks.

- Security architecture: `docs/security/SECURITY_AND_PRIVACY_ARCHITECTURE.md`
- Machine-readable threat model: `docs/security/security-threat-model.json`
- Scope limitation: no authentication provider, production database, RLS policy, encryption deployment, secrets manager, rate limiter, monitoring system, deletion worker, backup process, or runtime security test was implemented or deployed. No Supabase project was modified.
- Next numbered stage: 009 (NOT STARTED).



## 21. Stage 009 acceptance record

- [x] Preserve the original requirement and test IDs without renumbering them.
- [x] Define language/variety/script identity, sense-aware cross-lingual mapping, morphology, constructions, and coverage profiles.
- [x] Define stable concept identifiers, typed semantic relations, assertion provenance, and conflict handling.
- [x] Define model versioning, training-data lineage, leakage prevention, evaluation gates, rollback, and learner-data exclusion.
- [x] Define versioned AI-to-AI knowledge exchange, package metadata, integrity, authorization, privacy, adapters, and recipient-side acceptance.
- [x] Add 20 expanded acceptance scenarios with stable IDs.
- [x] Verify 40 new requirement IDs are unique and all test references resolve.
- [x] Verify the extension makes no claim of an existing runtime, trained model, multilingual corpus, or successful external-AI integration.
- [x] Link the extension from this charter and README.
- [x] Commit the extension and fetch it back from GitHub for read-back verification.

**Stage 009 result:** COMPLETE — expanded requirements and acceptance scenarios committed and structurally verified.

- Expanded requirements: `docs/requirements/EXPANDED_LANGUAGE_AND_AI_INTEROPERABILITY_REQUIREMENTS.md`
- Commit: `1c006b659eb615053b57835d64c201c007297585`
- Scope limitation: requirements/design only; no runtime, ontology database, corpus, model registry, training pipeline, package exchange service, or external-AI adapter was implemented.

**Next numbered stage:** 010 (NOT STARTED).
