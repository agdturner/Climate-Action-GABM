"""
Ethnicity module for Climate-Action-GABM.
"""

from enum import Enum

from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class EthnicityID(GABMAttributeID, Enum):
    """Identifier for the survey's ethnicity categories."""
    UNKNOWN = 0
    WHITE = 1
    ASIAN = 2
    BLACK = 3
    MIXED = 4
    OTHER = 5

class Ethnicity(GABMAttribute):
    """An ethnicity category and its persona description."""

    def __init__(self, ethnicity_id: EthnicityID, description: str):
        super().__init__(ethnicity_id, description)

SURVEY_ETHNICITY_DESCRIPTIONS: dict[EthnicityID, str] = {
    EthnicityID.UNKNOWN: "unknown",
    EthnicityID.WHITE: "white",
    EthnicityID.ASIAN: "asian",
    EthnicityID.BLACK: "black",
    EthnicityID.MIXED: "mixed",
    EthnicityID.OTHER: "other",
}


class SurveyEthnicityMap(GABMAttributeMap):
    """A mapping of survey ethnicity IDs to Ethnicity attributes."""

    def __init__(self):
        super().__init__({
            ethnicity_id: Ethnicity(ethnicity_id, description)
            for ethnicity_id, description in SURVEY_ETHNICITY_DESCRIPTIONS.items()
        })