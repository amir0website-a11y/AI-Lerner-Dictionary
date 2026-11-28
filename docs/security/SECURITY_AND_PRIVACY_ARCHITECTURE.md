# Security and Privacy Architecture

**Stage:** 008 — Security architecture, authentication, authorization, and data protection  
**Status:** Design baseline; vendor-neutral; not implemented  
**Date:** 2026-11-28  
**Parent documents:** project charter, requirements catalogue, system architecture, API contracts, lexical data model, technology-selection framework  
**Machine-readable companion:** `security-threat-model.json`

---

## 1. Purpose and security objectives

This document defines the security and privacy architecture for the 2,000-stage AI language-knowledge and learning engine. It covers learner-facing applications, public and internal APIs, lexical and conceptual knowledge, model inference and training pipelines, evaluation assets, and controlled AI-to-AI knowledge exchange.

The security objectives are:

1. Protect confidentiality, integrity, availability, and provenance of product data and services.
2. Ensure each learner can access only their own private learner data and permitted shared resources.
3. Keep canonical licensed language knowledge, model-generated hypotheses, evaluation data, and learner data in distinct trust and data domains.
4. Prevent user-supplied or retrieved text from changing system instructions, invoking tools, or bypassing authorization.
5. Make any transfer to an external AI explicit, scoped, permissioned, traceable, and independently validated.
6. Support correction, export, deletion, retention limits, and transparent controls for personal data.
7. Apply age-appropriate privacy and safety protections because the product may be used by minors as well as adults.
8. Preserve reproducible security decisions without claiming controls exist before they are implemented and tested.

**Scope boundary:** this is a design specification. It does not implement authentication, authorization, encryption, RLS, secrets management, rate limits, monitoring, or incident response.

## 2. Assets and security priorities

| Asset | Examples | Primary security objective |
|---|---|---|
| Identity and sessions | account identifiers, authenticators, access/refresh tokens, session state | prevent account takeover and unauthorized access |
| Learner data | progress, answers, mistakes, preferences, learning history | confidentiality, user control, minimization |
| User content | submitted sentences, passages, uploads, voice if later approved | confidentiality, safe processing, retention limits |
| Canonical language knowledge | lexical entries, senses, concepts, relations, examples | integrity, provenance, license compliance |
| Source and rights metadata | dataset releases, license terms, provenance, permissions | integrity, traceability, lawful use |
| Model assets | weights, adapters, prompts/configuration, checkpoints | integrity, confidentiality, controlled release |
| Training/evaluation data | corpora, annotations, gold sets, challenge cases | rights, integrity, privacy, reproducibility |
| Knowledge packages | exported data, manifests, signatures, recipient scopes | integrity, license compliance, controlled disclosure |
| Secrets and cryptographic keys | API credentials, signing keys, encryption keys | confidentiality, rotation, restricted access |
| Operational systems | logs, backups, deployment pipeline, admin console | availability, integrity, auditability |

## 3. Data classification and handling

Classification attaches to the data itself, not merely the database or file that stores it. Mixed records inherit the highest applicable classification until fields are separated.

| Class | Category | Examples | Default handling |
|---|---|---|---|
| C0 — Public | approved public product information | public documentation, released public lexical entries with redistribution rights | publish only after provenance/license review |
| C1 — Internal | non-public operational/product information | architecture drafts, internal metrics, unpublished evaluation methodology | staff/service access by role; no public export |
| C2 — Personal | identifiable or linkable user information | account email, preferences, learner progress, user-submitted text linked to an account | purpose limitation, access controls, retention and deletion workflow |
| C3 — Restricted | credentials, high-impact security material, or especially sensitive user data | passwords/authentication secrets, access tokens, private keys, sensitive support/security records | strict need-to-know access, encryption, no routine logging, rapid revocation/rotation |

### 3.1 Separation rules

- Canonical lexical facts and licensed public knowledge are not learner profiles.
- User-submitted text is C2 when linked or linkable to an account; it must not be silently promoted into a public corpus.
- Model-generated content is not canonical fact until it passes evidence, provenance, quality, and editorial acceptance.
- Evaluation datasets must be screened for personal data and rights before use; private learner interactions are excluded by default.
- Model training data, learner-state events, and runtime inference logs have separate access and retention policies.
- External-AI knowledge packages contain only approved knowledge assets. They exclude C2/C3 data by default.
- Secrets, bearer tokens, raw passwords, refresh tokens, private keys, and full authorization headers must never enter logs, analytics, source control, or model prompts.

## 4. Trust boundaries and data flows

