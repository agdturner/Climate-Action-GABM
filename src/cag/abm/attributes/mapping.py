"""Adapters from CAG survey codebooks to coarse GABM codebooks."""

from __future__ import annotations

import logging

from gabm.abm.attributes.education import EducationID as GABMEducationID
from gabm.abm.attributes.income import IncomeID as GABMIncomeID
from gabm.abm.attributes.region import RegionID as GABMRegionID

from cag.abm.attributes.education import EducationID as SurveyEducationID
from cag.abm.attributes.income import IncomeID as SurveyIncomeID
from cag.abm.attributes.region import RegionID as SurveyRegionID

logger = logging.getLogger(__name__)

_EDUCATION_TO_GABM: dict[int, GABMEducationID] = {
    SurveyEducationID.UNKNOWN.id: GABMEducationID.UNKNOWN,
    SurveyEducationID.NO_FORMAL_QUALIFICATIONS.id: GABMEducationID.PRIMARY,
    SurveyEducationID.YOUTH_TRAINING_CERTIFICATE.id: GABMEducationID.SECONDARY,
    SurveyEducationID.RECOGNISED_TRADE_APPRENTICESHIP.id: GABMEducationID.SECONDARY,
    SurveyEducationID.CLERICAL_AND_COMMERCIAL.id: GABMEducationID.SECONDARY,
    SurveyEducationID.CITY_AND_GUILDS_CERTIFICATE.id: GABMEducationID.SECONDARY,
    SurveyEducationID.CITY_AND_GUILDS_CERTIFICATE_ADVANCED.id: GABMEducationID.COLLEGE,
    SurveyEducationID.ONC.id: GABMEducationID.COLLEGE,
    SurveyEducationID.CSE_GRADES_2_5.id: GABMEducationID.SECONDARY,
    SurveyEducationID.CSE_GRADE_1_GCE_O_LEVEL_GCSE_SCHOOL_CERTIFICATE.id: GABMEducationID.SECONDARY,
    SurveyEducationID.SCOTTISH_ORDINARY_LOWER_CERTIFICATE.id: GABMEducationID.SECONDARY,
    SurveyEducationID.GCE_A_LEVEL_OR_HIGHER_CERTIFICATE.id: GABMEducationID.COLLEGE,
    SurveyEducationID.SCOTTISH_HIGHER_CERTIFICATE.id: GABMEducationID.COLLEGE,
    SurveyEducationID.NURSING_QUALIFICATION.id: GABMEducationID.COLLEGE,
    SurveyEducationID.TEACHING_QUALIFICATION.id: GABMEducationID.COLLEGE,
    SurveyEducationID.UNIVERSITY_DIPLOMA.id: GABMEducationID.UNIVERSITY,
    SurveyEducationID.UNIVERSITY_OR_CNAA_FIRST_DEGREE.id: GABMEducationID.UNIVERSITY,
    SurveyEducationID.UNIVERSITY_OR_CNAA_HIGHER_DEGREE.id: GABMEducationID.DOCTORATE,
    SurveyEducationID.OTHER_TECHNICAL_PROFESSIONAL_OR_HIGHER_QUALIFICATION.id: GABMEducationID.COLLEGE,
}

