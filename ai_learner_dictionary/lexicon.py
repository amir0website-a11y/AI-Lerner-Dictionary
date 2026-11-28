"""Validation primitives for canonical lexical-entry records.

This module deliberately uses only the Python standard library. It validates
lexical identity and sense boundaries; it does not claim to validate factual
definitions, source licenses, or linguistic correctness.
"""
from __future__ import annotations

import re
from copy import deepcopy
from typing import Any


_LANGUAGE_TAG_RE = re.compile(r"^[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*$")


class LexicalValidationError(ValueError):
    """Raised when a lexical record violates the current domain contract."""


def normalize_lookup_key(value: str) -> str:
    """Normalize spacing and case without deleting meaningful characters.

    Punctuation, diacritics, and script-specific characters are preserved.
    This is a conservative lookup normalization, not stemming or transliteration.
    """
    if not isinstance(value, str):
        raise LexicalValidationError("lemma must be a string")
    normalized = " ".join(value.split()).casefold()
    if not normalized:
        raise LexicalValidationError("lemma must not be empty")
    return normalized


def _require_non_empty_string(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise LexicalValidationError(f"{field} must be a non-empty string")
    return value.strip()


def validate_lexical_entry(record: Any) -> dict[str, Any]:
    """Validate and return a defensive copy of a minimal lexical entry.

    Required shape:
      {
        "id": "stable-entry-id",
        "language": "en" or "en-US",
        "lemma": "bank",
        "normalized_key": "bank",
        "senses": [
          {"id": "stable-sense-id", "sense_order": 1,
           "part_of_speech": "noun"}
        ]
      }

    Sense IDs and order values must be unique within this entry. The function
    intentionally does not invent senses, translations, definitions, or facts.
    """
    if not isinstance(record, dict):
        raise LexicalValidationError("entry must be an object")

    result = deepcopy(record)
    result["id"] = _require_non_empty_string(record.get("id"), "id")
    result["lemma"] = _require_non_empty_string(record.get("lemma"), "lemma")

    language = _require_non_empty_string(record.get("language"), "language")
    if not _LANGUAGE_TAG_RE.fullmatch(language):
        raise LexicalValidationError("language must be a well-formed language tag")
    result["language"] = language

    expected_key = normalize_lookup_key(result["lemma"])
    supplied_key = _require_non_empty_string(
        record.get("normalized_key"), "normalized_key"
    )
    if supplied_key != expected_key:
        raise LexicalValidationError(
            "normalized_key must equal the conservative normalized lemma"
        )
    result["normalized_key"] = expected_key

    senses = record.get("senses")
    if not isinstance(senses, list) or not senses:
        raise LexicalValidationError("senses must be a non-empty list")

    seen_ids: set[str] = set()
    seen_orders: set[int] = set()
    validated_senses: list[dict[str, Any]] = []

    for index, sense in enumerate(senses):
        if not isinstance(sense, dict):
            raise LexicalValidationError(f"senses[{index}] must be an object")

        sense_copy = deepcopy(sense)
        sense_id = _require_non_empty_string(sense.get("id"), f"senses[{index}].id")
        if sense_id in seen_ids:
            raise LexicalValidationError("sense IDs must be unique within an entry")
        seen_ids.add(sense_id)

        order = sense.get("sense_order")
        if isinstance(order, bool) or not isinstance(order, int) or order < 1:
            raise LexicalValidationError(
                f"senses[{index}].sense_order must be a positive integer"
            )
        if order in seen_orders:
            raise LexicalValidationError("sense_order values must be unique")
        seen_orders.add(order)

        sense_copy["id"] = sense_id
        sense_copy["sense_order"] = order
        if "part_of_speech" in sense:
            sense_copy["part_of_speech"] = _require_non_empty_string(
                sense["part_of_speech"], f"senses[{index}].part_of_speech"
            )
        validated_senses.append(sense_copy)

    result["senses"] = validated_senses
    return result
