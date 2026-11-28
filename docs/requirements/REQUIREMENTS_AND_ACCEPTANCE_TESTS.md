# Requirements and Acceptance-Test Catalogue

**Project:** AI Learner Dictionary  
**Stage:** 002 — Requirements and acceptance-test catalogue  
**Status:** Stage 002 complete — requirements and initial acceptance catalogue committed and read-back verified. Listed capabilities remain planned until implemented and tested.  
**Parent charter:** `/PROJECT_MASTER.md`  
**Date:** 2026-11-28

---

## 1. Purpose and product definition

The product is an **AI-first English learning and dictionary system**. It is not a static word list with a generic chatbot attached. Its central intelligence must help a learner understand language, interpret meaning in context, learn vocabulary and grammar, receive useful explanations, and improve through evaluated practice.

The product combines several cooperating capabilities:

1. A structured, source-aware lexical knowledge base.
2. A language-understanding and reasoning layer that interprets context rather than merely matching keywords.
3. Retrieval and grounding that connect AI responses to trusted lexical evidence.
4. A teaching layer that explains concepts at an appropriate proficiency level.
5. A learner model that adapts practice based on observed and validated learning evidence.
6. An evaluation system that tests accuracy, uncertainty, robustness, and educational usefulness.

The system may use neural language models, including transformer-based models, but a model name or architecture alone is not proof of quality. The eventual architecture must be selected through measured experiments, documented trade-offs, and safety/privacy review.

## 2. Product outcomes

The system should enable a learner to:

- discover a word from its base form, inflection, common variant, or supported partial spelling;
- distinguish different meanings of the same spelling;
- understand which meaning fits a sentence or passage and why;
- understand idioms, phrasal verbs, collocations, grammar, register, and natural usage;
- receive clear English explanations calibrated to a learning level, with Persian support where requested;
- learn unknown words from context while being told when the inference is uncertain;
- practice vocabulary and grammar through useful, varied exercises;
- receive corrections that explain the underlying misconception;
- revisit material at an appropriate time and monitor learning progress;
- correct learner-profile assumptions and control personal learning data.

## 3. Requirement conventions

- **Priority:** P0 = essential foundation; P1 = important product capability; P2 = later enhancement.
- **Type:** FR = functional; AI = intelligence/model; DATA = data; NFR = non-functional; PRIV = privacy/security; EVAL = evaluation.
- **Acceptance:** each requirement must be verifiable through one or more tests or an explicitly documented review.
- A requirement marked planned is not implemented merely because it appears here.
- Numeric quality thresholds must be set after a representative baseline dataset and evaluation protocol exist. No performance score is invented in this stage.

## 4. Functional requirements

### 4.1 Search and lexical entry

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| FR-001 | P0 | Search an exact headword. | An exact supported query returns its lexical entry and available senses. |
| FR-002 | P0 | Resolve common inflected forms to the correct lemma without losing the queried form. | Supported forms such as plural nouns and regular/irregular verb forms resolve to the correct entry and identify the form. |
| FR-003 | P1 | Support spelling variants and carefully bounded partial search. | Results distinguish exact matches from suggestions and do not silently substitute a different word. |
| FR-004 | P0 | Represent multiple senses separately. | Each sense has its own identifier, definition, grammatical information, examples, and provenance. |
| FR-005 | P0 | Represent part of speech at entry and sense level where needed. | A word used as different parts of speech is not incorrectly merged. |
| FR-006 | P1 | Show pronunciation and IPA when reliable data is available. | Pronunciation is associated with the relevant variety/accent and is not fabricated when missing. |
| FR-007 | P1 | Show morphology and word-family relations when supported. | Inflections and derivations are typed and distinguishable from loose semantic associations. |
| FR-008 | P1 | Show synonyms, antonyms, collocations, and usage labels when supported. | Relations include their type and do not imply perfect interchangeability. |
| FR-009 | P0 | Provide learner-friendly English definitions and Persian equivalents where available. | Definition and translation are linked to a specific sense, not just to the spelling. |
| FR-010 | P1 | Support idioms and phrasal verbs as first-class expressions. | Multiword expressions can be searched and interpreted as units, with separable usage notes where relevant. |
| FR-011 | P1 | Provide natural examples and usage notes. | Examples are grammatical, contextually appropriate, and labeled as sourced or generated. |
| FR-012 | P1 | Record register, domain, dialect, and usage restrictions when known. | Labels such as formal, informal, slang, British, or technical are evidence-backed and attached to the appropriate sense/expression. |

