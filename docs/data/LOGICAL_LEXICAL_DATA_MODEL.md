# Logical Lexical Data Model and Storage Design

**Stage:** 006 — Logical lexical data model and storage design  
**Status:** Stage 006 complete — vendor-neutral logical model and machine-readable contract committed and verified  
**Date:** 2026-11-28  
**Parent documents:** requirements catalogue, system architecture, technology selection framework

---

## 1. Scope and design boundary

This stage defines the logical data model for the canonical lexical knowledge domain. It is intentionally database-vendor-neutral: it does not choose PostgreSQL, a document database, a vector database, or a hosting provider, and it does not claim that tables or application code have been deployed.

The model must support at least 50,000 useful headwords over time, with multiple independently addressable senses per headword, multiword expressions, morphology, pronunciation variants, sense-specific translations, examples, lexical relations, source provenance, licensing, review status, and correction history.

The canonical lexical domain is deliberately separate from:
- transient model inference and generated explanations;
- learner profiles, attempts, and progress;
- model evaluation datasets and outcomes;
- operational logs and service telemetry.

Those domains may reference lexical identifiers, but must not be collapsed into the lexical source of truth.

## 2. Core modeling decisions

1. **Entry is not sense.** A headword/lemma is a lexical entry. Each meaning is a separate sense with its own stable identifier.
2. **Expression is first-class.** Idioms, phrasal verbs, collocations, and other multiword units are represented as expressions, not forced into single-token headwords.
3. **Facts are language- and sense-aware.** Definitions, translations, labels, examples, and pronunciations attach to the correct entry, sense, or expression.
4. **Relations are typed.** Synonymy, antonymy, derivation, inflection, and other relations are not represented as an untyped list of strings.
5. **Provenance is explicit.** External sources, dataset versions, license terms, import batches, and review decisions are recorded. Generated content is never disguised as sourced content.
6. **Stable IDs, mutable revisions.** Public/internal identifiers remain stable where identity is unchanged; changes are recorded as revisions rather than silently overwriting history.
7. **No invented facts.** Unknown IPA, etymology, dialect, or translation remains absent/unknown rather than being filled by guesswork.
8. **No learner data here.** Learner-specific state belongs in a separate bounded domain.

## 3. Conceptual entity model

### 3.1 Lexical identity

- **LexicalEntry:** canonical lemma/headword, language, normalized lookup key, entry type, and lifecycle state.
- **LexicalSense:** one distinct meaning belonging to exactly one lexical entry; includes sense order, optional domain, and status.
- **LexicalExpression:** a multiword lexical unit with canonical form, language, expression type, and optional syntactic pattern.
- **ExpressionSense:** one distinct meaning/use of an expression, modeled separately from its surface string.

A spelling can legitimately have multiple parts of speech and senses. The model must not merge them merely because their headword strings match.

### 3.2 Sense-level content

- **Definition:** a definition in a specified language, attached to one sense or expression sense; records whether it is sourced, human-authored/reviewed, or AI-generated.
- **TranslationEquivalent:** a language-specific equivalent attached to a specific sense; supports multiple equivalents and usage notes.
- **UsageLabel:** controlled labels such as formal, informal, slang, archaic, technical, British, or American; labels attach to the relevant sense/expression, not indiscriminately to the whole spelling.
- **Example:** a sentence or phrase attached to a sense/expression sense, with content origin and review state. Sourced examples require provenance; generated examples must be visibly marked generated.
- **Pronunciation:** IPA/phonetic representation, language, accent/variety, audio asset reference if later approved, and source/review metadata. A pronunciation may relate to an entry or expression and must not imply that one accent is universal.
- **GrammaticalCategory:** controlled part-of-speech/category values, linked at entry or sense level as appropriate.
- **InflectionForm:** surface form, grammatical feature bundle, and link to its lemma entry. Irregular forms are supported; morphology is not inferred from spelling alone.
- **LexicalRelation:** typed directed or symmetric relation between entries, senses, or expressions, with optional note and evidence. Directionality and inverse behavior are explicit.

### 3.3 Provenance and editorial governance

- **Source:** publisher/provider or independently authored source identity and source URL/identifier where appropriate.
- **DatasetRelease:** immutable version/release of a source dataset, with release date and source-provided metadata.
- **LicenseRecord:** license identifier/name, permitted purposes, attribution requirements, redistribution constraints, validity/review state, and reviewer decision. A license record is not a blanket authorization for every content item.
- **ContentProvenance:** links an individual content assertion to its origin, source release, license decision, origin type, and review state. This can attach to definitions, translations, examples, pronunciations, labels, and relations.
- **ImportBatch:** ingestion run metadata, source release, tool/version, timestamps, validation summary, and status.
- **EditorialRevision:** immutable change record with entity reference, revision number, prior/new content hashes or snapshots, actor type, rationale, timestamp, and review outcome.

