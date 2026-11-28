# Expanded Language, Model-Lifecycle, and AI-Interoperability Requirements

**Stage:** 009 — expanded product requirements  
**Status:** Stage 009 complete only after repository read-back and structural checks  
**Date:** 2026-11-28  
**Parent documents:** `PROJECT_MASTER.md`, `docs/requirements/REQUIREMENTS_AND_ACCEPTANCE_TESTS.md`, `docs/roadmap/2000_STAGE_PRODUCT_ALIGNMENT.md`, `docs/architecture/SYSTEM_ARCHITECTURE.md`, `docs/security/SECURITY_AND_PRIVACY_ARCHITECTURE.md`

---

## 1. Purpose

The original requirements catalogue established the first English-learning dictionary and contextual interpretation requirements. It did not fully specify the broader product objective: a language-knowledge engine with linguistic and conceptual representation, multilingual alignment, a controlled neural-model lifecycle, and permissioned knowledge exchange with external AI systems.

This document is an **additive requirements extension**. It preserves all existing requirement IDs and acceptance tests. It does not imply that any capability below is already implemented, that a model has been trained, or that another AI has consumed the project's knowledge.

## 2. Requirement conventions

- IDs in this document use the prefixes `LNG`, `CON`, `MOD`, `XAI`, `GOV`, and `XEV`; they do not replace existing `FR`, `AI`, `DATA`, `PRIV`, `NFR`, or `EVAL` IDs.
- P0 is a foundational requirement; P1 is important for a complete product; P2 is an optional/later capability.
- Every requirement must be verifiable by a test, an auditable review, or both.
- Support is always scoped by language, variety, domain, register, task, and evidence coverage. "Multilingual" must never be treated as a binary claim.
- Quality thresholds remain unset until representative baselines and evaluation protocols exist.

## 3. Language and linguistic representation requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| LNG-001 | P0 | Every linguistic record must identify its language using a stable language tag and, where relevant, a more specific variety or script tag. | Validation rejects missing or malformed language identifiers; unspecified varieties remain explicitly unknown rather than guessed. |
| LNG-002 | P0 | The system must distinguish lexical entries, senses, multiword expressions, grammatical forms, and contextual occurrences. | A single spelling can map to multiple senses and forms without collapsing their identities. |
| LNG-003 | P0 | Cross-lingual equivalents must link sense-to-sense, not merely word-to-word. | Polysemous source words can map to different target-language equivalents by sense; unsupported equivalence is omitted or marked uncertain. |
| LNG-004 | P1 | Linguistic records should represent morphology, grammatical features, syntactic function, and relevant construction patterns as typed data. | A validator can distinguish lemma, inflected form, derivation, part of speech, and construction role. |
| LNG-005 | P1 | The system should represent register, dialect/variety, domain, time period, and usage constraints when evidence supports them. | Labels are scoped to the relevant sense/construction and retain provenance; unsupported labels are not fabricated. |
| LNG-006 | P1 | The system should support transliteration and script variants where useful for a language pair. | Search can preserve the original form and label normalized/transliterated matches separately from exact matches. |
| LNG-007 | P1 | The system should represent pronunciation and phonological features independently from spelling. | Pronunciation variants carry language/variety labels and provenance; missing data is not synthesized as fact. |
| LNG-008 | P1 | The system should represent grammatical constructions and multiword patterns as first-class language objects. | Construction records have stable IDs, typed components/constraints, and example/test links. |
| LNG-009 | P1 | Language support must be declared through a coverage profile rather than a single supported/unsupported flag. | Each release reports supported tasks, varieties, scripts, domains, and known limitations per language. |
| LNG-010 | P2 | The system may support dialectal, historical, technical, and low-resource language varieties through separately governed coverage tracks. | Each track has its own data-rights review, evidence policy, and evaluation report. |

