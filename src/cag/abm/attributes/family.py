"""
Family module for Climate-Action-GABM.
"""

from enum import Enum
from typing import Dict

from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap
from cag.abm.attributes.enum_id import KeywordFriendlyEnumMeta

class FamilyID(GABMAttributeID, Enum, metaclass=KeywordFriendlyEnumMeta):
    """Identifier for the survey's parenthood categories."""
    UNKNOWN = 0
    NOT_PARENT = 1
    PARENT = 2

    def __init__(self, family_id: int):
        super().__init__(family_id)

class Family(GABMAttribute):
    """A parenthood category and its persona description."""

    def __init__(self, family_id: FamilyID, description: str):
        super().__init__(family_id, description)

class SurveyFamilyMap(GABMAttributeMap):
    """
    A mapping of FamilyIds to Families.

    By default, the map is initialized as follows::

        items: Dict[FamilyID, Family] = {
            FamilyID.UNKNOWN: Family(FamilyID.UNKNOWN, "unknown"),
            FamilyID.NOT_PARENT: Family(FamilyID.NOT_PARENT, "not a parent"),
            FamilyID.PARENT: Family(FamilyID.PARENT, "a parent")
        }
        super().__init__(items)
    """
    def __init__(self):
        """
        Initialize.
        """
        items: Dict[FamilyID, Family] = {
            FamilyID.UNKNOWN: Family(FamilyID.UNKNOWN, "unknown"),
            FamilyID.NOT_PARENT: Family(FamilyID.NOT_PARENT, "not a parent"),
            FamilyID.PARENT: Family(FamilyID.PARENT, "a parent")
        }
        super().__init__(items)