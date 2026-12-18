"""
Ethnicity module for Climate-Action-GABM.
"""

from enum import Enum
from typing import Dict

from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap
from cag.abm.attributes.enum_id import KeywordFriendlyEnumMeta

class EthnicityID(GABMAttributeID, Enum, metaclass=KeywordFriendlyEnumMeta):
    """Identifier for the survey's ethnicity categories."""
    UNKNOWN = 0
    WHITE = 1
    ASIAN = 2
    BLACK = 3
    MIXED = 4
    OTHER = 5

    def __init__(self, ethnicity_id: int):
        super().__init__(ethnicity_id)

class Ethnicity(GABMAttribute):
    """An ethnicity category and its persona description."""

    def __init__(self, ethnicity_id: EthnicityID, description: str):
        super().__init__(ethnicity_id, description)

class SurveyEthnicityMap(GABMAttributeMap):
    """
    A mapping of EthnicityIds to Ethnicity.

    By default, the map is initialized as follows::

        items: Dict[EthnicityID, Ethnicity] = {
            EthnicityID.UNKNOWN: Ethnicity(EthnicityID.UNKNOWN, "unknown"),
            EthnicityID.WHITE: Ethnicity(EthnicityID.WHITE, "white"),
            EthnicityID.ASIAN: Ethnicity(EthnicityID.ASIAN, "asian"),
            EthnicityID.BLACK: Ethnicity(EthnicityID.BLACK, "black"),
            EthnicityID.MIXED: Ethnicity(EthnicityID.MIXED, "mixed"),
            EthnicityID.OTHER: Ethnicity(EthnicityID.OTHER, "other")
        }
        super().__init__(items)
    """
    def __init__(self):
        """
        Initialize the Ethnicities object.
        """
        items: Dict[EthnicityID, Ethnicity] = {
            EthnicityID.UNKNOWN: Ethnicity(EthnicityID.UNKNOWN, "unknown"),
            EthnicityID.WHITE: Ethnicity(EthnicityID.WHITE, "white"),
            EthnicityID.ASIAN: Ethnicity(EthnicityID.ASIAN, "asian"),
            EthnicityID.BLACK: Ethnicity(EthnicityID.BLACK, "black"),
            EthnicityID.MIXED: Ethnicity(EthnicityID.MIXED, "mixed"),
            EthnicityID.OTHER: Ethnicity(EthnicityID.OTHER, "other")
        }
        super().__init__(items)