_INCOME_TO_GABM: dict[int, GABMIncomeID] = {
    SurveyIncomeID.UNKNOWN.id: GABMIncomeID.UNKNOWN,
    SurveyIncomeID.UNDER_5000.id: GABMIncomeID.ZERO_TO_Q1,
    SurveyIncomeID.BETWEEN_5000_AND_9999.id: GABMIncomeID.ZERO_TO_Q1,
    SurveyIncomeID.BETWEEN_10000_AND_14999.id: GABMIncomeID.Q1_TO_MEDIAN,
    SurveyIncomeID.BETWEEN_15000_AND_19999.id: GABMIncomeID.Q1_TO_MEDIAN,
    SurveyIncomeID.BETWEEN_20000_AND_24999.id: GABMIncomeID.MEDIAN_TO_Q3,
    SurveyIncomeID.BETWEEN_25000_AND_29999.id: GABMIncomeID.MEDIAN_TO_Q3,
    SurveyIncomeID.BETWEEN_30000_AND_34999.id: GABMIncomeID.Q3_TO_TOP_10,
    SurveyIncomeID.BETWEEN_35000_AND_39999.id: GABMIncomeID.Q3_TO_TOP_10,
    SurveyIncomeID.BETWEEN_40000_AND_44999.id: GABMIncomeID.TOP_10_TO_TOP_1,
    SurveyIncomeID.BETWEEN_45000_AND_49999.id: GABMIncomeID.TOP_10_TO_TOP_1,
    SurveyIncomeID.BETWEEN_50000_AND_59999.id: GABMIncomeID.TOP_1_TO_TOP_0_1,
    SurveyIncomeID.BETWEEN_60000_AND_69999.id: GABMIncomeID.TOP_0_1_TO_TOP_0_01,
    SurveyIncomeID.BETWEEN_70000_AND_99999.id: GABMIncomeID.TOP_0_01_TO_TOP_0_001,
    SurveyIncomeID.BETWEEN_100000_AND_149999.id: GABMIncomeID.TOP_0_001,
    SurveyIncomeID.OVER_150000.id: GABMIncomeID.TOP_0_001,
}

_REGION_TO_GABM: dict[int, GABMRegionID] = {
    SurveyRegionID.UNKNOWN.id: GABMRegionID.UNKNOWN,
    SurveyRegionID.NORTH_EAST.id: GABMRegionID.NORTH_EAST,
    SurveyRegionID.NORTH_WEST.id: GABMRegionID.NORTH_WEST,
    SurveyRegionID.YORKSHIRE_AND_THE_HUMBER.id: GABMRegionID.NORTH,
    SurveyRegionID.EAST_MIDLANDS.id: GABMRegionID.CENTRAL,
    SurveyRegionID.WEST_MIDLANDS.id: GABMRegionID.WEST,
    SurveyRegionID.EAST_OF_ENGLAND.id: GABMRegionID.EAST,
    SurveyRegionID.LONDON.id: GABMRegionID.SOUTH_EAST,
    SurveyRegionID.SOUTH_EAST.id: GABMRegionID.SOUTH_EAST,
    SurveyRegionID.SOUTH_WEST.id: GABMRegionID.SOUTH_WEST,
    SurveyRegionID.WALES.id: GABMRegionID.WEST,
    SurveyRegionID.SCOTLAND.id: GABMRegionID.NORTH,
    SurveyRegionID.NORTHERN_IRELAND.id: GABMRegionID.WEST,
    SurveyRegionID.NON_UK.id: GABMRegionID.UNKNOWN,
}


def _ordinal(value: SurveyEducationID | SurveyIncomeID | SurveyRegionID | int) -> int:
    if isinstance(value, int):
        return value
    return value.id


def to_gabm_education_id(value: SurveyEducationID | int) -> GABMEducationID:
    """Map a CAG survey education level into the coarse GABM education bands."""
    ordinal = _ordinal(value)
    if ordinal not in _EDUCATION_TO_GABM:
        logger.debug("Unknown survey education ordinal %s; mapping to UNKNOWN", ordinal)
    return _EDUCATION_TO_GABM.get(ordinal, GABMEducationID.UNKNOWN)


def to_gabm_income_id(value: SurveyIncomeID | int) -> GABMIncomeID:
    """Map a CAG survey income band into the coarse GABM income bands."""
    ordinal = _ordinal(value)
    if ordinal not in _INCOME_TO_GABM:
        logger.debug("Unknown survey income ordinal %s; mapping to UNKNOWN", ordinal)
    return _INCOME_TO_GABM.get(ordinal, GABMIncomeID.UNKNOWN)


def to_gabm_region_id(value: SurveyRegionID | int) -> GABMRegionID:
    """Map a CAG UK-focused region into the coarse GABM generic region grid."""
    ordinal = _ordinal(value)
    if ordinal not in _REGION_TO_GABM:
        logger.debug("Unknown survey region ordinal %s; mapping to UNKNOWN", ordinal)
    return _REGION_TO_GABM.get(ordinal, GABMRegionID.UNKNOWN)