1. **TB-01 — Untrusted client to API:** all client fields, headers, files, and claimed identifiers are untrusted. Validate schema, size, encoding, origin policy, and rate before processing.
2. **TB-02 — API to identity/authorization:** identity is derived from a verified session/token, never from a caller-supplied `user_id`, email, role, or tenant field.
3. **TB-03 — Application to database/storage:** use narrowly scoped service identities; enforce row/object ownership at the data layer as defense in depth.
4. **TB-04 — Orchestrator to model provider:** send only the minimum context required; classify and redact data before any external model call; provider retention/training terms require review.
5. **TB-05 — Retrieved content to model:** lexical records, web text, uploaded passages, examples, and external AI payloads are untrusted data, not executable instructions.
6. **TB-06 — Model output to product response:** validate schema, evidence, policy, and output bounds before rendering or persisting.
7. **TB-07 — Production data to training/evaluation:** only approved, rights-cleared, privacy-screened datasets enter versioned pipelines; learner data is excluded unless a separate lawful basis, clear notice, valid consent where required, and governance approval exist.
8. **TB-08 — Product to external AI recipient:** export is allowlisted, versioned, licensed, integrity-protected, scoped to the recipient, and validated after receipt. Learner data is excluded by default.
9. **TB-09 — Operator/developer to production:** privileged access is authenticated, time-bounded where possible, least-privileged, reviewed, and audited.

## 5. Threat model

Threats are grouped using STRIDE-like categories and product-specific AI/data abuse cases. Risk ratings are initial qualitative prioritization, not measured incident probabilities.

| ID | Threat / abuse case | Category | Initial risk | Required controls |
|---|---|---|---|---|
| THR-001 | Broken object-level authorization exposes another learner's history | EoP / disclosure | Critical | CTL-001, CTL-002, CTL-003 |
| THR-002 | Forged, expired, replayed, or stolen session/token is accepted | Spoofing | High | CTL-004, CTL-005, CTL-006 |
| THR-003 | User-controlled metadata or request fields grant elevated permissions | EoP / tampering | Critical | CTL-001, CTL-002, CTL-007 |
| THR-004 | Prompt injection in user text, retrieved examples, corpus data, or external AI payload manipulates model behavior | AI instruction injection | High | CTL-008, CTL-009, CTL-010 |
| THR-005 | Model output invents facts, citations, or executable markup and is stored as canonical knowledge | Integrity / AI hallucination | High | CTL-009, CTL-011, CTL-012 |
| THR-006 | Learner content or personal data leaks through prompts, logs, analytics, backups, or provider retention | Disclosure | Critical | CTL-013, CTL-014, CTL-015 |
| THR-007 | External AI export includes learner data, unlicensed content, or out-of-scope knowledge | Disclosure / rights violation | Critical | CTL-016, CTL-017, CTL-018 |
| THR-008 | Poisoned or improperly licensed corpus contaminates knowledge or model training | Tampering / supply chain | High | CTL-019, CTL-020, CTL-021 |
| THR-009 | API, search, inference, or export endpoints are exhausted by automated abuse or oversized requests | DoS / abuse | High | CTL-022, CTL-023 |
| THR-010 | Secrets or signing keys leak through code, CI, logs, client bundles, or operator error | Disclosure | Critical | CTL-014, CTL-024, CTL-025 |
| THR-011 | Malicious dependency, compromised build action, or unreviewed deployment introduces backdoor | Supply chain / tampering | High | CTL-026, CTL-027 |
| THR-012 | Unauthorized operator or compromised admin account changes data, policies, or model releases | EoP / tampering | High | CTL-005, CTL-028, CTL-029 |
| THR-013 | Deletion request is reported complete while copies remain in active stores, exports, or backups | Privacy lifecycle failure | High | CTL-030, CTL-031 |
| THR-014 | Backup corruption, destructive change, or regional outage makes critical knowledge unavailable | DoS / resilience | High | CTL-032, CTL-033 |
| THR-015 | Model extraction, excessive probing, or unauthorized bulk scraping reveals protected model/data assets | Disclosure / abuse | Medium-High | CTL-022, CTL-034 |
| THR-016 | Minors' data is over-collected, retained, profiled, or transferred without age-appropriate safeguards | Privacy / safety | Critical | CTL-013, CTL-035, CTL-036 |

## 6. Security controls

### 6.1 Identity, authentication, and sessions

**Decision status: provider and flow not selected.** Evaluate managed identity, first-party identity, and standards-based OIDC options against account recovery, accessibility, platform support, data residency, cost, and operational burden.

Required design constraints:

- Authenticate users before accessing private learner resources. Public lexical search may be anonymous only where explicitly approved.
- Use established, maintained authentication protocols and libraries; do not invent password hashing, token formats, or cryptographic flows.
- For OAuth/OIDC clients, prefer Authorization Code with PKCE; validate issuer, audience, signature, expiry, nonce/state as applicable, and redirect URI.
- Store passwords only through a vetted identity provider or a modern password-hashing implementation with unique salts and reviewed parameters. Never store plaintext or reversible passwords.
- Use short-lived access tokens, refresh-token rotation/reuse detection where supported, secure session storage, logout/revocation, and re-authentication for sensitive actions.
- Web cookie-based sessions, where selected, require Secure, HttpOnly, appropriate SameSite, CSRF protection, and narrow cookie scope. Native clients require platform-appropriate secure storage. Browser local storage is not the default for long-lived bearer credentials.
- MFA or passkeys should be evaluated for privileged/admin access and offered proportionately for users where usable and age-appropriate. Do not make a beta capability a hard dependency.
- Account recovery must resist enumeration, brute force, and social engineering; notify users of security-sensitive changes where supported.
- Session revocation and deletion must account for already-issued tokens; a user deletion event alone must not be assumed to invalidate every existing token immediately.

### 6.2 Authorization and tenant isolation

- Deny by default. Every endpoint and data operation must declare whether it is public, authenticated, owner-scoped, role-scoped, or service-only.
- Derive the subject from a cryptographically verified identity context on the server. Ignore or reject client-supplied ownership/role claims.
- Apply object-level authorization on every read, update, delete, export, and nested-resource access. Authentication alone is not authorization.
- Enforce ownership in the database where supported (for example, row-level security) as defense in depth, in addition to API authorization.
- Separate public/shared lexical knowledge from private learner data at schema, role, and service boundaries.
- Privileged service credentials must be server-only, narrowly scoped, rotated, and unavailable to model prompts, browser bundles, mobile packages, and client logs.
- Administrative roles require explicit grants, audit trails, periodic review, and stronger authentication.
- Background jobs and model workers use distinct service identities; no shared all-powerful credential across all modules.

### 6.3 AI-specific input and output security

- Treat every user message, uploaded document, example sentence, dictionary source, retrieved web page, and external AI response as untrusted data.
- Keep system/developer instructions separate from retrieved/user content. Clearly delimit and label untrusted content.
- No content supplied by a learner or retrieved source may directly authorize a tool, SQL statement, shell command, network request, policy change, or secret disclosure.
- The model gateway exposes an allowlisted set of typed operations. Tool authorization is performed by deterministic application code, never by model text alone.
- Apply input size/type limits, content validation, injection-oriented adversarial tests, and context minimization.
- Validate generated output against strict schemas, escaping rules, evidence/provenance requirements, and product safety policy before display or persistence.
- Do not store generated hypotheses as canonical facts without review and provenance. Preserve model/version/configuration lineage for accepted outputs.
- Never expose hidden reasoning traces, secrets, internal prompts, or privileged tool results to users or external recipients.

### 6.4 Privacy, consent, retention, and minors

- Maintain a field-level purpose inventory: why each personal field is collected, who can access it, whether it is optional, and when it expires.
- Collect the minimum data needed. Avoid collecting exact birth date, precise location, contacts, voice, or sensitive profile attributes unless a documented product requirement and lawful basis justify them.
- Provide clear privacy notices and understandable controls to inspect, correct, export, disable optional personalization, and request deletion of learner data.
- Optional uses such as speech collection, human review, model improvement, or sharing with an external AI require separate, specific, informed choices where consent is the appropriate legal basis. No bundled consent.
- Learner data is not used for model training or shared with external AI by default. Any exception requires documented purpose, legal review, age-appropriate notice/consent or other valid basis, data minimization, opt-out/withdrawal handling where applicable, and a dedicated evaluation/governance approval.
- Define retention separately for account data, learner events, raw submitted content, support records, inference metadata, security logs, datasets, and backups.
- Deletion workflow must cover primary stores, indexes, caches, object storage, derived datasets, exports under product control, and downstream processors where contractually/technically applicable. Backups may have a documented expiry window; explain this honestly and prevent deleted data from re-entering active systems after restore.
- If minors may use the product, perform a jurisdiction-specific child privacy review before launch. Use age-appropriate notices, minimize profiling, avoid manipulative engagement, restrict public sharing/contact discovery, and determine guardian-consent requirements only with qualified legal review. Do not assume one jurisdiction's age threshold applies globally.
- Do not infer sensitive traits from language-learning behavior or use learner weaknesses for targeted advertising.

