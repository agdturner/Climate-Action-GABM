"""
Runtime survey helpers for Climate-Action-GABM agent survey flows.

This module intentionally separates runtime survey orchestration/mapping
concerns from survey-data ingestion in ``cag.io.survey``.
"""

from gabm.abm.survey import execute_two_stage_question

from cag.abm.attributes.opinion_policy import ClimatePolicyID, SURVEY_LONG_LABELS


PRO_CLIMATE_INDEX_COLUMN = "ProClimatePolSupp"

SURVEY_COLUMN_MAP: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: "page5posttreatment6_1",
    ClimatePolicyID.BAN_FOSSIL_FUEL: "page5posttreatment6_4",
    ClimatePolicyID.BAN_PETROL_CARS: "page5posttreatment6_5",
    ClimatePolicyID.GREEN_HOUSING: "page5posttreatment6_7",
    ClimatePolicyID.CARBON_TAX: "page5posttreatment6_9",
    ClimatePolicyID.CLIMATE_COMPENSATION: "page5posttreatment6_11",
}

SURVEY_INTRO = "Please say how much you support or oppose government policies that do the following: "

SURVEY_QUESTIONS: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: (
        SURVEY_INTRO + SURVEY_LONG_LABELS[ClimatePolicyID.RENEWABLE_ENERGY]
    ),
    ClimatePolicyID.BAN_FOSSIL_FUEL: (
        SURVEY_INTRO + SURVEY_LONG_LABELS[ClimatePolicyID.BAN_FOSSIL_FUEL]
    ),
    ClimatePolicyID.BAN_PETROL_CARS: (
        SURVEY_INTRO + SURVEY_LONG_LABELS[ClimatePolicyID.BAN_PETROL_CARS]
    ),
    ClimatePolicyID.GREEN_HOUSING: (
        SURVEY_INTRO + SURVEY_LONG_LABELS[ClimatePolicyID.GREEN_HOUSING]
    ),
    ClimatePolicyID.CARBON_TAX: (
        SURVEY_INTRO + SURVEY_LONG_LABELS[ClimatePolicyID.CARBON_TAX]
    ),
    ClimatePolicyID.CLIMATE_COMPENSATION: (
        SURVEY_INTRO + SURVEY_LONG_LABELS[ClimatePolicyID.CLIMATE_COMPENSATION]
    ),
}

RESPONSE_SCALE: dict[str, int] = {
    "A": -3, "B": -2, "C": -1, "D": 0, "E": 1, "F": 2, "G": 3,
}

RESPONSE_LABELS: dict[str, str] = {
    "A": "Strongly oppose",
    "B": "Somewhat oppose",
    "C": "Slightly oppose",
    "D": "Neutral",
    "E": "Slightly support",
    "F": "Somewhat support",
    "G": "Strongly support",
}

# Mapping from numeric opinion values to survey letters and phrases.
NUMERIC_TO_LETTER = {-3: "A", -2: "B", -1: "C", 0: "D", 1: "E", 2: "F", 3: "G"}

# Mapping from numeric opinion values to human-readable phrases.
_NUMERIC_TO_PHRASE = {
    numeric: label.lower()
    for letter, label in RESPONSE_LABELS.items()
    for numeric in [RESPONSE_SCALE[letter]]
}


def survey_to_numeric(raw_value: int) -> int:
    """Convert survey 1..7 values to centered -3..+3 values."""
    return raw_value - 4


def numeric_to_survey(numeric_value: int) -> int:
    """Convert centered -3..+3 values back to survey 1..7 values."""
    return numeric_value + 4


def numeric_to_phrase(numeric):
    """Render a centered numeric opinion as a human-readable phrase."""
    return _NUMERIC_TO_PHRASE.get(numeric, str(numeric))


def numeric_to_letter(numeric):
    """Convert a centered numeric opinion (-3..+3) into survey letter A..G."""
    return NUMERIC_TO_LETTER[numeric]


def response_options_block():
    """Return canonical survey response options as newline-separated text."""
    return "\n".join(f"{letter}. {label}" for letter, label in RESPONSE_LABELS.items())


def run_two_stage_question(*, system_prompt, reasoning_prompt, answer_prompt, send,
                           build_answer_system, on_reasoning):
    """CAG adapter around GABM's generic two-stage survey execution."""
    return execute_two_stage_question(
        system_prompt=system_prompt,
        reasoning_prompt=reasoning_prompt,
        answer_prompt=answer_prompt,
        send=send,
        build_answer_system=build_answer_system,
        on_reasoning=on_reasoning,
    )
