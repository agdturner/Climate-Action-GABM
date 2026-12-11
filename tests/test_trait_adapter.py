"""Tests for the CAG trait vocabulary and compatibility shim."""

from gabm.abm.attributes.trait import Trait, TraitTopicID

import cag.abm.attributes.narratives as narratives_shim
import cag.abm.attributes.trait as trait_module

from cag.abm.attributes.trait import (
    CONFORMTRAD_TRAIT_TOPIC_ID,
    EDO_TRAIT_TOPIC_ID,
    OPENNESS_TRAIT_TOPIC_ID,
    RWA_TRAIT_TOPIC_ID,
    SDO_TRAIT_TOPIC_ID,
    SELFENH_TRAIT_TOPIC_ID,
    SELFTRANSC_TRAIT_TOPIC_ID,
    HIGH,
    LOW,
    MODERATE,
    UNKNOWN,
    build_trait_profile,
    level_to_trait,
    SelfTranscMap,
)


def test_level_to_trait_maps_value_and_description():
    trait = level_to_trait(
        trait_topic_id=SELFTRANSC_TRAIT_TOPIC_ID,
        level_id=HIGH,
        level_map=SelfTranscMap,
    )
    assert isinstance(trait, Trait)
    assert trait.id == SELFTRANSC_TRAIT_TOPIC_ID
    assert trait.value == HIGH.id
    assert trait.get_description() == SelfTranscMap.get(HIGH).description


def test_level_to_trait_falls_back_to_unknown_for_unmapped_level():
    trait = level_to_trait(
        trait_topic_id=SELFTRANSC_TRAIT_TOPIC_ID,
        level_id=999,
        level_map=SelfTranscMap,
    )
    assert trait.value == 999
    assert trait.get_description() == SelfTranscMap.get(UNKNOWN).description


def test_build_trait_profile_emits_all_expected_topics():
    profile = build_trait_profile(
        selftransc_id=LOW,
        selfenh_id=HIGH,
        openness_id=MODERATE,
        conformtrad_id=LOW,
        sdo_id=HIGH,
        edo_id=MODERATE,
        rwa_id=LOW,
    )
    assert set(profile.keys()) == {
        SELFTRANSC_TRAIT_TOPIC_ID,
        SELFENH_TRAIT_TOPIC_ID,
        OPENNESS_TRAIT_TOPIC_ID,
        CONFORMTRAD_TRAIT_TOPIC_ID,
        SDO_TRAIT_TOPIC_ID,
        EDO_TRAIT_TOPIC_ID,
        RWA_TRAIT_TOPIC_ID,
    }
    for topic_id, trait in profile.items():
        assert isinstance(topic_id, TraitTopicID)
        assert isinstance(trait, Trait)
        assert trait.id == topic_id


def test_narratives_shim_reexports_trait_symbols():
    assert narratives_shim.build_trait_profile is trait_module.build_trait_profile
    assert narratives_shim.SelfTranscMap is trait_module.SelfTranscMap
    assert narratives_shim.SelftranscMap is trait_module.SelftranscMap
