"""Survey codebooks reuse GABM machinery without modifying its codebooks."""

import hashlib
import json
import subprocess
import sys

import pytest

from gabm.abm.attribute import GABMAttributeID, GABMAttributeMap
from gabm.abm.attributes.income import IncomeID as GenericIncomeID
from gabm.abm.attributes.region import RegionID as GenericRegionID

from cag.abm.attributes.education import (
    EDUCATION_DESCRIPTIONS,
    EducationID,
    ensure_education_descriptions,
)
from cag.abm.attributes.ethnicity import (
    ETHNICITY_DESCRIPTIONS,
    EthnicityID,
    ensure_ethnicity_descriptions,
)
from cag.abm.attributes.family import (
    FAMILY_DESCRIPTIONS,
    FamilyID,
    ensure_family_descriptions,
)
from cag.abm.attributes.income import (
    INCOME_DESCRIPTIONS,
    IncomeID,
    ensure_income_descriptions,
)
from cag.abm.attributes.politics import (
    POLITICS_DESCRIPTIONS,
    PoliticsID,
    SurveyPoliticsMap,
)
from cag.abm.attributes.region import (
    REGION_DESCRIPTIONS,
    RegionID,
    UKRegionMap,
)


def test_survey_education_descriptions_cover_declared_ids():
    assert list(EDUCATION_DESCRIPTIONS) == list(EducationID)
    undefined = EducationID(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert undefined not in EDUCATION_DESCRIPTIONS


def test_education_descriptions_default_to_module_catalog():
    assert ensure_education_descriptions() is EDUCATION_DESCRIPTIONS


def test_education_descriptions_support_custom_mapping():
    custom = dict(EDUCATION_DESCRIPTIONS)
    custom[EducationID.NO_FORMAL_QUALIFICATIONS] = "custom value"
    assert ensure_education_descriptions(custom)[EducationID.NO_FORMAL_QUALIFICATIONS] == "custom value"


def test_survey_ethnicity_descriptions_cover_declared_ids():
    assert list(ETHNICITY_DESCRIPTIONS) == list(EthnicityID)
    undefined = EthnicityID(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert undefined not in ETHNICITY_DESCRIPTIONS


def test_ethnicity_descriptions_default_to_module_catalog():
    assert ensure_ethnicity_descriptions() is ETHNICITY_DESCRIPTIONS


def test_ethnicity_descriptions_support_custom_mapping():
    custom = dict(ETHNICITY_DESCRIPTIONS)
    custom[EthnicityID.WHITE] = "custom ethnicity"
    assert ensure_ethnicity_descriptions(custom)[EthnicityID.WHITE] == "custom ethnicity"


def test_survey_family_descriptions_cover_declared_ids():
    assert list(FAMILY_DESCRIPTIONS) == list(FamilyID)
    undefined = FamilyID(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert undefined not in FAMILY_DESCRIPTIONS


def test_family_descriptions_default_to_module_catalog():
    assert ensure_family_descriptions() is FAMILY_DESCRIPTIONS


def test_family_descriptions_support_custom_mapping():
    custom = dict(FAMILY_DESCRIPTIONS)
    custom[FamilyID.PARENT] = "custom family"
    assert ensure_family_descriptions(custom)[FamilyID.PARENT] == "custom family"


def test_survey_income_descriptions_cover_declared_ids():
    assert list(INCOME_DESCRIPTIONS) == list(IncomeID)
    undefined = IncomeID(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert undefined not in INCOME_DESCRIPTIONS


def test_income_descriptions_default_to_module_catalog():
    assert ensure_income_descriptions() is INCOME_DESCRIPTIONS


def test_income_descriptions_support_custom_mapping():
    custom = dict(INCOME_DESCRIPTIONS)
    custom[IncomeID.UNDER_5000] = "custom income"
    assert ensure_income_descriptions(custom)[IncomeID.UNDER_5000] == "custom income"


@pytest.mark.parametrize(
    ("id_type", "catalog", "map_type"),
    [
        (RegionID, REGION_DESCRIPTIONS, UKRegionMap),
        (PoliticsID, POLITICS_DESCRIPTIONS, SurveyPoliticsMap),
    ],
)
def test_survey_description_catalogs_cover_declared_ids(id_type, catalog, map_type):
    assert list(catalog) == list(id_type)
    codebook = map_type()
    assert [
        (key, value.description) for key, value in codebook.items()
    ] == list(catalog.items())


@pytest.mark.parametrize(
    ("id_type", "generic_id_type", "map_type", "size", "fingerprint"),
    [
        (RegionID, GenericRegionID, UKRegionMap, 14,
         "04d7416e607b5265e6bbef79e327ab8ccc62a960a3ac8d6675600e824f089dda"),
    ],
)
def test_survey_codebook_preserves_exact_codes_descriptions_and_order(
    id_type, generic_id_type, map_type, size, fingerprint,
):
    codebook = map_type()
    assert isinstance(codebook, GABMAttributeMap)
    assert issubclass(id_type, GABMAttributeID)
    assert id_type is not generic_id_type
    entries = [
        (key.id, attribute.id.id, attribute.description)
        for key, attribute in codebook.items()
    ]
    assert len(entries) == size
    assert hashlib.sha256(json.dumps(entries, ensure_ascii=True).encode()).hexdigest() == fingerprint
    for key, attribute in codebook.items():
        assert type(key) is id_type
        assert attribute.id is key
        assert codebook[id_type(key.id)] is attribute
        assert codebook.get(generic_id_type(key.id)) is None
        assert key != generic_id_type(key.id)
        assert generic_id_type(key.id) != key
        assert str(key) == f"{id_type.__name__}({key.id})"


def test_income_codebook_preserves_exact_codes_descriptions_and_order():
    assert issubclass(IncomeID, GABMAttributeID)
    assert IncomeID is not GenericIncomeID
    entries = [(key.id, description) for key, description in INCOME_DESCRIPTIONS.items()]
    assert len(entries) == 16
    for key in INCOME_DESCRIPTIONS:
        assert type(key) is IncomeID
        assert IncomeID(key.id) is key
        assert INCOME_DESCRIPTIONS[IncomeID(key.id)] == INCOME_DESCRIPTIONS[key]
        assert GenericIncomeID(key.id) != key
        assert key != GenericIncomeID(key.id)
        assert str(key) == f"{IncomeID.__name__}({key.id})"


@pytest.mark.parametrize("cag_first", [False, True])
def test_cag_and_gabm_codebooks_coexist_independently_of_import_order(cag_first):
    script = """
import importlib
import json
import pathlib
import sys
from gabm.abm.attribute import GABMAttributeID
sys.path.insert(0, str(pathlib.Path.cwd() / "src"))

def snapshot(module, id_name, source_name, source_kind):
    id_type = getattr(module, id_name)
    constants = {
        name: value.id for name, value in vars(id_type).items()
        if isinstance(value, GABMAttributeID)
    }
    if source_kind == "map":
        entries = [
            (key.id, attribute.id.id, attribute.description)
            for key, attribute in getattr(module, source_name)().items()
        ]
    else:
        entries = [
            (key.id, description)
            for key, description in getattr(module, source_name).items()
        ]
    return constants, entries

specs = [
    ("education", "EducationID", "EDUCATION_DESCRIPTIONS", "descriptions"),
    ("income", "IncomeID", "INCOME_DESCRIPTIONS", "descriptions"),
    ("region", "RegionID", "RegionMap", "map"),
]
mode = sys.argv[1]
before = {}
for name, id_name, source_name, source_kind in specs:
    if mode == "before":
        if mode == "after":
            importlib.import_module("cag.abm.attributes." + name)
    module = importlib.import_module("gabm.abm.attributes." + name)
    before[name] = snapshot(module, id_name, source_name, source_kind)
    original_constants = {
        key: value for key, value in vars(getattr(module, id_name)).items()
        if isinstance(value, GABMAttributeID)
    }
    existing_source = getattr(module, source_name)
    existing_map = existing_source() if source_kind == "map" else dict(existing_source)
    importlib.import_module("cag.abm.attributes." + name)
    assert snapshot(module, id_name, source_name, source_kind) == before[name]
    for key, value in original_constants.items():
        assert getattr(getattr(module, id_name), key) is value
    if source_kind == "map":
        for key, attribute in existing_map.items():
            assert getattr(module, source_name)()[key].description == attribute.description
    else:
        assert dict(getattr(module, source_name)) == existing_map
print(json.dumps(before, sort_keys=True))
"""
    actual = subprocess.run(
        [sys.executable, "-c", script, "before" if cag_first else "after"],
        capture_output=True, text=True, check=True,
    )
    baseline = subprocess.run(
        [sys.executable, "-c", script, "baseline"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(actual.stdout) == json.loads(baseline.stdout)
