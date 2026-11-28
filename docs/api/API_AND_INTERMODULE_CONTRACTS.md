# API and Inter-Module Contract Specification

**Stage:** 007 — API and inter-module contract design  
**Status:** Stage 007 complete — vendor-neutral API contract and machine-readable OpenAPI specification committed and read-back verified  
**Date:** 2026-11-28  
**Parent documents:** project charter, requirements catalogue, system architecture, logical lexical data model, technology selection framework

---

## 1. Purpose and scope

This stage defines stable boundaries between client applications, the API/identity layer, application orchestrator, lexical knowledge service, language-understanding engine, model gateway, evidence validator, and learner service.

It defines request/response shapes, versioning, error semantics, identity expectations, traceability, and internal service contracts. It does not implement a server, select a framework, choose a model provider, deploy endpoints, or claim runtime behavior.

The public HTTP API is a product boundary. Internal module contracts are logical interfaces and may be implemented as in-process calls in an initial modular monolith. Do not create microservices merely because interfaces are documented.

## 2. Contract principles

1. **Versioned and explicit:** public routes are under `/v1`; breaking changes require a new major API version or a documented migration.
2. **Stable identifiers:** use lexical entry/sense/expression IDs, never display strings as foreign keys.
3. **Evidence before prose:** contextual interpretation returns selected sense IDs and evidence references; explanatory prose cannot invent lexical IDs or sources.
4. **Uncertainty is typed:** `resolved`, `ambiguous`, `insufficient_context`, and `out_of_coverage` are valid business outcomes, not generic server errors.
5. **Errors are machine-readable:** clients branch on stable error codes, not localized message text.
6. **No provider leakage:** public contracts never expose provider secrets, raw internal prompts, hidden chain-of-thought, or provider-specific request formats.
7. **Data minimization:** context text is processed only for the requested task; logs should use request IDs and safe metadata rather than retaining raw learner text by default.
8. **Authorization is server-enforced:** the client cannot choose another learner's identity or grant itself a scope.
9. **Bounded requests:** define payload, token, result-count, and timeout limits in deploy-time configuration; do not silently truncate meaning-bearing context.
10. **No false completion:** asynchronous work, if introduced later, must return an explicit job state rather than a fabricated completed result.

## 3. Public API surface (initial contract)

| Method and route | Purpose | Access | Result |
|---|---|---|---|
| POST `/v1/lexical/search` | Search headwords, inflections, and expressions | Public/rate-limited | Ranked lexical candidates with match type |
| GET `/v1/lexical/entries/{entry_id}` | Retrieve a canonical entry and its senses | Public/rate-limited | Entry, senses, available evidence and provenance |
| POST `/v1/interpretations` | Interpret a queried word/expression in supplied context | Public/rate-limited; stricter quotas may apply | Sense decision, alternatives, evidence, uncertainty, teaching explanation |
| GET `/v1/health` | Minimal service liveness/readiness signal | Operational policy | Health state only; no infrastructure secrets |

Learner profile, history, exercise submission, export, and deletion endpoints are intentionally not defined here. They require a separate privacy and authorization-focused contract before implementation. No user identifier may be accepted as authority in a public request body.

## 4. Request contracts

### 4.1 Lexical search

Required:
- `query`: non-empty string, preserved as entered;
- `language_tag`: supported language tag, currently English lexical search is the initial product target.

Optional:
- `include_inflections`: whether to match known forms;
- `include_expressions`: whether to include multiword units;
- `limit`: bounded result count;
- `cursor`: opaque pagination token.

Each candidate includes:
- stable `entry_id` or `expression_id`;
- canonical display form;
- `match_type` such as exact, normalized, inflection, expression, or suggestion;
- optional matched surface form and morphological features;
- optional sense summaries and source/review status.

Suggestions must never be labeled as exact matches. A spelling correction is not an automatic substitution.

### 4.2 Entry retrieval

The path `entry_id` is an opaque stable identifier. Response includes only published content permitted for display. Each sense carries a stable `sense_id`, sense-specific definitions, translations, grammatical category, labels, examples, and provenance display metadata where permitted.

