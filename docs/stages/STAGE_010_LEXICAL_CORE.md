# Stage 010 — First executable lexical core

**Status:** Implementation committed; repository read-back verification pending  
**Scope:** Minimal, dependency-free lexical-entry and sense validation  
**Runtime used for this bounded core:** Python standard library  
**Date:** 2026-11-28

## Objective

Move the repository from documentation-only work to its first executable product-domain module. This stage implements lexical identity and sense-boundary validation without selecting a web framework, database, hosting provider, or model runtime.

## Delivered files

- `ai_learner_dictionary/__init__.py`
- `ai_learner_dictionary/lexicon.py`
- `tests/test_lexicon.py`

## Implemented behavior

- Validate entry identifiers, language tags, lemmas, and normalized lookup keys.
- Normalize lookup keys with Unicode case folding and whitespace collapse.
- Preserve punctuation, diacritics, and script-specific characters; do not stem or transliterate.
- Require at least one sense per entry.
- Validate unique sense IDs and positive, unique sense order values.
- Validate a part-of-speech label when supplied.
- Return a defensive copy rather than mutating caller-owned input.
- Use only Python standard-library modules; no third-party dependency was added.

## Verification

Command:

```bash
PYTHONPATH=. python -m unittest discover -s tests -v
```

Local isolated-runtime result: **15 tests passed, 0 failed**.

The test suite covers valid multi-sense entries, language subtags, normalization, punctuation/diacritic preservation, invalid input types, missing fields, malformed language tags, mismatched normalized keys, empty senses, duplicate IDs, invalid order values, and defensive-copy behavior.

## Explicit limitations

- This is a domain validator, not a dictionary search service or AI model.
- It does not establish that a definition, translation, or linguistic analysis is factually correct.
- The language-tag check is a conservative syntax check, not a complete BCP 47 registry validator.
- It does not yet implement provenance, license enforcement, persistence, APIs, morphology, or contextual sense selection.
- Python is used for this bounded core only; UI, API framework, database, and model-runtime decisions remain open.

## Exit criteria

- [x] Executable lexical-domain module exists.
- [x] Multi-sense identity is represented without merging senses.
- [x] Invalid core identity and sense structures are rejected.
- [x] Standard-library unit tests exist.
- [x] Local test run passes all 15 tests.
- [ ] Commit files are fetched back from GitHub and checked against the tested source.
- [ ] Master stage ledger and README are updated after read-back verification.