## 4. Concept and knowledge representation requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| CON-001 | P0 | Concepts must have stable identifiers distinct from words and translations. | Different language labels can point to one concept without treating the labels as identical strings. |
| CON-002 | P0 | Concept relations must be typed and directionally defined where direction matters. | Relation records specify relation type, endpoints, directionality, and validation rules. |
| CON-003 | P0 | Knowledge assertions must retain evidence, provenance, source version, and review status. | An assertion without required evidence/provenance is rejected or quarantined according to policy. |
| CON-004 | P1 | The system should distinguish synonymy, near-synonymy, antonymy, hypernymy, hyponymy, part-whole, cause-effect, and associative relations. | Relation types are not collapsed into an unqualified generic "related" edge. |
| CON-005 | P1 | Conceptual and semantic relations must support language-specific and culturally/contextually bounded qualifications. | A relation can be marked partial, domain-specific, disputed, or variety-specific without being presented as universal. |
| CON-006 | P1 | Conflicting assertions from different sources or reviewers must be preserved for adjudication. | The system records conflict state and resolution rationale instead of silently overwriting one assertion. |
| CON-007 | P1 | Generated hypotheses and model-inferred relations must be stored separately from canonical reviewed knowledge. | API and export responses identify inferred content and never present it as reviewed fact. |

## 5. Neural model lifecycle requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| MOD-001 | P0 | Every model used in a product workflow must have a versioned model record. | A response/evaluation can identify model family, immutable version or revision, configuration, and deployment identifier where available. |
| MOD-002 | P0 | Training, fine-tuning, inference, learner-profile updates, and knowledge-base edits must be separate operations. | No user interaction or learner-state write can silently trigger parameter updates. |
| MOD-003 | P0 | Every training dataset must have a manifest covering source, license, permitted purpose, collection time, transformations, filtering, and exclusions. | Training is blocked when required provenance or rights review is missing. |
| MOD-004 | P0 | Training and evaluation data must be separated to prevent leakage. | Dataset lineage checks detect prohibited overlap or document an approved exception before evaluation. |
| MOD-005 | P0 | Model releases must be evaluated against a versioned baseline and task-specific acceptance gates. | A release record contains comparable results, failure analysis, and an explicit pass/fail/waiver decision. |
| MOD-006 | P1 | Model training and adaptation runs should be reproducible to the extent supported by the infrastructure. | Run manifests record code, data, tokenizer, model initialization, hyperparameters, seeds where applicable, hardware/runtime, and artifacts. |
| MOD-007 | P1 | Model changes must support rollback to a previously approved version. | A documented rollback test restores the prior approved model/configuration without changing canonical data. |
| MOD-008 | P1 | Model evaluation must separately measure task quality, calibration/abstention, robustness, latency, resource use, and cost. | Reports expose metric definitions and do not compress unrelated dimensions into one unexplained score. |
| MOD-009 | P1 | Model outputs must remain bounded by evidence, schemas, policy, and tool authorization. | Invalid, unsupported, or unauthorized outputs are rejected, repaired safely, or abstained from before reaching clients. |
| MOD-010 | P1 | Model training data must exclude private learner data by default. | Automated dataset-policy checks reject learner records unless a separate valid authorization, consent, minimization, and review path is documented. |
| MOD-011 | P1 | Model cards or equivalent records should describe intended use, limitations, evaluation scope, and known risks. | Every candidate production model has a reviewable model record before release. |
| MOD-012 | P2 | Distillation, transfer learning, or recipient-specific adaptation may be supported only as separate, permissioned, evaluated workflows. | Each workflow has its own data-rights check, compatibility review, evaluation, and rollback/retirement plan. |