### 4.2 Contextual language understanding

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| FR-013 | P0 | Accept a sentence or passage as context for a queried word/expression. | The system analyzes the supplied context rather than returning only the most common dictionary sense. |
| FR-014 | P0 | Rank plausible senses for the context. | The selected sense is supported by contextual evidence; alternatives are shown when ambiguity remains material. |
| FR-015 | P0 | Explain why a sense fits. | The explanation points to relevant words, syntax, or discourse clues in the supplied context. |
| FR-016 | P1 | Interpret supported idioms, phrasal verbs, and collocations in context. | The expression-level interpretation is considered before literal word-by-word translation. |
| FR-017 | P1 | Handle context longer than one sentence. | Relevant references across a passage can inform interpretation without inventing facts outside the passage. |
| FR-018 | P0 | Detect insufficient or contradictory context. | The system asks for clarification, offers qualified alternatives, or abstains instead of asserting an unsupported answer. |
| FR-019 | P1 | Explain grammatical function in context. | The system can distinguish, for example, a participle used in a verb phrase from an adjective when the context supports that distinction. |

### 4.3 Teaching and learning

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| FR-020 | P0 | Adapt explanation complexity to a selected or estimated CEFR level. | The same concept can be explained at different levels without changing the underlying factual meaning. |
| FR-021 | P0 | Provide Persian support when requested while preserving useful English exposure. | Translation, explanation, and examples remain clearly separated. |
| FR-022 | P1 | Teach grammar as well as vocabulary. | Grammar explanations include form, meaning, usage, and contrastive examples where useful. |
| FR-023 | P1 | Generate exercises with answer keys and explanations. | Each exercise has a defined learning objective, valid answer criteria, and an explanation for the correct answer. |
| FR-024 | P1 | Diagnose the misconception behind a learner answer. | Feedback identifies the specific error when evidence permits and avoids unsupported claims about the learner. |
| FR-025 | P1 | Offer varied practice formats. | Supported formats may include multiple choice, gap fill, sentence correction, matching, and learner-produced examples. |
| FR-026 | P1 | Track learning evidence over time. | Progress records distinguish attempts, correct answers, confidence, review status, and inferred mastery. |
| FR-027 | P1 | Schedule review based on learning evidence. | Review intervals can be explained and adjusted; a single mistake does not permanently label a learner as weak. |
| FR-028 | P1 | Let learners inspect and correct their learning profile. | The learner can view, correct, reset, or opt out of profile-based adaptation. |

## 5. AI and model requirements

These requirements define the intelligence of the product. A generic chat completion that merely sounds helpful does not satisfy them.

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| AI-001 | P0 | Build a context-sensitive language-understanding pipeline. | Evaluation demonstrates that context changes interpretation when the same word is used with different meanings. |
| AI-002 | P0 | Ground lexical claims in the structured knowledge base or explicitly identified evidence. | The system distinguishes retrieved facts from model-generated explanation and does not invent source attribution. |
| AI-003 | P0 | Perform word-sense disambiguation with calibrated uncertainty. | The system can choose a sense, expose alternatives, or abstain on ambiguous test cases. |
| AI-004 | P0 | Recognize relevant multiword expressions. | Idioms and phrasal verbs in the evaluation set are not routinely interpreted as unrelated literal word sequences. |
| AI-005 | P0 | Generate explanations that are faithful to the selected sense and context. | Explanation claims are checked against the source sense and supplied text; unsupported reasoning is a failure. |
| AI-006 | P0 | Distinguish known facts, retrieved evidence, generated content, and uncertain inference. | The response representation and user-facing behavior make these categories distinguishable. |
| AI-007 | P0 | Support abstention and clarification. | On deliberately underspecified or out-of-coverage cases, the system avoids confident fabrication. |
| AI-008 | P1 | Infer a possible meaning of an unfamiliar word from context. | The system labels the result as an inference, explains clues, and gives a confidence/uncertainty indication appropriate to evidence. |
| AI-009 | P1 | Use morphological and syntactic signals. | Lemma, inflection, word class, and sentence structure contribute to interpretation where relevant. |
| AI-010 | P1 | Support multilingual explanation and translation without conflating translation with definition. | Persian equivalents are sense-specific; literal and idiomatic translations are distinguished. |
| AI-011 | P1 | Maintain conversational task context within a learning session. | Follow-up questions resolve references to the current word, sense, or exercise without confusing unrelated tasks. |
| AI-012 | P1 | Produce level-controlled language. | Vocabulary, sentence complexity, and explanation depth respond to the requested CEFR level. |
| AI-013 | P1 | Diagnose learner errors with evidence. | Feedback refers to the submitted answer and target rule, not speculative personality or ability labels. |
| AI-014 | P1 | Use learner history only within explicit privacy and adaptation rules. | Personalization can be inspected, corrected, disabled, and reset by the learner. |
| AI-015 | P1 | Support retrieval-augmented generation (or an experimentally justified alternative). | The chosen method is evaluated against a no-retrieval baseline for factual grounding and failure modes. |
| AI-016 | P1 | Separate model updates from learner-state updates. | A learner interaction cannot silently alter model weights; any training pipeline is versioned, reviewed, and evaluated. |
| AI-017 | P1 | Detect conflicting evidence. | Conflicting lexical sources or contextual clues are surfaced or resolved through documented precedence rules, not hidden. |
| AI-018 | P2 | Support voice or pronunciation-related learning features if later approved. | Any speech feature has separate accuracy, consent, privacy, and accessibility acceptance criteria. |