For production ingestion, source/license eligibility is a gate. Unknown or incompatible rights result in quarantine/rejection, not silent acceptance.

## 4. Entity relationship diagram

```mermaid
erDiagram
  LEXICAL_ENTRY ||--o{ LEXICAL_SENSE : has
  LEXICAL_ENTRY ||--o{ INFLECTION_FORM : has
  LEXICAL_ENTRY ||--o{ PRONUNCIATION : pronounced_as
  LEXICAL_ENTRY ||--o{ LEXICAL_RELATION : participates
  LEXICAL_SENSE ||--o{ DEFINITION : described_by
  LEXICAL_SENSE ||--o{ TRANSLATION_EQUIVALENT : translated_as
  LEXICAL_SENSE ||--o{ EXAMPLE : illustrated_by
  LEXICAL_SENSE ||--o{ USAGE_LABEL : labeled_by
  LEXICAL_EXPRESSION ||--o{ EXPRESSION_SENSE : has
  EXPRESSION_SENSE ||--o{ DEFINITION : described_by
  EXPRESSION_SENSE ||--o{ TRANSLATION_EQUIVALENT : translated_as
  EXPRESSION_SENSE ||--o{ EXAMPLE : illustrated_by
  SOURCE ||--o{ DATASET_RELEASE : publishes
  DATASET_RELEASE ||--o{ IMPORT_BATCH : ingested_in
  LICENSE_RECORD ||--o{ CONTENT_PROVENANCE : governs
  SOURCE ||--o{ CONTENT_PROVENANCE : originates
  CONTENT_PROVENANCE ||--o{ EDITORIAL_REVISION : records
```

The diagram is conceptual. A physical implementation may use shared content tables with typed owner references, separate subtype tables, or another relational mapping, provided the constraints and ownership boundaries remain enforceable.

## 5. Logical constraints and invariants

### Identity and cardinality

- Each lexical entry has one stable internal ID and one language tag.
- Each sense belongs to exactly one lexical entry.
- Each expression sense belongs to exactly one expression.
- Entry/sense/expression IDs are never derived from display text.
- Duplicate normalized headwords are permitted only when language, homograph identity, or lexical classification justifies separate records; duplicate detection must flag them for review rather than silently merge them.
- Sense ordering is presentation metadata, not identity.

### Language and meaning

- Store language identifiers using a documented BCP 47-compatible convention where applicable.
- Definition language and translation target language are explicit.
- A translation equivalent must point to a specific sense/expression sense, never merely to an ambiguous headword.
- Part of speech may be recorded at entry and sense levels; a sense-level value overrides or refines the entry-level default.
- Accent/dialect labels are controlled values with source/review metadata.

### Content origin and provenance

- Each content item has an origin classification: sourced, human-authored, human-reviewed, or AI-generated; combinations must be represented without losing the original source.
- Sourced content requires a provenance link and an applicable license review.
- AI-generated content must never be assigned a fabricated external source.
- Human review is a state/action, not proof that the original source license permits redistribution.
- Content with unknown rights or unresolved conflicts remains quarantined/unpublished.
- A source's existence does not imply permission to reproduce its copyrighted definitions or examples.

### Versioning and correction

- Published lexical revisions are traceable and reproducible.
- Corrections create a revision record with actor, timestamp, rationale, and review state.
- Import retries are idempotent where possible; source record identifiers and dataset release IDs are retained.
- Deletion/withdrawal can mark content unavailable while preserving the minimum audit trail permitted by policy and law.
- Relations must not point to missing or withdrawn targets without an explicit tombstone/validity policy.

### Search and scale

- The logical model supports exact headword lookup, normalized lookup, inflection-to-lemma lookup, expression lookup, and sense retrieval.
- Index strategy is a physical-design decision deferred to a measured query workload.
- 50,000+ entries is a design target, not a current data-volume claim.
- Search indexes, full-text indexes, caches, embeddings, and denormalized projections are derived/rebuildable structures, not canonical truth.
- Vector storage is not required by this logical model and must be justified by measured retrieval benefit.

## 6. Canonical vs derived data boundaries

| Data class | Examples | Source of truth | Mutation policy |
|---|---|---|---|
| Canonical lexical facts | lemma, sense, reviewed definition, IPA, relation | Lexical domain | Validated editorial/import workflow |
| Provenance and rights | source, release, license review, origin | Governance domain | Auditable append/review |
| Derived search data | normalized tokens, search index, embeddings | Rebuildable projection | Recomputed from approved canonical data |
| Model inference | contextual sense ranking, confidence, generated explanation | Inference record domain | Versioned, request-scoped, not canonical |
| Learner state | attempts, mastery estimates, preferences | Learner domain | Authorized learner-service workflow |
| Evaluation truth | gold labels, expected sense, adjudication | Evaluation domain | Controlled reviewer workflow |

