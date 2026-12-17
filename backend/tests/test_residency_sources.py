
from app.agents.residency_visa.sources import (
    RESIDENCY_SOURCES,
    UAE_EMIRATES,
    get_residency_sources,
    get_source_by_id,
)


def test_residency_sources_are_registered():
    assert len(RESIDENCY_SOURCES) >= 8


def test_all_sources_have_required_metadata():
    for source in RESIDENCY_SOURCES:
        assert source.source_id
        assert source.title
        assert source.authority
        assert source.url.startswith("https://")
        assert source.scope
        assert source.emirates


def test_all_seven_emirates_are_defined():
    assert len(UAE_EMIRATES) == 7


def test_dubai_filter_includes_federal_and_local_sources():
    sources = get_residency_sources("Dubai")
    source_ids = {source.source_id for source in sources}

    assert "dubai_residency_services" in source_ids
    assert "uae_work_residence" in source_ids
    assert "uae_family_residence" in source_ids


def test_dubai_filter_excludes_dubai_only_source_for_other_emirate():
    sources = get_residency_sources("Abu Dhabi")
    source_ids = {source.source_id for source in sources}

    assert "dubai_residency_services" not in source_ids
    assert "uae_work_residence" in source_ids


def test_unknown_source_returns_none():
    assert get_source_by_id("unknown_source") is None


def test_source_can_be_found_by_id():
    source = get_source_by_id("uae_family_residence")

    assert source is not None
    assert source.authority == "UAE Government / ICP"