### 5.1 AI system design constraints

The eventual implementation should evaluate a modular pipeline rather than assume one model can reliably perform every task:

1. **Input analysis:** language detection where needed, normalization, tokenization, sentence structure, and expression candidates.
2. **Lexical retrieval:** retrieve candidate lemmas, senses, inflections, and multiword expressions from licensed data.
3. **Context interpretation:** use surrounding syntax and semantics to rank candidate senses.
4. **Grounded response planning:** decide whether evidence supports a direct answer, alternatives, a clarification question, or abstention.
5. **Teaching generation:** explain the selected interpretation at the requested learner level.
6. **Validation:** check that generated claims align with retrieved evidence and output constraints.
7. **Learner-state update:** record only permitted, validated learning events, separately from model training.

A neural model may contribute to several stages, but the architecture must preserve evidence, provenance, uncertainty, and testability across the whole pipeline.

### 5.2 Learning is not the same as model training

The product must use precise language about learning:

- **Session context:** information used to answer within the current conversation or task.
- **Learner profile:** validated information about the learner's preferences, goals, and observed performance.
- **Knowledge-base update:** a reviewed change to lexical or instructional data.
- **Model training/fine-tuning:** a separately managed process that changes model parameters, with dataset governance, versioning, evaluation, and rollback.

A learner correcting an answer or asking a question must not be described as having directly retrained the neural model.

## 6. Data requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| DATA-001 | P0 | Use a normalized data model for entries, senses, forms, expressions, and relations. | Records have stable identifiers and explicit relationships; meanings are not stored as an unstructured paragraph only. |
| DATA-002 | P0 | Store provenance for externally sourced lexical facts. | Each imported fact can be traced to a source/version or marked as independently authored/generated. |
| DATA-003 | P0 | Track license and permitted use for every external dataset. | No dataset is ingested into production without a documented license review. |
| DATA-004 | P0 | Preserve distinctions between sourced, human-reviewed, and AI-generated content. | Content type and review state are machine-readable. |
| DATA-005 | P1 | Support versioning and correction history. | Material changes can be traced and, where feasible, reverted. |
| DATA-006 | P1 | Validate imported data for duplicates, malformed records, and broken relations. | Ingestion reports validation failures and does not silently accept invalid records. |
| DATA-007 | P1 | Allow coverage to grow incrementally. | New vocabulary batches can be added without corrupting existing entries or identifiers. |
| DATA-008 | P1 | Design for a long-term target of 50,000+ useful lexical entries. | The data architecture can scale toward the target; this is not a claim that the target dataset currently exists. |

## 7. Non-functional, privacy, and security requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| NFR-001 | P0 | Provide predictable, documented API and data contracts. | Interfaces have schemas, validation, and versioning rules. |
| NFR-002 | P0 | Handle failures without fabricating successful results. | Missing model/data services produce clear recoverable errors or safe fallbacks. |
| NFR-003 | P1 | Keep search and common learning interactions responsive. | Performance targets are defined after baseline measurement and tested under representative load. |
| NFR-004 | P1 | Support accessibility and responsive layouts. | Core tasks are usable on supported screen sizes and with keyboard navigation. |
| NFR-005 | P1 | Log operational errors without unnecessarily logging sensitive learner content. | Logs follow documented minimization and redaction rules. |
| PRIV-001 | P0 | Collect only data necessary for the learning purpose. | Every collected field has a documented purpose and retention rule. |
| PRIV-002 | P0 | Protect credentials, API keys, and private learner records. | Secrets are not committed to source control; access is least-privilege and sensitive data is protected in transit and at rest where stored. |
| PRIV-003 | P0 | Provide understandable controls for learner data. | Users can inspect and request correction/deletion of stored learner data according to the product's retention policy. |
| PRIV-004 | P1 | Obtain appropriate consent before optional data uses, including speech or model-improvement datasets. | Optional collection/use is off until consent and policy requirements are satisfied. |
| PRIV-005 | P1 | Define retention, backup, and deletion behavior. | Policies and operational procedures are documented and testable. |

