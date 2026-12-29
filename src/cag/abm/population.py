"""CAG-specific construction of citizens from survey respondent rows."""

import pandas as pd

from gabm.abm.attributes.gender import GenderID

from cag.abm.agent import SurveyedCitizen
from cag.abm.environment import SurveyedNation
from cag.abm.attributes.education import EducationID
from cag.abm.attributes.ethnicity import EthnicityID
from cag.abm.attributes.family import FamilyID
from cag.abm.attributes.income import IncomeID
from cag.abm.attributes.survey_constructs import rescale_1_6, rescale_1_7
from cag.abm.attributes.politics import PoliticsID
from cag.abm.attributes.region import RegionID
from cag.abm.democracy.elections.brexit import BrexitVoteID
from cag.abm.democracy.elections.ukge2019 import UKGE2019VoteID


_ENUM_FIELD_SPECS = (
    ("region_id", "tprofile_GOR", RegionID),
    ("education_id", "profile_education_level", EducationID),
    ("income_id", "tprofile_gross_household", IncomeID),
    ("ethnicity_id", "ethnicity_R", EthnicityID),
    ("ukge2019_vote_id", "Vote2019R", UKGE2019VoteID),
    ("brexit_vote_id", "pastvote_EURef", BrexitVoteID),
    ("politics_id", "Political_Left_Right", PoliticsID),
)

_SURVEY_CONSTRUCT_SPECS = (
    ("selftransc_id", "Selftransc_Val", rescale_1_6),
    ("selfenh_id", "Selfenh_Values", rescale_1_6),
    ("openness_id", "Openness", rescale_1_6),
    ("conformtrad_id", "ConformTrad", rescale_1_6),
    ("sdo_id", "SDO", rescale_1_7),
    ("edo_id", "EDO", rescale_1_7),
    ("rwa_id", "RWA", rescale_1_6),
)


def _row_int(row: pd.Series, column: str, default: int = 0) -> int:
    """Read one row value and coerce to int using existing defaults/rules."""
    return int(row.get(column, default))


def citizen_from_survey_row(
    row: pd.Series, *, environment: SurveyedNation, year: int,
) -> SurveyedCitizen:
    """Convert one row without filtering, sampling, or registering the citizen.

    Retains the supplied Series as original survey data. Missing columns use
    the historical defaults; invalid present values propagate conversion errors.
    """
    survey_citizen_kwargs = {
        "agent_id": row.get("ID", None),
        "environment": environment,
        "year_of_birth": year - _row_int(row, "age"),
        "gender_id": (
            GenderID.MALE if _row_int(row, "male_dummy") == 1 else GenderID.FEMALE
        ),
        "family_id": (
            FamilyID.PARENT
            if _row_int(row, "parent_dummy") == 1
            else FamilyID.NOT_PARENT
        ),
        "original_survey_data": row,
    }

    for field_name, column_name, enum_type in _ENUM_FIELD_SPECS:
        survey_citizen_kwargs[field_name] = enum_type(_row_int(row, column_name))
    for field_name, column_name, converter in _SURVEY_CONSTRUCT_SPECS:
        survey_citizen_kwargs[field_name] = converter(_row_int(row, column_name))

    return SurveyedCitizen(**survey_citizen_kwargs)
