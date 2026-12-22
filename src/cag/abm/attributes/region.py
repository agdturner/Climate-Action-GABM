"""
Region module for Climate-Action-GABM.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attributes.region import Region
from gabm.abm.attribute import GABMAttributeID, GABMAttributeMap

class RegionID(GABMAttributeID, Enum):
    """Identifier for CAG's survey UK regions, not GABM's generic regions."""
    UNKNOWN = 0
    NORTH_EAST = 1
    NORTH_WEST = 2
    YORKSHIRE_AND_THE_HUMBER = 3
    EAST_MIDLANDS = 4
    WEST_MIDLANDS = 5
    EAST_OF_ENGLAND = 6
    LONDON = 7
    SOUTH_EAST = 8
    SOUTH_WEST = 9
    WALES = 10
    SCOTLAND = 11
    NORTHERN_IRELAND = 12
    NON_UK = 13

SURVEY_REGION_DESCRIPTIONS: dict[RegionID, str] = {
    RegionID.UNKNOWN: "unknown",
    RegionID.NORTH_EAST: "North East",
    RegionID.NORTH_WEST: "North West",
    RegionID.YORKSHIRE_AND_THE_HUMBER: "Yorkshire and the Humber",
    RegionID.EAST_MIDLANDS: "East Midlands",
    RegionID.WEST_MIDLANDS: "West Midlands",
    RegionID.EAST_OF_ENGLAND: "East of England",
    RegionID.LONDON: "London",
    RegionID.SOUTH_EAST: "South East",
    RegionID.SOUTH_WEST: "South West",
    RegionID.WALES: "Wales",
    RegionID.SCOTLAND: "Scotland",
    RegionID.NORTHERN_IRELAND: "Northern Ireland",
    RegionID.NON_UK: "Non UK",
}


class UKRegionMap(GABMAttributeMap):
    """A mapping of survey Region IDs to Region attributes."""

    def __init__(self):
        super().__init__({
            region_id: Region(region_id, description)
            for region_id, description in SURVEY_REGION_DESCRIPTIONS.items()
        })