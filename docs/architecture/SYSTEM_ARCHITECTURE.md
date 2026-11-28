# System Architecture — AI Learner Dictionary

**Stage:** 003 — AI-first system architecture and technical boundaries  
**Status:** Stage 003 complete — architecture baseline committed, fetched back, and verification checks passed. This remains a design artifact, not an implementation claim.  
**Parent documents:** `/PROJECT_MASTER.md`, `/docs/requirements/REQUIREMENTS_AND_ACCEPTANCE_TESTS.md`  
**Machine-readable companion:** `architecture-contract.json`  
**Date:** 2026-11-28

---

## 1. Architecture mission

Design a system in which neural language understanding is a first-class capability, while lexical facts remain structured, traceable, and independently verifiable. The product must not collapse into either extreme:

- a static dictionary that cannot reason about context; or
- an unconstrained chatbot that produces fluent but unsupported lexical claims.

The target is a **hybrid neuro-symbolic learning system**: neural models interpret language and generate explanations; lexical retrieval supplies trusted candidate meanings and evidence; deterministic validation and explicit uncertainty controls constrain the result; learner services adapt practice using recorded evidence.

This document establishes module boundaries, data ownership, contracts, processing flows, failure behavior, and model-selection gates. It intentionally does not choose a specific model vendor, database, hosting provider, or framework before comparative experiments and deployment constraints are known.

## 2. System context

### 2.1 External actors and systems

- **Learner:** searches words, submits context, asks questions, practices, and manages learning data.
- **Content reviewer:** reviews lexical records, source licenses, corrections, and evaluation cases.
- **Model runtime:** executes selected neural models behind a stable internal interface.
- **Lexical sources:** approved datasets and independently authored records with recorded provenance and license terms.
- **Operations owner:** monitors service health, model versions, costs, incidents, and releases.

### 2.2 System boundary

The product owns the learner experience, request orchestration, lexical normalization and provenance, retrieval policy, AI validation, learner state, evaluation, and operational controls. External model providers or hosted runtimes are replaceable dependencies, not the product's source of truth.

No external model is permitted to write directly into canonical lexical records or learner history. All writes pass through domain services with validation and authorization.

## 3. Architectural principles

1. **Neural understanding is central:** context interpretation, expression detection, explanation, and tutoring use evaluated language models or learned components rather than keyword matching alone.
2. **Retrieval grounds facts:** a model should receive relevant lexical candidates and evidence, not invent dictionary records.
3. **Separate truth domains:** canonical lexical facts, model inferences, learner records, and evaluation truth are separate data domains.
4. **Explicit contracts:** modules communicate through versioned schemas and typed outcomes.
5. **Uncertainty is an outcome:** supported results include `resolved`, `ambiguous`, `insufficient_context`, and `out_of_coverage`; failure must not be disguised as certainty.
6. **Model portability:** model providers and model versions are hidden behind a model gateway.
7. **Reproducibility:** every evaluated response can be associated with model, prompt/configuration, lexical-data, and evaluation versions, subject to privacy-safe logging.
8. **Human-governed knowledge:** imported or proposed lexical facts are not canonical until source/license and quality checks pass.
9. **Privacy by design:** learner data is minimized, access-controlled, and isolated from public lexical content.
10. **Quality before scale:** no model or data expansion is promoted solely because it increases coverage or reduces latency.

## 4. Logical architecture

The system is divided into the following logical components. These are responsibility boundaries, not a requirement to deploy every component as a separate microservice. The initial implementation should prefer a modular monolith or a small number of deployable services until measured scale justifies distribution.

### 4.1 Client applications

Responsibilities:
- dictionary search and sense display;
- context submission and explanation display;
- learning exercises and progress views;
- user controls for language, CEFR level, personalization, and data;
- clear labels for sourced facts, generated examples, and uncertain inference.

The client must not contain model-provider secrets, privileged database credentials, or business rules that are authoritative only on the client.

### 4.2 API and identity boundary

Responsibilities:
- authenticate users where accounts are supported;
- validate request size, shape, language, and rate limits;
- authorize learner-owned resources;
- expose versioned application APIs;
- return stable error codes and request identifiers.

Public dictionary search may have a limited anonymous mode. Learner-specific history and profile operations require authorization. Authentication and authorization must remain separate concerns.

### 4.3 Application orchestrator

Responsibilities:
- coordinate the request lifecycle;
- select the appropriate task workflow;
- apply timeout, retry, cancellation, and budget policies;
- combine retrieval, model inference, validation, and response formatting;
- preserve request traceability without storing unnecessary personal text.

It is not itself the source of lexical truth and must not bypass domain-service validation.

### 4.4 Language understanding engine