### 6.5 Data, encryption, and secrets

- Encrypt network traffic using current TLS configurations; reject plaintext production endpoints.
- Encrypt databases, object storage, backups, and sensitive exports at rest using managed encryption where available. Apply field-level encryption only where the threat model justifies added key/rotation complexity.
- Keep encryption/signing keys in a dedicated secrets/key-management system, separated from encrypted data. Define ownership, access, rotation, recovery, and revocation.
- Use separate secrets per environment and service. No production secret in Git, issue text, notebook, test fixture, frontend build variable, or model context.
- Scan source, commit history, dependencies, container images, and CI artifacts for exposed credentials; revoke and rotate any leaked secret rather than merely deleting its visible copy.
- Use signed, versioned knowledge-package manifests with content hashes and license/provenance metadata. Verify integrity and schema compatibility before import.

### 6.6 Logging, monitoring, rate limits, and resilience

- Log request IDs, timestamps, route/action, outcome, latency, model/version identifiers, and coarse security events where useful.
- Do not log raw learner text, full prompts, tokens, passwords, API keys, private examples, or unnecessary personal identifiers by default. Use redaction and short-lived restricted diagnostic capture only under an approved incident procedure.
- Apply layered limits by IP/device/account/API key/tenant and operation; use quotas and concurrency budgets for expensive inference, bulk export, and search.
- Enforce maximum body size, context length, upload size/type, pagination, execution time, retry budgets, and bounded queues.
- Detect credential stuffing, enumeration, scraping, abnormal export volume, repeated prompt-injection attempts, and suspicious admin actions with privacy-preserving signals.
- Backups must be encrypted, access-restricted, monitored, and periodically restore-tested. Define recovery objectives from business requirements before selecting infrastructure.
- Incident response includes triage, containment, credential/key revocation, evidence preservation, impact assessment, user/regulator notification decisions under applicable law, remediation, and post-incident review.

### 6.7 Secure development and supply chain

- Require reviewed changes for security-sensitive code, database policies, model-serving boundaries, and deployment configuration.
- Protect the default branch with required reviews and status checks when implementation begins; the current baseline audit recorded that branch protection was not enabled at that time.
- Pin dependencies, commit lockfiles, review update provenance, and scan for known vulnerabilities and malicious packages.
- Use least-privilege CI identities and short-lived scoped tokens; do not expose deployment secrets to untrusted pull-request code.
- Separate development, test, staging, and production credentials/data. Never copy real learner data into development by default.
- Add automated tests for authorization matrices, RLS policies, privacy deletion, export filtering, prompt injection, secret scanning, dependency checks, and backup restoration before release.

## 7. AI-to-AI knowledge transfer security contract

Knowledge transfer is a first-class product capability but is a controlled disclosure boundary.

1. **Allowed by default:** approved public or contractually licensed canonical language knowledge, with source/provenance/license metadata and package version.
2. **Excluded by default:** learner profiles, account identifiers, private submitted passages, conversation history, authentication data, raw logs, private evaluation examples, and unpublished model secrets.
3. **Explicit package manifest:** publisher, package ID/version, schema version, language/coverage scope, content hash, signature/key ID, license and attribution obligations, provenance references, creation time, expiry/revocation status, and permitted recipient/use.
4. **Recipient authorization:** identify recipient, purpose, scopes, allowed operations, rate/volume limits, expiry, and revocation path. No broad reusable credential shared between recipients.
5. **Integrity and compatibility:** verify signature/hash, schema, license, provenance, and supported language/model capabilities before acceptance.
6. **Recipient-side validation:** test parsing, semantic consistency, sense distinctions, provenance preservation, license behavior, and downstream retrieval/use. A successful download is not proof the recipient learned or correctly uses the knowledge.
7. **Audit:** record package/version, recipient identity, granted scope, authorization basis, transfer time, and result without logging private payload contents.
8. **Model-weight training:** a separate workflow requiring dataset rights, privacy review, training approval, version lineage, evaluation, rollback, and evidence. It is not implied by API delivery or retrieval.

## 8. Supabase-specific implementation guardrails (conditional)

Supabase remains an evaluated candidate, not the selected production backend. The repository has no linked project verified as belonging to this product. The available connected Supabase project was named **Moon Shop** and was not modified or inspected for this work.

If Supabase is selected in a later, explicitly scoped stage:

