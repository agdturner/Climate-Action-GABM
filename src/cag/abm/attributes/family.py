"""
Family module for Climate-Action-GABM.
"""

from enum import Enum

from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class FamilyID(GABMAttributeID, Enum):
    """Identifier for the survey's parenthood categories."""
    UNKNOWN = 0
    NOT_PARENT = 1
    PARENT = 2

class Family(GABMAttribute):
    """A parenthood category and its persona description."""

    def __init__(self, family_id: FamilyID, description: str):
        super().__init__(family_id, description)

SURVEY_FAMILY_DESCRIPTIONS: dict[FamilyID, str] = {
    FamilyID.UNKNOWN: "unknown",
    FamilyID.NOT_PARENT: "not a parent",
    FamilyID.PARENT: "a parent",
}


class SurveyFamilyMap(GABMAttributeMap):
    """A mapping of survey family IDs to Family attributes."""

    def __init__(self):
        super().__init__({
            family_id: Family(family_id, description)
            for family_id, description in SURVEY_FAMILY_DESCRIPTIONS.items()
        })