This is the core AI subsystem. It may contain several learned and deterministic sub-capabilities behind one internal interface:

- language and task identification;
- tokenization and morphological analysis;
- syntactic and semantic context encoding;
- multiword-expression and phrasal-verb candidate detection;
- contextual word-sense ranking;
- ambiguity and confidence estimation;
- explanation planning and controlled generation;
- learner-level language adaptation.

A transformer-based neural model is a likely baseline for contextual representation and generation, but the final model composition must be selected empirically. Smaller specialized models may handle classification or ranking if they improve accuracy, latency, cost, or reliability. Rule-based morphology and expression patterns may complement learned components; they must not replace contextual intelligence.

### 4.5 Lexical retrieval and knowledge service

Responsibilities:
- resolve queried forms to candidate lemmas;
- retrieve entries, senses, expressions, examples, and typed relations;
- filter by language, part of speech, region, register, and source policy;
- return provenance, license metadata, and review state with evidence;
- expose stable lexical identifiers.

The service must distinguish exact lexical matches from spelling suggestions and generated hypotheses. Vector similarity may help candidate discovery, but similarity alone cannot establish a dictionary fact or license permission.

### 4.6 Model gateway

Responsibilities:
- expose a provider-neutral inference interface;
- select an approved model/version for a task;
- enforce input/output limits and timeouts;
- record model/configuration identifiers;
- normalize provider errors;
- support fallback or safe abstention when a model is unavailable.

The gateway must not silently switch to an unapproved model version. Model selection and fallback policy are configuration-controlled and testable.

### 4.7 Evidence and response validator

Responsibilities:
- verify that selected sense IDs exist in retrieved evidence;
- verify that citations/source identifiers are genuine and permitted for display;
- detect unsupported factual claims where feasible;
- ensure uncertainty state matches available evidence;
- validate response schema and learner-level constraints;
- reject or repair invalid output, then abstain if validation still fails.

A validator cannot mathematically guarantee semantic truth. Its coverage and known limitations must be evaluated; human review remains necessary for high-risk lexical-data changes and gold evaluation sets.

### 4.8 Learner model and learning service

Responsibilities:
- store user-controlled goals and preferences;
- record learning events such as attempts, answers, corrections, and review outcomes;
- estimate mastery with uncertainty rather than treating one answer as proof;
- select exercises and review timing;
- explain why an item is scheduled or recommended;
- support inspection, correction, export, and deletion according to policy.

The learner model is not the neural language model. Learner-state updates do not update neural weights.

### 4.9 Evaluation and quality platform

Responsibilities:
- maintain versioned gold and challenge sets;
- run offline evaluation and regression suites;
- compare candidate models and prompts;
- measure accuracy, calibration, abstention, grounding, educational quality, latency, cost, and robustness;
- block promotion when required gates fail;
- preserve reproducible reports.

Evaluation data must be legally usable and must not accidentally contain private learner records.

### 4.10 Data and infrastructure layer

Logical stores should be separated by data domain:
- canonical lexical data and provenance;
- learner profile and learning events;
- evaluation datasets and reports;
- operational metrics and privacy-safe traces;
- model and prompt registry metadata.

The actual database technologies are deferred until schema, query patterns, security, backup, and cost requirements are measured.

## 5. Core AI request pipeline

For a contextual word question, the target request lifecycle is:

1. **Validate request:** enforce schema, size, authorization, and task limits.
2. **Analyze input:** identify the target span, language, likely lemma, inflection, syntax, and expression candidates.
3. **Retrieve candidates:** fetch relevant lexical entries and senses, including provenance and license metadata.
4. **Interpret context:** use a neural contextual model to rank senses and detect expression-level meaning using the supplied passage.
5. **Assess evidence:** compare the top candidate, alternatives, context clues, and model uncertainty.
6. **Choose outcome:** resolve, present alternatives, request clarification, or abstain.
7. **Generate teaching response:** explain the result at the requested CEFR level and in the requested language.
8. **Validate response:** ensure selected sense identifiers and factual claims are grounded in available evidence; validate output structure.
9. **Return response:** include the outcome, explanation, evidence references, and uncertainty state.
10. **Record permitted learning event:** only if the learner action qualifies and the user/data policy permits it. This is not model training.

### 5.1 Required outcome states

- `resolved`: evidence supports one interpretation sufficiently for the task.
- `ambiguous`: two or more interpretations remain plausible and materially different.
- `insufficient_context`: the supplied text does not support a responsible choice.
- `out_of_coverage`: required lexical evidence is not available.
- `service_unavailable`: a required dependency failed and no safe fallback can answer.
- `invalid_request`: input does not meet the API contract.

The interface must not turn `ambiguous`, `out_of_coverage`, or `service_unavailable` into a confident single-sense answer.

