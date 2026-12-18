"""
Politics module for Climate-Action-GABM.
"""
from enum import Enum
from typing import Dict

from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap
from cag.abm.attributes.enum_id import KeywordFriendlyEnumMeta


class PoliticsID(GABMAttributeID, Enum, metaclass=KeywordFriendlyEnumMeta):
    """Identifier for the survey's political-spectrum categories."""
    UNKNOWN = 0
    VERY_LEFT_WING = 1
    FAIRLY_LEFT_WING = 2
    SLIGHTLY_LEFT_OF_CENTRE = 3
    CENTRE = 4
    SLIGHTLY_RIGHT_OF_CENTRE = 5
    FAIRLY_RIGHT_WING = 6
    VERY_RIGHT_WING = 7
    DONT_KNOW = 8

    def __init__(self, politics_id: int):
        super().__init__(politics_id)


class Politics(GABMAttribute):
    """A political-spectrum category and its persona description."""

    def __init__(self, politics_id: PoliticsID, description: str):
        super().__init__(politics_id, description)

class SurveyPoliticsMap(GABMAttributeMap):
    """
    A mapping of PoliticsIDs to Politics.

    By default, the map is initialized as follows::

        items: Dict[PoliticsID, Politics] = {
            PoliticsID.UNKNOWN: Politics(PoliticsID.UNKNOWN, "unknown"),
            PoliticsID.VERY_LEFT_WING: Politics(PoliticsID.VERY_LEFT_WING, "very left-wing"),
            PoliticsID.FAIRLY_LEFT_WING: Politics(PoliticsID.FAIRLY_LEFT_WING, "fairly left-wing"),
            PoliticsID.SLIGHTLY_LEFT_OF_CENTRE: Politics(PoliticsID.SLIGHTLY_LEFT_OF_CENTRE, "slightly left-of-centre"),
            PoliticsID.CENTRE: Politics(PoliticsID.CENTRE, "centre"),
            PoliticsID.SLIGHTLY_RIGHT_OF_CENTRE: Politics(PoliticsID.SLIGHTLY_RIGHT_OF_CENTRE, "slightly right-of-centre"),
            PoliticsID.FAIRLY_RIGHT_WING: Politics(PoliticsID.FAIRLY_RIGHT_WING, "fairly right-wing"),
            PoliticsID.VERY_RIGHT_WING: Politics(PoliticsID.VERY_RIGHT_WING, "very right-wing"),
            PoliticsID.DONT_KNOW: Politics(PoliticsID.DONT_KNOW, "don't know")
        }
        super().__init__(items)
    """
    def __init__(self):
        """
        Initialize the UKPoliticalSpectrumMap object.
        """
        items: Dict[PoliticsID, Politics] = {
            PoliticsID.UNKNOWN: Politics(PoliticsID.UNKNOWN, "unknown"),
            PoliticsID.VERY_LEFT_WING: Politics(PoliticsID.VERY_LEFT_WING, "very left-wing"),
            PoliticsID.FAIRLY_LEFT_WING: Politics(PoliticsID.FAIRLY_LEFT_WING, "fairly left-wing"),
            PoliticsID.SLIGHTLY_LEFT_OF_CENTRE: Politics(PoliticsID.SLIGHTLY_LEFT_OF_CENTRE, "slightly left-of-centre"),
            PoliticsID.CENTRE: Politics(PoliticsID.CENTRE, "centre"),
            PoliticsID.SLIGHTLY_RIGHT_OF_CENTRE: Politics(PoliticsID.SLIGHTLY_RIGHT_OF_CENTRE, "slightly right-of-centre"),
            PoliticsID.FAIRLY_RIGHT_WING: Politics(PoliticsID.FAIRLY_RIGHT_WING, "fairly right-wing"),
            PoliticsID.VERY_RIGHT_WING: Politics(PoliticsID.VERY_RIGHT_WING, "very right-wing"),
            PoliticsID.DONT_KNOW: Politics(PoliticsID.DONT_KNOW, "don't know")
        }
        super().__init__(items)