Unavailable optional facts are omitted or explicitly null according to schema; they are not fabricated.

### 4.3 Contextual interpretation

Required:
- `query`: target word or expression as it appears in context;
- `context`: sentence or passage containing the target;
- `language_tag`.

Optional:
- `explanation_language`: `en`, `fa`, or `both`;
- `learner_level`: CEFR A1–C2;
- `task`: `meaning`, `usage`, or `grammar`;
- `max_alternatives`: bounded number.

Response outcome:
- `resolved`: one selected sense is sufficiently supported;
- `ambiguous`: multiple plausible senses remain;
- `insufficient_context`: evidence in supplied context is inadequate;
- `out_of_coverage`: no supported lexical candidate is available.

A result includes a request ID, outcome, selected sense (nullable), ranked alternatives, contextual evidence spans/reasons, a calibrated confidence field when the inference system supports it, and a teaching explanation. Confidence is not a guarantee of truth and must not be displayed as a precise probability unless calibrated evaluation supports that interpretation.

The API must not return private model reasoning traces. It may return concise, user-facing evidence such as relevant words or grammatical clues.

## 5. Response and error envelope

Successful responses include:
- `request_id`: opaque trace identifier;
- `api_version`: contract version;
- `data`: endpoint-specific response;
- optional `warnings`: non-fatal machine-readable notices.

Errors use one envelope:
- `error.code`: stable uppercase code;
- `error.message`: safe human-readable summary, not used for program logic;
- `error.retryable`: boolean;
- `error.details`: optional safe field-level details;
- `request_id`: trace identifier.

Initial error codes:
- `INVALID_REQUEST` (400)
- `UNAUTHENTICATED` (401)
- `FORBIDDEN` (403)
- `NOT_FOUND` (404)
- `CONFLICT` (409)
- `PAYLOAD_TOO_LARGE` (413)
- `RATE_LIMITED` (429)
- `DEPENDENCY_UNAVAILABLE` (503)
- `TIMEOUT` (504)
- `INTERNAL_ERROR` (500)

Do not expose stack traces, SQL errors, secrets, raw prompts, internal hostnames, or provider credentials in error responses.

## 6. Internal module contracts

| Producer | Consumer | Contract responsibility |
|---|---|---|
| API boundary | Orchestrator | Validated task request, authenticated principal context, request ID, deadline |
| Orchestrator | Lexical service | Candidate retrieval request and bounded filters |
| Lexical service | Orchestrator | Stable candidate IDs, lexical records, provenance, review/license visibility |
| Orchestrator | Language understanding engine | Context, target, candidates, language/task constraints |
| Language engine | Orchestrator | Ranked sense candidates, uncertainty state, evidence references; no canonical writes |
| Orchestrator | Model gateway | Approved task/model configuration and bounded input |
| Model gateway | Orchestrator | Structured model output, model/config version, normalized failure |
| Orchestrator | Evidence validator | Proposed output plus retrieved evidence and schema version |
| Evidence validator | Orchestrator | Valid/invalid result, violations, safe repair/abstain recommendation |
| Orchestrator | API boundary | Public response DTO or typed failure |
| Learning service | Learner data domain | Authorized, validated learner events only; separate from lexical writes |

Every internal interface must define input schema, output schema, failure outcomes, timeout behavior, data classification, and ownership. Internal services must not bypass the owning domain's validation.

## 7. Processing sequence

1. Client submits a bounded request to the versioned API.
2. API validates shape, language, payload size, rate limits, and identity/scope if required.
3. API assigns/propagates a request ID and deadline.
4. Orchestrator selects the task workflow.
5. Lexical service retrieves candidate entries/senses/expressions with provenance and review state.
6. Language engine interprets context using the candidates and returns typed alternatives/evidence.
7. If generation is required, orchestrator calls the model gateway using an approved configuration.
8. Evidence validator checks IDs, claims, schema, uncertainty, and source references.
9. Orchestrator returns a stable response envelope or a typed abstention outcome.
10. Safe operational metadata is recorded; raw context is not retained by default.

If retrieval or model dependency fails, the system returns a safe typed failure/abstention. It must not invent a successful interpretation.