## 6. Canonical data domains

### 6.1 Lexical knowledge domain

Core conceptual entities:
- **LexicalEntry:** stable lemma/headword and language.
- **LexicalForm:** spelling, inflection, script/normalization details, and form type.
- **Sense:** a distinct meaning belonging to an entry, with its own definition and usage.
- **Expression:** multiword lexical unit such as an idiom or phrasal verb.
- **Pronunciation:** phonetic representation, accent/variety, audio reference if licensed, and source.
- **LexicalRelation:** typed relation such as synonym, antonym, derivation, or collocation.
- **Example:** sentence plus provenance and whether it is sourced, reviewed, or generated.
- **SourceRecord:** source/version, license, attribution, acquisition date, and transformation history.
- **ReviewRecord:** review state, reviewer/process, timestamp, and change rationale.

Every sense, form, relation, and pronunciation must be traceable to an entry or expression and retain its own provenance where appropriate. A word's translation is sense-specific.

### 6.2 Learner domain

Core conceptual entities:
- **LearnerProfile:** preferences and goals explicitly supplied or user-approved.
- **LearningEvent:** a time-stamped event with task, item reference, response outcome, and minimal necessary context.
- **MasteryEstimate:** estimate for a defined skill/item, including evidence count, uncertainty, and update method.
- **ReviewSchedule:** due date and scheduling rationale.
- **ConsentPreference:** user-controlled optional data-use preferences.

Learner records must be access-controlled by learner identity. Public lexical records must not contain private learner identifiers.

### 6.3 AI inference domain

Model-produced interpretations are transient or separately stored inference artifacts, never canonical lexical facts by default. An inference artifact should carry:
- request/task identifier;
- candidate sense identifiers;
- outcome state;
- model and configuration version;
- evidence references;
- confidence/calibration metadata where available;
- creation time and expiry/retention policy.

Avoid retaining raw learner passages unless a documented purpose, consent/legal basis, and retention rule justify it.

## 7. Internal interface contracts

The machine-readable companion file defines the initial module inventory, pipeline stages, outcome states, data boundaries, and non-negotiable invariants.

The following logical interfaces are required:

### 7.1 Context interpretation request

Inputs:
- target text or target span;
- surrounding sentence/passage;
- requested explanation language;
- optional CEFR target;
- optional learner-approved preferences;
- request ID and contract version.

Outputs:
- outcome state;
- candidate senses with stable lexical IDs;
- evidence references and contextual clues;
- uncertainty indication;
- explanation plan or clarification question;
- model/configuration metadata suitable for safe audit.

### 7.2 Lexical retrieval request

Inputs:
- query form;
- optional language;
- optional context-derived lemma/POS hints;
- filters and result limit.

Outputs:
- exact matches and suggestions in separate collections;
- entries and sense candidates;
- forms, expression matches, and typed relations;
- provenance and license/review state.

### 7.3 Learner event request

Inputs:
- authenticated learner identity from trusted server context;
- event type;
- learning item identifier;
- answer result or review outcome;
- minimal metadata required for adaptation.

Outputs:
- accepted/rejected event;
- updated learner-state version if applicable;
- next review recommendation with rationale.

The client must never be allowed to set another learner's identity in a request body and thereby gain access to that learner's records.

## 8. Model strategy and selection gates

### 8.1 Initial model strategy

Start with an evaluated pre-trained transformer-based model or model service behind the model gateway. Compare at least:
- contextual sense ranking quality;
- idiom and phrasal-verb interpretation;
- explanation faithfulness;
- multilingual English/Persian support;
- uncertainty calibration and abstention;
- latency, cost, privacy, and operational constraints.

A specialized classifier/ranker may be added if experiments show measurable benefit. Fine-tuning is not a default first step: it requires an appropriately licensed, curated dataset, a baseline, reproducible training, evaluation, and rollback.

### 8.2 Promotion gates

A candidate model/configuration cannot be promoted solely because it produces attractive demonstrations. It must:
- pass the versioned gold and challenge sets;
- meet pre-approved quality thresholds for each critical task;
- show acceptable calibration and abstention behavior;
- avoid material regression on existing supported tasks;
- meet privacy, security, latency, and cost constraints;
- have a documented model card/configuration record and rollback path.

Numeric thresholds are deliberately deferred until the evaluation set and baseline are established. A threshold without a representative measurement protocol would create false confidence.

### 8.3 Training-data governance

Any future training or fine-tuning dataset must have:
- lawful and compatible data rights;
- provenance and license records;
- deduplication and quality checks;
- personal-data screening and appropriate consent;
- train/validation/test separation;
- contamination checks against evaluation sets;
- versioned preprocessing and reproducible training metadata.