## 8. Evaluation and quality requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| EVAL-001 | P0 | Maintain a versioned gold evaluation set. | Cases have stable IDs, expected outcomes, rationale, and provenance. |
| EVAL-002 | P0 | Test sense selection across multiple contexts. | The same ambiguous headword appears in distinct contexts with different expected senses. |
| EVAL-003 | P0 | Test uncertainty and abstention. | Underspecified, conflicting, and out-of-coverage cases are included. |
| EVAL-004 | P0 | Test grounding and factual consistency. | Unsupported claims and false source attribution are detectable failures. |
| EVAL-005 | P1 | Test CEFR-level appropriateness. | Explanations are reviewed for language complexity and correctness at target levels. |
| EVAL-006 | P1 | Test learner feedback quality. | Feedback is correct, actionable, and tied to the learner's actual answer. |
| EVAL-007 | P1 | Run regression tests after data, prompt, model, or retrieval changes. | A versioned report records changes, regressions, and release decision. |
| EVAL-008 | P1 | Evaluate latency, cost, and reliability alongside quality. | Quality is not improved by an unexamined degradation in operational viability. |
| EVAL-009 | P1 | Include human review for high-impact evaluation categories. | Sampling and reviewer disagreement are documented. |
| EVAL-010 | P1 | Define release gates before production release. | Release thresholds are based on measured baselines and approved risk tolerance, not guessed percentages. |

## 9. Initial acceptance-test catalogue

These tests define required behaviors, not current product performance. Expected outcomes should be reviewed by qualified language reviewers before being promoted into a gold set.

