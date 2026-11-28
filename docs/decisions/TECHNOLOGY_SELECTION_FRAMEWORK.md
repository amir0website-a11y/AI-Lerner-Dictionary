# Technology Selection Criteria and Decision Framework

**Stage:** 005 — Technology selection criteria and decision framework  
**Status:** Stage 005 complete — decision criteria and machine-readable rubric committed and read-back verified  
**Date:** 2026-11-28  
**Parent documents:** `PROJECT_MASTER.md`, requirements catalogue, system architecture, repository baseline audit

---

## 1. Purpose and non-goals

This document defines how the project will choose its implementation technologies. It does **not** select a production stack, vendor, model, database, or hosting provider. No candidate has been benchmarked in this stage.

The purpose is to prevent popularity-driven choices and ensure that each decision is traceable to product requirements, architecture boundaries, operational constraints, and reproducible evidence.

## 2. Decision principles

1. **Requirements first:** every candidate must satisfy the product's functional and non-functional requirements.
2. **Evidence over reputation:** claims about speed, accuracy, cost, or reliability require measurements or verifiable documentation.
3. **AI is a first-class workload:** the stack must support model inference, retrieval, structured outputs, evaluation, and graceful abstention.
4. **Facts remain auditable:** canonical lexical data, generated inference, learner state, and evaluation records must remain distinguishable.
5. **Privacy and data rights are gates:** a candidate that cannot meet data handling, retention, access control, or licensing obligations is rejected regardless of its weighted score.
6. **Portable boundaries:** isolate provider-specific code behind interfaces where practical; avoid unnecessary vendor lock-in.
7. **Operational simplicity:** prefer the simplest architecture that meets measured needs. Do not introduce microservices, queues, vector databases, or orchestration frameworks without a demonstrated requirement.
8. **Reproducibility:** record candidate versions, configuration, dataset versions, test commands, and results.
9. **Lifecycle cost:** assess development, hosting, inference, storage, observability, migration, and maintenance—not only initial setup.
10. **No false completion:** a planned integration is not implemented until code, tests, and read-back evidence exist.

## 3. Weighted evaluation rubric

Each candidate is scored from 1 (poor) to 5 (excellent) for each applicable criterion. Weighted score is calculated as:

`weighted_total = sum(weight × score / 5)`

The maximum is 100 points. A score is not valid unless supported by a cited test, reproducible measurement, or documented evidence. Unknown evidence is marked **UNSCORED**, not guessed.

| Criterion | Weight | What must be evaluated |
|---|---:|---|
| Product and requirements fit | 20 | Supports lexical workflows, contextual understanding, teaching, CEFR adaptation, and required interfaces |
| AI and model interoperability | 15 | Model/runtime compatibility, structured outputs, tool integration, batching, streaming where useful, evaluation hooks, fallback and abstention |
| Data integrity and query capability | 12 | Relational integrity, sense-level modeling, provenance, migrations, search, versioning, and appropriate retrieval |
| Privacy and security | 12 | Authentication, authorization, secrets, encryption, retention controls, data residency options, auditability, and safe failure |
| Performance and reliability | 10 | Measured latency, throughput, concurrency, availability characteristics, failure recovery, and resource use |
| Maintainability and testability | 8 | Clear module boundaries, type/schema support, local development, test tooling, debugging, and upgrade path |
| Total lifecycle cost | 8 | Realistic usage-based cost estimates including inference, storage, bandwidth, monitoring, backups, and engineering effort |
| Deployment and portability | 7 | Reproducible builds, deployment options, scaling path, backups, restore, migration, and exit strategy |
| Ecosystem and documentation | 5 | Quality of official documentation, community health, release cadence, support, and compatibility |
| Accessibility and internationalization | 3 | Persian/English text handling, RTL support where relevant, Unicode, keyboard and assistive-technology support |
| **Total** | **100** | |

### Score interpretation

- **5:** excellent fit, demonstrated by direct evidence.
- **4:** strong fit, with limited and understood trade-offs.
- **3:** acceptable fit, but material compromises exist.
- **2:** weak fit; significant workarounds or risks.
- **1:** unsuitable for the stated workload.
- **UNSCORED:** evidence has not been collected; do not include as a numeric score.

## 4. Mandatory rejection gates

A candidate must be rejected or held for remediation if any mandatory gate fails:

- The proposed use violates the provider's terms, applicable law, or data-source license.
- Required privacy, retention, deletion, or access-control guarantees cannot be met.
- Secrets cannot be managed without exposing them in source control or client code.
- The design cannot separate canonical lexical facts from generated model output.
- The system cannot record model, prompt/configuration, dataset, and evaluation versions needed to reproduce material outputs.
- The solution cannot provide a safe failure or abstention path for ambiguous or unsupported requests.
- Data export, backup, and recovery requirements cannot be met.
- The candidate requires collecting or retaining learner information beyond what the feature needs.

A high weighted score never overrides a failed mandatory gate.

## 5. Decisions to evaluate separately

Do not treat the entire technology stack as one indivisible choice. Evaluate these decisions independently, then verify compatibility:

1. **Application client:** web framework, rendering model, routing, state management, accessibility, RTL, and mobile responsiveness.
2. **Application/API runtime:** language, API framework, schema validation, asynchronous workloads, and test ecosystem.
3. **Primary data store:** relational model, migrations, transactions, backups, access policies, and JSON support.
4. **Lexical search:** exact lookup, normalization, morphology, full-text search, and later semantic retrieval if justified.
5. **Vector retrieval:** only if a measured use case demonstrates benefit over simpler search; evaluate embedding quality, indexing, filtering, and update behavior.
6. **Model inference:** hosted API versus self-hosted/open-weight runtime; evaluate contextual accuracy, latency, privacy, cost, rate limits, and structured response reliability.
7. **Background processing:** only if ingestion, evaluation, or scheduled jobs require it; compare a simple job runner before adopting a queue.
8. **Hosting and operations:** deployment, secrets, observability, backups, restore, scaling, and incident response.
9. **Testing and CI:** deterministic unit tests, schema/contract tests, integration tests, browser tests where relevant, and later model evaluation gates.

## 6. Candidate evidence protocol

For each decision area:

1. Write a short decision brief with requirements and constraints.
2. Select at least two plausible candidates where practical; include a no-new-dependency option when relevant.
3. Record exact product/runtime versions and the date of review.
4. Create representative tests before measuring candidates.
5. Use the same dataset, prompts/configuration, hardware or service tier, concurrency, and measurement method for comparable runs.
6. Measure task quality separately from latency and cost. For AI tasks, include correctness, calibration, abstention, robustness, and educational usefulness.
7. Record raw results, sample sizes, failures, and uncertainty. Do not hide weak results behind averages.
8. Apply mandatory rejection gates, then calculate weighted scores for candidates with sufficient evidence.
9. Document trade-offs, migration cost, reversibility, and the reason for the decision.
10. Revisit the decision when requirements or measured workload materially change.

## 7. AI-specific evaluation requirements

The model/runtime decision must not rely on generic chatbot benchmarks alone. The later evaluation set must include:

- Contextual word-sense disambiguation, including closely related senses.
- Multiword expressions, idioms, and phrasal verbs.
- English input with Persian explanations and translation equivalents.
- Grammar explanations across learner levels.
- Ambiguous or underspecified input where requesting context is better than guessing.
- Unsupported/out-of-coverage input where abstention is correct.
- Evidence consistency: generated claims must agree with retrieved lexical evidence.
- Robustness to spelling errors, inflections, punctuation, and longer passages.
- Learner-level appropriateness and educational usefulness.
- Privacy, retention, and provider data-use behavior.

Model quality, inference cost, latency, and privacy must be reported as separate dimensions. A cheaper or faster model is not automatically better if it materially reduces correctness.

## 8. Initial decision register

| Decision ID | Area | Status | Next evidence needed |
|---|---|---|---|
| TECH-001 | Client framework | OPEN | Requirements mapping, accessibility/RTL prototype, build and test comparison |
| TECH-002 | API/backend runtime | OPEN | Structured API prototype, schema validation, async and test comparison |
| TECH-003 | Primary database | OPEN | Sense-level schema prototype, migrations, constraints, search and backup review |
| TECH-004 | Lexical search | OPEN | Exact/full-text normalization benchmark using representative English forms |
| TECH-005 | Vector retrieval | DEFERRED | Demonstrated retrieval gap that lexical/full-text search cannot adequately solve |
| TECH-006 | Model inference provider/runtime | OPEN | Task-specific gold set, privacy/terms review, accuracy, calibration, latency and cost |
| TECH-007 | Background jobs | DEFERRED | Demonstrated asynchronous workload and failure/retry requirements |
| TECH-008 | Hosting/operations | OPEN | Deployment, secrets, data location, backups, restore and cost comparison |
| TECH-009 | CI and test tooling | OPEN | Clean-checkout reproducibility and test-runner comparison |

No candidate is selected in this register. OPEN means evidence collection and decision are pending; DEFERRED means do not add the component until its trigger is demonstrated.

## 9. Stage 005 acceptance criteria

- [x] Define weighted, explicit technology-selection criteria totaling 100.
- [x] Define a transparent 1–5 score scale and UNSCORED state.
- [x] Define mandatory rejection gates that override weighted scores.
- [x] Separate client, backend, data, search, inference, jobs, hosting, and CI decisions.
- [x] Define a reproducible candidate-evidence protocol.
- [x] Include AI-specific evaluation dimensions aligned with the product's intended capabilities.
- [x] Create a machine-readable decision rubric and open decision register.
- [x] Explicitly avoid claiming a benchmark or production technology selection occurred.
- [x] Commit artifacts and fetch them back from GitHub.
- [x] Verify JSON validity, weight totals, required gates, and consistency with the human-readable rubric.
- [x] Update the master ledger only after all checks pass.

**Stage 005 result:** COMPLETE — technology decision framework documented and structurally verified.

**Scope limitation:** No candidate technologies, models, databases, or providers were benchmarked or selected in this stage. The next stage must gather evidence for a bounded technology decision rather than treating this rubric as a selection result.


## 10. Final verification record

The committed decision framework, JSON rubric, and README links were fetched back from GitHub. The JSON parsed successfully. Automated structural checks confirmed that the criterion weights total exactly 100 in both representations, the score range is 1–5, all nine decision areas have unique IDs and remain OPEN or DEFERRED, the mandatory gates and AI-specific evaluation dimensions are present, and no candidate selection or benchmark is claimed.

- [x] Markdown framework fetched back.
- [x] JSON rubric fetched back and parsed.
- [x] Weighted criteria total exactly 100 in Markdown and JSON.
- [x] Decision IDs are unique and all statuses remain OPEN or DEFERRED.
- [x] Mandatory rejection gates and AI evaluation dimensions are present.
- [x] README links point to both committed decision artifacts.
- [x] Master ledger left unchanged until these checks passed.

**Final structural verification:** PASS.
