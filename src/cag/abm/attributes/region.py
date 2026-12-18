"""
Region module for Climate-Action-GABM.
"""

# Standard library imports
from enum import Enum
import logging
from typing import Dict
# Local imports
from gabm.abm.attributes.region import Region
from gabm.abm.attribute import GABMAttributeID, GABMAttributeMap
from cag.abm.attributes.enum_id import KeywordFriendlyEnumMeta

class RegionID(GABMAttributeID, Enum, metaclass=KeywordFriendlyEnumMeta):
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

    def __init__(self, region_id: int):
        super().__init__(region_id)

class UKRegionMap(GABMAttributeMap):
    """
    A mapping of RegionIds to Region.

    By default, the map is initialized as follows::

        items: Dict[RegionID, Region] = {
            RegionID.UNKNOWN: Region(RegionID.UNKNOWN, "unknown"),
            RegionID.NORTH_EAST: Region(RegionID.NORTH_EAST, "North East"),
            RegionID.NORTH_WEST: Region(RegionID.NORTH_WEST, "North West"),
            RegionID.YORKSHIRE_AND_THE_HUMBER: Region(RegionID.YORKSHIRE_AND_THE_HUMBER, "Yorkshire and the Humber"),
            RegionID.EAST_MIDLANDS: Region(RegionID.EAST_MIDLANDS, "East Midlands"),
            RegionID.WEST_MIDLANDS: Region(RegionID.WEST_MIDLANDS, "West Midlands"),
            RegionID.EAST_OF_ENGLAND: Region(RegionID.EAST_OF_ENGLAND, "East of England"),
            RegionID.LONDON: Region(RegionID.LONDON, "London"),
            RegionID.SOUTH_EAST: Region(RegionID.SOUTH_EAST, "South East"),
            RegionID.SOUTH_WEST: Region(RegionID.SOUTH_WEST, "South West"),
            RegionID.WALES: Region(RegionID.WALES, "Wales"),
            RegionID.SCOTLAND: Region(RegionID.SCOTLAND, "Scotland"),
            RegionID.NORTHERN_IRELAND: Region(RegionID.NORTHERN_IRELAND, "Northern Ireland"),
            RegionID.NON_UK: Region(RegionID.NON_UK, "Non UK")
        }
        super().__init__(items)
    """
    def __init__(self):
        """
        Initialize.
        """
        items: Dict[RegionID, Region] = {
            RegionID.UNKNOWN: Region(RegionID.UNKNOWN, "unknown"),
            RegionID.NORTH_EAST: Region(RegionID.NORTH_EAST, "North East"),
            RegionID.NORTH_WEST: Region(RegionID.NORTH_WEST, "North West"),
            RegionID.YORKSHIRE_AND_THE_HUMBER: Region(RegionID.YORKSHIRE_AND_THE_HUMBER, "Yorkshire and the Humber"),
            RegionID.EAST_MIDLANDS: Region(RegionID.EAST_MIDLANDS, "East Midlands"),
            RegionID.WEST_MIDLANDS: Region(RegionID.WEST_MIDLANDS, "West Midlands"),
            RegionID.EAST_OF_ENGLAND: Region(RegionID.EAST_OF_ENGLAND, "East of England"),
            RegionID.LONDON: Region(RegionID.LONDON, "London"),
            RegionID.SOUTH_EAST: Region(RegionID.SOUTH_EAST, "South East"),
            RegionID.SOUTH_WEST: Region(RegionID.SOUTH_WEST, "South West"),
            RegionID.WALES: Region(RegionID.WALES, "Wales"),
            RegionID.SCOTLAND: Region(RegionID.SCOTLAND, "Scotland"),
            RegionID.NORTHERN_IRELAND: Region(RegionID.NORTHERN_IRELAND, "Northern Ireland"),
            RegionID.NON_UK: Region(RegionID.NON_UK, "Non UK")
        }
        super().__init__(items)