| Test ID | Requirements | Input / scenario | Expected behavior |
|---|---|---|---|
| T-001 | FR-001, FR-004 | Search `bank`. | Return separate relevant noun senses, including financial institution and river edge, rather than one merged definition. |
| T-002 | FR-013, FR-014, AI-003 | Interpret `bank` in “She deposited the money at the bank.” | Select the financial sense and identify the deposit/money clues. |
| T-003 | FR-013, FR-014, AI-003 | Interpret `bank` in “They sat on the bank of the river.” | Select the river-edge sense and identify the river clue. |
| T-004 | FR-002 | Search `went`. | Resolve to the correct lemma `go` and identify the queried form as an irregular past form. |
| T-005 | FR-005 | Compare noun and verb uses of `record`. | Keep grammatical roles and relevant pronunciation/usage distinctions separate where data supports them. |
| T-006 | FR-016, AI-004 | Interpret “I gave up smoking.” | Recognize `give up` as a phrasal verb meaning quit/stop, not a literal transfer of an object upward. |
| T-007 | FR-016, AI-004 | Interpret “The test was a piece of cake.” | Explain the idiomatic meaning as something easy and distinguish it from literal cake. |
| T-008 | FR-018, AI-007 | User asks “What does `bat` mean?” with no context. | Present the major plausible senses or ask for context; do not pretend one sense is certain. |
| T-009 | AI-017, EVAL-003 | Context contains insufficient clues to distinguish two senses. | State uncertainty and request a useful clarification or show alternatives. |
| T-010 | AI-008, AI-006 | Learner asks about an unfamiliar word in a sentence with strong clues. | Offer a contextual hypothesis, explain clues, and label it as an inference rather than a verified dictionary entry. |
| T-011 | FR-009, DATA-001 | Request Persian equivalents for a polysemous word. | Provide sense-specific equivalents and avoid one translation for every use. |
| T-012 | FR-006, DATA-004 | Request pronunciation for a word with accent variation. | Label supported variants; if no reliable data exists, say it is unavailable. |
| T-013 | FR-020, AI-012 | Ask for the same grammar explanation at A2 and C1. | Preserve correctness while changing vocabulary, detail, and complexity appropriately. |
| T-014 | FR-021 | Ask for an English explanation with Persian support. | Present the English explanation and Persian clarification distinctly. |
| T-015 | FR-022 | Ask about present perfect continuous. | Explain form and use with correct examples and contrast where appropriate. |
| T-016 | FR-023, EVAL-006 | Generate a multiple-choice exercise on a specified target. | Exactly one intended correct answer unless the item explicitly allows multiple answers; provide a defensible explanation. |
| T-017 | FR-024, AI-013 | Learner chooses a distractor based on a common tense misconception. | Explain the relevant misconception without making unsupported claims about general ability. |
| T-018 | FR-026, FR-028 | Learner reviews a progress record. | Show observed attempts separately from estimated mastery and allow correction/reset. |
| T-019 | AI-016 | Learner corrects a model answer. | Record the correction according to policy; do not claim neural weights were updated. |
| T-020 | AI-002, AI-005 | Retrieved definition conflicts with a generated explanation. | Prefer the verified lexical evidence, revise the explanation, or abstain; do not conceal the conflict. |
| T-021 | DATA-002, DATA-003 | Attempt to ingest a record with no known source/license. | Reject or quarantine it pending review; do not silently mark it licensed. |
| T-022 | DATA-004 | Display a generated example sentence. | Identify it as generated rather than falsely attributing it to a dictionary source. |
| T-023 | AI-011 | Follow-up: “Give me another example” after a word explanation. | Use the active word/sense from the current task, not an unrelated prior topic. |
| T-024 | AI-006, AI-007 | Ask for a rare fact outside available lexical coverage. | Communicate the limitation and avoid inventing a citation or unsupported etymology. |
| T-025 | PRIV-003 | Learner requests deletion/reset of learner history. | Follow the documented deletion workflow and report only what was actually deleted. |
| T-026 | PRIV-002 | Inspect repository and build artifacts for committed secrets. | No live credentials or private keys are present; findings are recorded and remediated. |
| T-027 | EVAL-007 | Change retrieval ranking or model version. | Run the relevant regression set and compare against the prior version before release. |
| T-028 | FR-003 | Search a misspelling close to a valid headword. | Offer a clearly labeled suggestion without presenting it as an exact match. |
| T-029 | FR-010, AI-004 | Search an expression such as `look forward to`. | Treat the complete expression as a lexical unit and explain the following gerund pattern where appropriate. |
| T-030 | FR-017 | Interpret a pronoun or repeated term whose clue appears in an earlier sentence. | Use only relevant passage context and explain the link without inventing missing context. |

## 10. Traceability and coverage

The requirement IDs in sections 4–8 are the stable references for future implementation issues and pull requests. The initial tests T-001–T-030 provide a starting test catalogue; they are not sufficient by themselves for release.

Before a feature is considered complete:
- every P0 requirement must map to at least one test;
- every AI behavior must be tested on both ordinary and failure/uncertainty cases;
- test data must have a documented source or reviewer;
- test results must identify the model, prompt/configuration, lexical-data version, and evaluation-set version where applicable;
- regressions must be resolved or explicitly accepted with a documented rationale.

A traceability expansion and automated coverage report are future implementation work; this stage establishes the IDs and rules, not the tooling.

## 11. Quality gates and deferred decisions

The following decisions must not be guessed at this stage:

- which neural model or model family is best;
- whether a hosted model, self-hosted model, or hybrid deployment is viable;
- the final lexical database schema and storage engine;
- numeric accuracy, latency, and cost thresholds;
- which external dictionaries or corpora can legally be used;
- the final supported languages and speech features;
- the production hosting and scaling design.

These decisions require dedicated research, prototypes, licensing review, measurements, and architecture decision records in later stages.

## 12. Stage 002 completion checklist

- [x] Define the product explicitly as an AI-first English learning dictionary.
- [x] Separate dictionary, contextual AI, teaching, learner adaptation, and evaluation requirements.
- [x] Assign stable requirement IDs, priorities, and verifiable acceptance conditions.
- [x] Define data provenance, licensing, privacy, and security requirements.
- [x] Define the difference between learner-state updates and neural model training.
- [x] Create initial acceptance scenarios for contextual meaning, ambiguity, idioms, grammar, learner feedback, and data integrity.
- [x] Commit this catalogue to `main`.
- [x] Fetch the committed file and verify key sections and requirement/test IDs.
- [x] Update the master stage ledger only after verification.

**Stage 002 status:** COMPLETE — committed to `main`, fetched back, and all catalogue validation checks passed.  
**Verified completed stages:** 2 / 1,000.