## 6. AI-to-AI knowledge interoperability requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| XAI-001 | P0 | External knowledge exchange must use documented, versioned schemas and interfaces. | A recipient can validate a package or API payload against a published schema version. |
| XAI-002 | P0 | Every exported knowledge item must retain stable identifiers, language tags, provenance, license/usage terms, and review status where applicable. | Export validation rejects records missing mandatory metadata or marks them explicitly incomplete under a documented policy. |
| XAI-003 | P0 | Export packages must exclude learner profiles, private conversation content, credentials, and other personal data by default. | Automated privacy checks detect and block prohibited fields before package creation. |
| XAI-004 | P0 | Export must enforce authorization, license restrictions, and recipient-specific permissions. | Unauthorized or license-incompatible export requests are denied and auditable. |
| XAI-005 | P0 | Knowledge packages must have integrity protection and an authenticated publisher identity. | A recipient can verify package integrity and publisher authenticity using documented mechanisms. |
| XAI-006 | P1 | Packages should include a manifest with schema version, package version, creation time, source dataset/model versions, content counts, and checksums. | Manifest values match package contents and are verified during import. |
| XAI-007 | P1 | Importers must validate schema compatibility, provenance, license, integrity, and duplicate/conflict behavior before accepting records. | Invalid packages are rejected or quarantined with machine-readable reasons; no partial silent acceptance occurs. |
| XAI-008 | P1 | The system should provide adapters for recipient formats only when mappings preserve sense distinctions, evidence, and uncertainty. | Adapter tests demonstrate round-trip preservation or explicitly document lossy fields. |
| XAI-009 | P1 | The system must distinguish retrieval/API consumption, structured knowledge import, adapter use, and actual model-weight training. | User-facing and audit records name the mechanism actually performed; no knowledge transfer is described as model training without evidence. |
| XAI-010 | P1 | Recipient-side acceptance must be tested before claiming successful interoperability. | A test recipient validates, imports/queries, and correctly interprets a controlled package with a recorded result. |
| XAI-011 | P1 | External-AI access must be revocable and auditable. | Revocation prevents subsequent authorized access according to documented cache/token expiry behavior and produces an audit event. |
| XAI-012 | P2 | Incremental package updates and compatibility migration may be supported. | Update packages identify additions, changes, and removals and can be applied without corrupting previously accepted records. |

## 7. Governance, privacy, and evidence requirements

| ID | Priority | Requirement | Acceptance condition |
|---|---|---|---|
| GOV-001 | P0 | Every corpus, annotation set, model artifact, and export package must have a traceable owner and permitted-use record. | Release checks fail when ownership or usage rights are unresolved. |
| GOV-002 | P0 | Data minimization and learner-data exclusion rules must apply to training, analytics, exports, and recipient integrations. | Data-flow tests confirm prohibited learner fields are absent by default. |
| GOV-003 | P1 | Human review and automated validation must be distinguished in record metadata. | A generated or machine-checked record is never labeled human-reviewed without a recorded reviewer action. |
| GOV-004 | P1 | Coverage and quality claims must state the evaluated scope and dataset/version. | Public claims link to a reproducible report and do not generalize beyond measured coverage. |
| GOV-005 | P1 | Knowledge exchange must preserve attribution and downstream license obligations. | Export/import tests retain required attribution and usage metadata. |

## 8. Expanded acceptance scenarios

These scenarios extend, and do not replace, T-001 through T-030 in the original catalogue. They are specifications for future executable tests; they are not evidence of current model or product performance.