## 7. Import and validation lifecycle

1. Register source identity and dataset release.
2. Record license terms and review the intended use, redistribution, attribution, and retention rights.
3. Reject or quarantine the batch if rights are unknown, incompatible, or not reviewed.
4. Parse into a staging area without publishing records.
5. Validate required fields, language tags, IDs, duplicates, sense ownership, relation targets, and content-origin metadata.
6. Validate that sourced assertions have provenance and license references.
7. Detect conflicting or suspicious records and route them for review.
8. Commit accepted records through a versioned import transaction.
9. Produce an import report with accepted, rejected, quarantined, duplicate, and warning counts.
10. Preserve source release and transformation tool versions for reproducibility.

No unreviewed dataset should be imported merely to reach the 50,000-entry target.

## 8. Example logical record (illustrative, not a factual dictionary entry)

The following example demonstrates shape only. It is not a sourced lexical definition and must not be ingested as production content.

```json
{
  "entry": {
    "id": "entry-example-001",
    "language": "en",
    "lemma": "sampleword",
    "normalized_key": "sampleword"
  },
  "senses": [
    {
      "id": "sense-example-001",
      "sense_order": 1,
      "part_of_speech": "noun",
      "definitions": [],
      "translation_equivalents": [],
      "examples": []
    },
    {
      "id": "sense-example-002",
      "sense_order": 2,
      "part_of_speech": "verb",
      "definitions": [],
      "translation_equivalents": [],
      "examples": []
    }
  ]
}
```

## 9. Physical design choices deliberately deferred

The logical model does not decide:
- relational engine/vendor or hosting provider;
- SQL dialect, column types, or exact migration syntax;
- whether content is stored in separate tables or typed shared tables;
- exact index types, collation, stemming, and search ranking;
- whether vector retrieval is needed;
- object storage/audio delivery;
- partitioning, sharding, or caching.

These choices require candidate comparison using the Stage 005 framework and representative read/write workloads. At this scale, premature sharding or a separate vector database is not justified by the 50,000-entry target alone.

## 10. Requirement traceability

This logical model directly addresses:
- DATA-001: normalized entries, senses, forms, expressions, and typed relations;
- DATA-002: assertion-level provenance;
- DATA-003: dataset releases and explicit license review gate;
- DATA-004: content origin and review-state separation;
- DATA-005: editorial revision history;
- DATA-006: staging validation, duplicate and broken-reference checks;
- DATA-007: incremental, versioned imports;
- DATA-008: 50,000+ entry design target;
- FR-004/FR-005/FR-006/FR-007/FR-008/FR-009/FR-010/FR-011/FR-012: sense-aware lexical structure and associated content;
- AI-002/AI-006/AI-017: evidence, inference separation, and conflict handling.

## 11. Stage 006 acceptance criteria

- [x] Define a vendor-neutral logical lexical data model.
- [x] Separate entries from senses and expressions from expression senses.
- [x] Model sense-specific definitions, translations, examples, pronunciation, labels, and relations.
- [x] Model source, dataset release, license, provenance, import batch, and editorial revision.
- [x] Define identity, cardinality, language, provenance, versioning, and referential invariants.
- [x] Define staging, quarantine, validation, and publication lifecycle.
- [x] Separate canonical facts from derived search data, inference, learner state, and evaluation truth.
- [x] Include a conceptual ER diagram and illustrative non-production record.
- [x] Map the design to relevant requirements.
- [x] Create a machine-readable schema contract.
- [x] Validate contract consistency and relationship references.
- [x] Commit artifacts and fetch them back from GitHub.
- [x] Update the master ledger only after verification.

**Stage 006 result:** COMPLETE — logical data model and machine-readable contract structurally verified.

**Scope limitation:** This is a logical design, not a deployed database schema. No DBMS was selected, no migrations were executed, no production records were imported, and no query performance benchmark was run.


## 12. Final structural verification record

The committed Markdown model and machine-readable contract were fetched back from GitHub. The JSON parsed successfully. Automated checks confirmed 18 unique entity names, a primary key and required-field declaration for each entity, resolvable declared foreign-key targets, the required lexical/provenance/revision entities, separation of canonical and derived/learner/inference/evaluation domains, and traceability to the data and lexical requirements.

- [x] Markdown and JSON artifacts fetched back.
- [x] JSON parsed successfully.
- [x] Entity names are unique; all 18 entities declare a primary key.
- [x] All declared foreign-key targets resolve to declared entities.
- [x] Required lexical, source/license, provenance, import, and revision entities are present.
- [x] Provenance/license and generated-content constraints are present.
- [x] Requirement traceability is present.
- [x] Physical database vendor remains unselected.
- [x] README links verified.

**Final structural verification:** PASS.