## 8. Reliability, security, and privacy rules

- Propagate a single request ID across the request lifecycle; never use it as an authentication token.
- Enforce request deadlines and cancellation; retries are bounded and only used for retryable failures.
- Do not retry non-idempotent writes automatically unless an idempotency contract exists.
- Public search and interpretation require rate limiting and abuse controls.
- Learner-specific routes require server-verified authentication and object-level authorization.
- Use TLS in deployed environments; secrets stay in server-side secret storage.
- Validate all input at the boundary and all model output before response.
- Set explicit maximum request bytes, context length, result count, and execution time in environment configuration.
- Avoid storing raw context in routine logs. If retention is later justified, define purpose, consent/notice, retention, access, deletion, and redaction policies first.
- CORS, CSRF, cookie, and token choices depend on the selected client/auth deployment and must be finalized in the security implementation stage.
- Health endpoints expose only minimal status and no sensitive diagnostics.

## 9. Compatibility and evolution

- Additive optional fields may be introduced within `v1` if clients safely ignore unknown fields.
- Do not change field meaning, enum semantics, requiredness, or identifier interpretation without a breaking-version plan.
- Enum expansion must be documented; clients should handle unknown values safely.
- Deprecation requires notice, migration guidance, and a removal window.
- OpenAPI and implementation contracts must be checked in CI once executable code exists.
- Contract tests must verify both valid examples and rejected malformed requests.

## 10. Contract test catalogue

The machine-readable contract includes schema-level acceptance examples for:
- valid lexical search;
- exact vs suggestion match distinction;
- entry response with multiple senses;
- contextual interpretation resolved;
- ambiguous and insufficient-context outcomes;
- out-of-coverage abstention;
- invalid request and oversized payload errors;
- no model/provider secret leakage;
- request ID propagation;
- unauthorized learner-resource access rejection (future learner API gate).

These are contract specifications, not passing runtime tests. They become executable contract tests when the API implementation is introduced.

## 11. Requirement traceability

This stage establishes interfaces for FR-001 through FR-015 where applicable, AI-001 through AI-007, AI-017, DATA-001 through DATA-004, PRIV-001 through PRIV-004, NFR reliability/security requirements, and evaluation traceability. It does not claim those behaviors are implemented.

## 12. Stage 007 acceptance record

- [x] Define the public API surface and versioning policy.
- [x] Specify search, entry retrieval, and contextual interpretation request/response contracts.
- [x] Define typed uncertainty outcomes and stable error codes.
- [x] Define internal module contracts across API, orchestrator, lexical service, AI engine, model gateway, and validator.
- [x] Define request IDs, deadlines, bounded retries, rate limiting, and privacy-safe logging expectations.
- [x] Define authentication/authorization boundaries without exposing learner endpoints prematurely.
- [x] Create an OpenAPI 3.1 machine-readable contract with reusable schemas and examples.
- [x] Validate schema references, route coverage, error outcomes, and required contract invariants.
- [x] Commit artifacts and README links, then fetch them back from GitHub.
- [x] Update the master ledger only after read-back verification.

**Stage 007 result:** COMPLETE — API and inter-module contract design structurally verified.

**Scope limitation:** No API server, executable endpoint, authentication integration, contract-test runner, or runtime behavior was implemented or tested in this stage.


## 13. Final structural verification record

The committed API specification and OpenAPI document were fetched back from GitHub. The OpenAPI JSON parsed successfully; all 33 local schema references resolve; the four routes are present; search, entry retrieval, and interpretation responses bind to endpoint-specific data schemas; and the four uncertainty outcomes and stable error codes are represented.

- [x] OpenAPI 3.1.0 document parses as JSON.
- [x] All 33 local schema references resolve.
- [x] Four documented routes are present.
- [x] Endpoint response envelopes reference their typed payload schemas.
- [x] Interpretation outcomes include resolved, ambiguous, insufficient_context, and out_of_coverage.
- [x] Stable error codes and retryability are represented.
- [x] Public API and internal module contracts are documented.
- [x] README status and links verified.
- [x] Artifacts fetched back from GitHub.

**Final structural verification:** PASS.