| Test ID | Requirements | Scenario | Expected behavior |
|---|---|---|---|
| X-001 | LNG-001, LNG-009 | Submit a record without a valid language tag. | Reject or quarantine it; do not infer a language silently. |
| X-002 | LNG-003, CON-001 | Map a polysemous English word to Persian equivalents. | Link equivalents to the correct sense/concept and preserve different translations across senses. |
| X-003 | LNG-004, LNG-008 | Represent an inflected form in a grammatical construction. | Preserve lemma, surface form, grammatical features, and construction identity separately. |
| X-004 | LNG-005, LNG-010 | Import a dialect-specific usage label without supporting evidence. | Reject or mark it unverified; do not generalize it to all varieties. |
| X-005 | CON-002, CON-004 | Create a relation with an unknown relation type or invalid direction. | Schema validation rejects the relation. |
| X-006 | CON-003, CON-006 | Two sources make conflicting claims about one concept relation. | Preserve provenance and conflict status and require a documented resolution path. |
| X-007 | CON-007, MOD-009 | Model proposes a new semantic relation. | Store it as an unreviewed inference, not canonical knowledge. |
| X-008 | MOD-002 | Learner corrects an explanation. | Record permitted feedback; do not update model weights. |
| X-009 | MOD-003, GOV-001 | Training manifest lacks license or source metadata. | Block the training run pending review. |
| X-010 | MOD-004 | Evaluation examples overlap with training data. | Detect and block or document a reviewed exception before reporting results. |
| X-011 | MOD-005, MOD-008 | Candidate model improves one metric but regresses calibration or cost. | Report dimensions separately and apply the predeclared release gate. |
| X-012 | MOD-007 | A newly deployed model fails its health/evaluation gate. | Restore the prior approved version and preserve the incident record. |
| X-013 | MOD-010, GOV-002 | A training dataset includes private learner history. | Reject the data by default unless a separately approved lawful/consented path exists. |
| X-014 | XAI-001, XAI-006 | Recipient receives a package with an unsupported schema version. | Reject it with a typed compatibility error. |
| X-015 | XAI-002, XAI-005 | Package is altered after signing. | Integrity verification fails; recipient must not import it. |
| X-016 | XAI-003, XAI-004 | Export request includes learner profile fields or lacks permission. | Block export and emit an auditable denial without leaking protected data. |
| X-017 | XAI-007, XAI-008 | Recipient imports a package with duplicate IDs and a lossy adapter mapping. | Quarantine conflicts and disclose lossy mappings; never silently overwrite. |
| X-018 | XAI-009 | An AI retrieves knowledge through an API but does not train its weights. | Report API/retrieval consumption only, not model training. |
| X-019 | XAI-010, XAI-011 | Recipient passes import validation, then access is revoked. | Record the successful test and enforce revocation for future access according to policy. |
| X-020 | GOV-004, GOV-005 | Public product claim says "supports multiple languages". | Claim must specify languages, tasks, coverage, evaluation versions, and attribution obligations. |

## 9. Traceability and implementation sequencing

- The original catalogue remains authoritative for its existing IDs and T-001–T-030.
- This extension is authoritative for the new IDs and X-001–X-020.
- Future stages must link implementation issues, schemas, tests, and evaluation reports to these IDs.
- Language/concept ontology and coverage profiles must be designed before bulk multilingual ingestion.
- Data-rights and provenance gates must be in place before corpus acquisition or training.
- Model registry/training pipeline design must precede any claim of reproducible model training.
- Knowledge-package schema and permission model must precede external-AI export/import implementation.
- Recipient-side tests must precede any public claim that another AI has successfully received or learned the knowledge.
- Existing Stage 008 security controls apply to all these workflows; this document does not weaken or replace them.

## 10. Stage 009 acceptance checklist

- [ ] Preserve all original requirement and test IDs.
- [ ] Define language, variety, script, morphology, construction, and coverage requirements.
- [ ] Define concept identity, typed semantic relations, evidence, and conflict handling.
- [ ] Define model versioning, data lineage, training/evaluation separation, release, and rollback requirements.
- [ ] Define AI-to-AI package schemas, provenance, permissions, integrity, privacy, adapters, and recipient acceptance.
- [ ] Add expanded test scenarios with stable IDs and expected outcomes.
- [ ] Verify all new IDs are unique and all test requirement references resolve.
- [ ] Verify no requirement implies that a runtime, trained model, multilingual corpus, or recipient integration already exists.
- [ ] Link this extension from the master charter and README.
- [ ] Fetch committed artifacts back from GitHub and verify the final ledger.

**Scope limitation:** This stage expands and formalizes requirements only. It does not implement an ontology, database migration, corpus, model registry, training pipeline, package exporter/importer, external-AI adapter, or executable test runner.