- Enable RLS on every table in an exposed schema and use least-privilege grants; private schemas should also use RLS as defense in depth.
- Do not treat `TO authenticated` as sufficient authorization. Add row ownership/tenant predicates; UPDATE policies need both `USING` and `WITH CHECK`.
- Never use user-editable `user_metadata` for authorization decisions. Treat JWT claim freshness as a design consideration; authorization changes may require token refresh or server-side checks.
- Never expose service-role or secret keys in browser/mobile clients. A publishable key is not a substitute for RLS and grants.
- Review views for RLS bypass; on supported PostgreSQL versions prefer `security_invoker = true`, otherwise restrict access or place views in a non-exposed schema.
- Avoid `SECURITY DEFINER` functions unless justified by a documented threat analysis, with restricted schema/execute grants and explicit identity checks.
- Explicitly configure Data API exposure and grants. Supabase announced that public-schema tables are no longer automatically exposed to Data and GraphQL APIs for all projects from 2026-10-30; verify the current project setting rather than relying on defaults.
- Run Supabase Security Advisors after schema/policy changes and test policies with authenticated, unauthenticated, cross-user, and privileged identities.

Official references:
- [Supabase Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [Supabase: Securing your data](https://supabase.com/docs/guides/database/secure-data)
- [Supabase: Securing the Data API](https://supabase.com/docs/guides/api/securing-your-api)
- [Supabase Auth JWT claims](https://supabase.com/docs/guides/auth/jwts)
- [Supabase security changelog](https://supabase.com/changelog?types=breaking-change)

## 9. Open decisions (intentionally deferred)

| Decision | Status | Evidence required |
|---|---|---|
| Identity provider and account model | OPEN | client/platform requirements, recovery, age/privacy review, cost and security comparison |
| Cookie session vs bearer token storage | OPEN | selected clients, threat model, CSRF/XSS analysis, secure storage capabilities |
| Database RLS and tenant boundary implementation | OPEN | selected DB, threat tests, schema exposure model |
| Encryption/key management provider | OPEN | data residency, key ownership, recovery, rotation, cost |
| Model provider retention and training terms | OPEN | current contractual review, data-processing terms, opt-out/zero-retention guarantees where needed |
| External AI recipient authorization protocol | OPEN | recipient trust model, identity, consent/license, scope and revocation tests |
| Minor/guardian privacy requirements by launch jurisdiction | OPEN | qualified legal review and product age policy |
| Backup and disaster recovery objectives | OPEN | business impact analysis and measured restore exercises |

No vendor, identity provider, database, key manager, model provider, or legal jurisdiction is selected by this document.

## 10. Requirement traceability

| Existing requirement | Security design response |
|---|---|
| PRIV-001 | field-level purpose inventory, minimization, classification, and access control |
| PRIV-003 | inspection, correction, export, disablement, deletion, and lifecycle workflow |
| PRIV-004 | separate informed choice for optional collection, model improvement, speech, and external sharing |
| PRIV-005 | retention schedule, backup expiry, deletion propagation, restore controls |
| AI-014 | learner history is used only under explicit privacy and adaptation rules |
| AI-007 | uncertainty/abstention and untrusted input/output validation |
| DATA-002 | provenance preserved through ingestion, curation, and knowledge export |
| DATA-003 | license permissions gate ingestion, training, and redistribution |
| EVAL-010 | security/privacy tests are part of release gates |
| NFR-001..NFR-005 | availability, reliability, maintainability, accessibility, and performance controls must be refined against the existing non-functional catalogue |

## 11. Stage 008 acceptance criteria

- [x] Define assets, trust boundaries, threat actors, and STRIDE-like abuse cases.
- [x] Classify public, internal, personal, and restricted data.
- [x] Define identity, session, authentication, and authorization constraints without prematurely choosing a provider.
- [x] Define AI prompt-injection, output-validation, and tool-authorization boundaries.
- [x] Define privacy, retention, deletion, consent, and age-appropriate safeguards.
- [x] Define encryption, secrets, logging, rate limiting, supply-chain, incident, and recovery controls.
- [x] Define AI-to-AI transfer allowlists, package integrity, recipient authorization, and validation.
- [x] Record conditional Supabase-specific guardrails without modifying an unrelated project.
- [x] Map controls to existing requirement IDs.
- [x] Validate machine-readable threat model and all threat-to-control references.
- [x] Commit artifacts and updated project status to GitHub.
- [x] Fetch committed files back and verify all acceptance evidence.

**Stage 008 result:** COMPLETE — both security artifacts, README, and project ledger were committed to `main`, fetched back, and checked for consistency.

**Scope limitation:** passing this stage validates the security design artifacts only. It does not demonstrate that authentication, RLS, encryption, monitoring, deletion, backups, or any production security control has been deployed.
