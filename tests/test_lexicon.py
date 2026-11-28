import unittest

from ai_learner_dictionary.lexicon import (
    LexicalValidationError,
    normalize_lookup_key,
    validate_lexical_entry,
)


def valid_entry():
    return {
        "id": "entry-bank-en",
        "language": "en",
        "lemma": "Bank",
        "normalized_key": "bank",
        "senses": [
            {"id": "bank-n-1", "sense_order": 1, "part_of_speech": "noun"},
            {"id": "bank-v-1", "sense_order": 2, "part_of_speech": "verb"},
        ],
    }


class NormalizeLookupKeyTests(unittest.TestCase):
    def test_casefolds_and_collapses_whitespace(self):
        self.assertEqual(normalize_lookup_key("  BANK\tAccount  "), "bank account")

    def test_preserves_punctuation_and_diacritics(self):
        self.assertEqual(normalize_lookup_key("  café!  "), "café!")

    def test_rejects_non_string_and_empty_values(self):
        for value in (None, 7, "", "   "):
            with self.subTest(value=value):
                with self.assertRaises(LexicalValidationError):
                    normalize_lookup_key(value)


class ValidateLexicalEntryTests(unittest.TestCase):
    def test_accepts_multiple_distinct_senses(self):
        result = validate_lexical_entry(valid_entry())
        self.assertEqual(len(result["senses"]), 2)
        self.assertEqual(result["senses"][0]["id"], "bank-n-1")
        self.assertEqual(result["senses"][1]["id"], "bank-v-1")

    def test_returns_a_defensive_copy(self):
        original = valid_entry()
        result = validate_lexical_entry(original)
        result["senses"][0]["id"] = "changed"
        self.assertEqual(original["senses"][0]["id"], "bank-n-1")

    def test_accepts_region_subtag(self):
        record = valid_entry()
        record["language"] = "en-US"
        self.assertEqual(validate_lexical_entry(record)["language"], "en-US")

    def test_rejects_non_object_record(self):
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry([])

    def test_rejects_missing_or_blank_identity_fields(self):
        for field in ("id", "language", "lemma", "normalized_key"):
            record = valid_entry()
            record[field] = " "
            with self.subTest(field=field):
                with self.assertRaises(LexicalValidationError):
                    validate_lexical_entry(record)

    def test_rejects_malformed_language_tag(self):
        record = valid_entry()
        record["language"] = "en--US"
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)

    def test_rejects_mismatched_normalized_key(self):
        record = valid_entry()
        record["normalized_key"] = "different"
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)

    def test_rejects_empty_sense_list(self):
        record = valid_entry()
        record["senses"] = []
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)

    def test_rejects_duplicate_sense_ids(self):
        record = valid_entry()
        record["senses"][1]["id"] = record["senses"][0]["id"]
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)

    def test_rejects_duplicate_or_non_positive_sense_order(self):
        record = valid_entry()
        record["senses"][1]["sense_order"] = 1
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)
        record = valid_entry()
        record["senses"][0]["sense_order"] = 0
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)

    def test_rejects_boolean_sense_order(self):
        record = valid_entry()
        record["senses"][0]["sense_order"] = True
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)

    def test_rejects_blank_part_of_speech_when_provided(self):
        record = valid_entry()
        record["senses"][0]["part_of_speech"] = " "
        with self.assertRaises(LexicalValidationError):
            validate_lexical_entry(record)


if __name__ == "__main__":
    unittest.main()
