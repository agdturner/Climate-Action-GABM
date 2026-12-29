"""Focused tests for cag.abm.survey runtime helpers."""

from cag.abm.survey import (
    NUMERIC_TO_LETTER,
    RESPONSE_LABELS,
    RESPONSE_SCALE,
    numeric_to_letter,
    numeric_to_phrase,
    response_options_block,
)


class TestSurveyMappings:

    def test_numeric_to_letter_matches_exported_map(self):
        for numeric in range(-3, 4):
            assert numeric_to_letter(numeric) == NUMERIC_TO_LETTER[numeric]

    def test_numeric_to_phrase_matches_response_labels(self):
        for letter, label in RESPONSE_LABELS.items():
            numeric = RESPONSE_SCALE[letter]
            assert numeric_to_phrase(numeric) == label.lower()

    def test_numeric_to_phrase_falls_back_to_string_for_unknown_values(self):
        assert numeric_to_phrase(99) == "99"

    def test_response_options_block_contains_all_letter_label_lines(self):
        block = response_options_block()
        lines = block.splitlines()
        assert len(lines) == len(RESPONSE_LABELS)
        for letter, label in RESPONSE_LABELS.items():
            assert f"{letter}. {label}" in lines