Evaluation gold data must not be used for training unless a documented policy explicitly permits it and a separate uncontaminated test set remains.

## 9. Reliability, failure handling, and observability

- Apply bounded timeouts and retries only to idempotent operations.
- Use request IDs and trace IDs across internal module boundaries.
- Distinguish no lexical match from retrieval service failure.
- Distinguish model refusal/abstention from model runtime failure.
- If the model is unavailable, offer safe lexical lookup only when the user request can be answered from verified records; otherwise return a clear service-unavailable result.
- Do not silently replace a failed contextual interpretation with the most frequent dictionary sense.
- Record model/configuration, lexical-data version, and evaluation version in privacy-safe operational metadata.
- Do not log secrets, authentication tokens, or unnecessary raw learner text.
- Provide health checks, error-rate monitoring, latency/cost monitoring, and rollback procedures before production deployment.

## 10. Security and privacy boundaries

- Keep secrets exclusively in managed secret storage or deployment environment configuration; never commit them.
- Enforce server-side authorization for learner data.
- Use least-privilege service credentials and separate read/write roles where practical.
- Validate and limit user input before model invocation.
- Treat retrieved text and model output as untrusted data; neither may execute instructions or alter system policy.
- Prevent model output from directly invoking privileged tools or writing canonical records.
- Apply retention and deletion rules to learner events, inference logs, backups, and exports.
- Separate public lexical content from private learner content at both schema and authorization layers.
- Review external model-provider retention and data-use terms before sending learner content.

## 11. Deployment topology: intentionally deferred

The logical design can be deployed initially as a modular application with separate logical modules and managed external model inference. Separate services, queues, vector infrastructure, and self-hosted model serving should be introduced only when measured workload, isolation, privacy, or latency requirements justify them.

No cloud vendor or database is selected in this stage. Stage 004 and later work must assess:
- current repository implementation and intended client platform;
- data volume and query patterns;
- model runtime options and privacy terms;
- cost/latency budgets;
- backup, restore, and operational ownership;
- developer workflow and testability.

## 12. Architecture risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Fluent hallucination | Incorrect definitions or explanations | Retrieval grounding, evidence validation, uncertainty, gold tests |
| Wrong sense selected | Learner learns an incorrect meaning | Contextual evaluation, alternatives, abstention |
| Poor source licensing | Legal and product risk | Source/license gate before ingestion |
| Model provider lock-in | Expensive or blocked migration | Provider-neutral model gateway and stable contracts |
| Learner data leakage | Privacy harm | Data-domain separation, authorization, minimization, retention controls |
| False confidence scores | Misleading certainty | Calibration evaluation; do not expose uncalibrated scores as probabilities |
| Premature microservices | Complexity and operational burden | Start modular; split only on measured need |
| Evaluation contamination | Inflated quality estimates | Dataset separation and provenance |
| Silent model fallback | Unreproducible behavior | Explicit model/configuration version and controlled fallback |
| Scope expansion | Quality dilution | Stage gates and traceable requirements |

## 13. Architecture verification checklist

This stage is complete only when:
- the architecture is explicitly AI-first and describes a neural contextual-understanding role;
- lexical facts, AI inferences, learner data, and evaluation truth have separate ownership;
- the end-to-end contextual interpretation pipeline and uncertainty outcomes are defined;
- model/provider selection is deferred to evidence-based experiments rather than guessed;
- privacy, security, licensing, failure behavior, and observability boundaries are specified;
- the machine-readable architecture contract parses and agrees with this document;
- requirement traceability and architecture invariants are checked;
- both files are committed to `main`, fetched back, and revalidated;
- the master stage ledger records completion only after all checks pass.

**Stage 003 status:** COMPLETE — both architecture artifacts were committed to `main`, fetched back, parsed, and passed the verification checks recorded below.

### 13.1 Verification record

- [x] Parsed the machine-readable JSON contract successfully.
- [x] Verified the neural language-understanding role and all required core modules.
- [x] Verified separate lexical, learner, inference, evaluation, and operations data domains.
- [x] Verified pipeline ordering from retrieval through contextual interpretation, validation, and response delivery.
- [x] Verified all six explicit outcome states, including ambiguity and safe failure states.
- [x] Verified 25 requirement references against the approved requirements catalogue.
- [x] Verified that no model provider or model version was prematurely selected.
- [x] Verified the separation between learner-state updates and neural model training.
- [x] Re-fetched both committed files from GitHub and checked their content.

**Important limitation:** the repository currently contains no application source code or executable product runtime. Stage 003 is an architecture-definition stage; these checks validate the architecture artifacts and their consistency, not the accuracy of a deployed AI model.
