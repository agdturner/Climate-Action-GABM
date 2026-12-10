"""Tests for the CAG narratives -> GABM trait adapter."""

from gabm.abm.attributes.trait import Trait, TraitTopicID

from cag.abm.attributes.narratives import (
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
    build_narrative_trait_profile,
    narrative_level_to_trait,
    SelftranscMap,
)


def test_narrative_level_to_trait_maps_value_and_description():
    trait = narrative_level_to_trait(
        trait_topic_id=SELFTRANSC_TRAIT_TOPIC_ID,
        level_id=HIGH,
        level_map=SelftranscMap,
    )
    assert isinstance(trait, Trait)
    assert trait.id == SELFTRANSC_TRAIT_TOPIC_ID
    assert trait.value == HIGH.id
    assert trait.get_description() == SelftranscMap.get(HIGH).description


def test_narrative_level_to_trait_falls_back_to_unknown_for_unmapped_level():
    trait = narrative_level_to_trait(
        trait_topic_id=SELFTRANSC_TRAIT_TOPIC_ID,
        level_id=999,
        level_map=SelftranscMap,
    )
    assert trait.value == 999
    assert trait.get_description() == SelftranscMap.get(UNKNOWN).description


def test_build_narrative_trait_profile_emits_all_expected_topics():
    profile = build_narrative_trait_profile(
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
