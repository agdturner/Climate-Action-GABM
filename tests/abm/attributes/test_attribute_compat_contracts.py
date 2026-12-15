"""Compatibility contracts for CAG-to-GABM attribute ID adapters."""

import pytest

from gabm.abm.attributes.education import EducationID as GABMEducationID
from gabm.abm.attributes.income import IncomeID as GABMIncomeID
from gabm.abm.attributes.region import RegionID as GABMRegionID

from cag.abm.attributes.education import EducationID as SurveyEducationID
from cag.abm.attributes.income import IncomeID as SurveyIncomeID
from cag.abm.attributes.mapping import (
    to_gabm_education_id,
    to_gabm_income_id,
    to_gabm_region_id,
)
from cag.abm.attributes.region import RegionID as SurveyRegionID


@pytest.mark.parametrize(
    ("survey_id", "expected"),
    [
        (SurveyEducationID.UNKNOWN, GABMEducationID.UNKNOWN),
        (SurveyEducationID.NO_FORMAL_QUALIFICATIONS, GABMEducationID.PRIMARY),
        (SurveyEducationID.GCE_A_LEVEL_OR_HIGHER_CERTIFICATE, GABMEducationID.COLLEGE),
        (SurveyEducationID.UNIVERSITY_OR_CNAA_FIRST_DEGREE, GABMEducationID.UNIVERSITY),
        (SurveyEducationID.UNIVERSITY_OR_CNAA_HIGHER_DEGREE, GABMEducationID.DOCTORATE),
    ],
)
def test_to_gabm_education_id_maps_expected_anchor_levels(survey_id, expected):
    assert to_gabm_education_id(survey_id) == expected
    assert to_gabm_education_id(survey_id.id) == expected


@pytest.mark.parametrize(
    "survey_id",
    [value for name, value in vars(SurveyEducationID).items() if isinstance(value, SurveyEducationID)],
)
def test_to_gabm_education_id_maps_every_declared_survey_constant(survey_id):
    mapped = to_gabm_education_id(survey_id)
    assert isinstance(mapped, GABMEducationID)
    assert mapped != GABMEducationID.UNKNOWN or survey_id == SurveyEducationID.UNKNOWN


@pytest.mark.parametrize(
    ("survey_id", "expected"),
    [
        (SurveyIncomeID.UNKNOWN, GABMIncomeID.UNKNOWN),
        (SurveyIncomeID.UNDER_5000, GABMIncomeID.ZERO_TO_Q1),
        (SurveyIncomeID.BETWEEN_20000_AND_24999, GABMIncomeID.MEDIAN_TO_Q3),
        (SurveyIncomeID.BETWEEN_40000_AND_44999, GABMIncomeID.TOP_10_TO_TOP_1),
        (SurveyIncomeID.OVER_150000, GABMIncomeID.TOP_0_001),
    ],
)
def test_to_gabm_income_id_maps_expected_anchor_levels(survey_id, expected):
    assert to_gabm_income_id(survey_id) == expected
    assert to_gabm_income_id(survey_id.id) == expected


@pytest.mark.parametrize(
    "survey_id",
    [value for name, value in vars(SurveyIncomeID).items() if isinstance(value, SurveyIncomeID)],
)
def test_to_gabm_income_id_maps_every_declared_survey_constant(survey_id):
    mapped = to_gabm_income_id(survey_id)
    assert isinstance(mapped, GABMIncomeID)
    assert mapped != GABMIncomeID.UNKNOWN or survey_id == SurveyIncomeID.UNKNOWN


@pytest.mark.parametrize(
    ("survey_id", "expected"),
    [
        (SurveyRegionID.UNKNOWN, GABMRegionID.UNKNOWN),
        (SurveyRegionID.NORTH_WEST, GABMRegionID.NORTH_WEST),
        (SurveyRegionID.NORTH_EAST, GABMRegionID.NORTH_EAST),
        (SurveyRegionID.EAST_MIDLANDS, GABMRegionID.CENTRAL),
        (SurveyRegionID.SOUTH_EAST, GABMRegionID.SOUTH_EAST),
        (SurveyRegionID.NON_UK, GABMRegionID.UNKNOWN),
    ],
)
def test_to_gabm_region_id_maps_expected_anchor_levels(survey_id, expected):
    assert to_gabm_region_id(survey_id) == expected
    assert to_gabm_region_id(survey_id.id) == expected


@pytest.mark.parametrize(
    "survey_id",
    [value for name, value in vars(SurveyRegionID).items() if isinstance(value, SurveyRegionID)],
)
def test_to_gabm_region_id_maps_every_declared_survey_constant(survey_id):
    mapped = to_gabm_region_id(survey_id)
    assert isinstance(mapped, GABMRegionID)
    if survey_id not in {SurveyRegionID.UNKNOWN, SurveyRegionID.NON_UK}:
        assert mapped != GABMRegionID.UNKNOWN


@pytest.mark.parametrize(
    ("education_id", "income_id", "region_id"),
    [
        (-1, -1, -1),
        (99, 99, 99),
    ],
)
def test_unknown_or_out_of_range_inputs_map_to_unknown(
    education_id, income_id, region_id,
):
    assert to_gabm_education_id(education_id) == GABMEducationID.UNKNOWN
    assert to_gabm_income_id(income_id) == GABMIncomeID.UNKNOWN
    assert to_gabm_region_id(region_id) == GABMRegionID.UNKNOWN
