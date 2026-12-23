"""
Ethnicity module for Climate-Action-GABM.
"""

from collections.abc import Mapping
from enum import Enum

from gabm.abm.attribute import GABMAttributeID

class EthnicityID(GABMAttributeID, Enum):
    """Identifier for the survey's ethnicity categories."""
    UNKNOWN = 0
    WHITE = 1
    ASIAN = 2
    BLACK = 3
    MIXED = 4
    OTHER = 5

SURVEY_ETHNICITY_DESCRIPTIONS: dict[EthnicityID, str] = {
    EthnicityID.UNKNOWN: "unknown",
    EthnicityID.WHITE: "white",
    EthnicityID.ASIAN: "asian",
    EthnicityID.BLACK: "black",
    EthnicityID.MIXED: "mixed",
    EthnicityID.OTHER: "other",
}


def ensure_ethnicity_descriptions(
    descriptions: Mapping[EthnicityID, str] | None = None,
) -> Mapping[EthnicityID, str]:
    """Return the canonical ethnicity description mapping."""
    return SURVEY_ETHNICITY_DESCRIPTIONS if descriptions is None else descriptions