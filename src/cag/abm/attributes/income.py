"""
Income module for Climate-Action-GABM.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attributes.income import Income
from gabm.abm.attribute import GABMAttributeID, GABMAttributeMap

class IncomeID(GABMAttributeID, Enum):
    """Identifier for CAG's survey income categories, not GABM's codebook."""
    UNKNOWN = 0
    UNDER_5000 = 1
    BETWEEN_5000_AND_9999 = 2
    BETWEEN_10000_AND_14999 = 3
    BETWEEN_15000_AND_19999 = 4
    BETWEEN_20000_AND_24999 = 5
    BETWEEN_25000_AND_29999 = 6
    BETWEEN_30000_AND_34999 = 7
    BETWEEN_35000_AND_39999 = 8
    BETWEEN_40000_AND_44999 = 9
    BETWEEN_45000_AND_49999 = 10
    BETWEEN_50000_AND_59999 = 11
    BETWEEN_60000_AND_69999 = 12
    BETWEEN_70000_AND_99999 = 13
    BETWEEN_100000_AND_149999 = 14
    OVER_150000 = 15

SURVEY_INCOME_DESCRIPTIONS: dict[IncomeID, str] = {
    IncomeID.UNKNOWN: "unknown",
    IncomeID.UNDER_5000: "under £5,000 per year",
    IncomeID.BETWEEN_5000_AND_9999: "£5,000 - £9,999 per year",
    IncomeID.BETWEEN_10000_AND_14999: "£10,000 - £14,999 per year",
    IncomeID.BETWEEN_15000_AND_19999: "£15,000 - £19,999 per year",
    IncomeID.BETWEEN_20000_AND_24999: "£20,000 - £24,999 per year",
    IncomeID.BETWEEN_25000_AND_29999: "£25,000 - £29,999 per year",
    IncomeID.BETWEEN_30000_AND_34999: "£30,000 - £34,999 per year",
    IncomeID.BETWEEN_35000_AND_39999: "£35,000 - £39,999 per year",
    IncomeID.BETWEEN_40000_AND_44999: "£40,000 - £44,999 per year",
    IncomeID.BETWEEN_45000_AND_49999: "£45,000 - £49,999 per year",
    IncomeID.BETWEEN_50000_AND_59999: "£50,000 - £59,999 per year",
    IncomeID.BETWEEN_60000_AND_69999: "£60,000 - £69,999 per year",
    IncomeID.BETWEEN_70000_AND_99999: "£70,000 - £99,999 per year",
    IncomeID.BETWEEN_100000_AND_149999: "£100,000 - £149,999 per year",
    IncomeID.OVER_150000: "£150,000 and over",
}


class SurveyIncomeMap(GABMAttributeMap):
    """A mapping of survey Income IDs to Income attributes."""

    def __init__(self):
        super().__init__({
            income_id: Income(income_id, description)
            for income_id, description in SURVEY_INCOME_DESCRIPTIONS.items()
        })