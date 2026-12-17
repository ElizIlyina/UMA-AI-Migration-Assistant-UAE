
from datetime import datetime, timezone


HOUSING_SOURCES = {
    "uae_housing": {
        "name": "UAE Government Portal",
        "url": "https://u.ae/en/information-and-services/housing",
        "authority": "UAE Government",
        "scenarios": [
            "rent",
            "buy",
            "temporary_accommodation",
        ],
    },
    "dubai_land_department": {
        "name": "Dubai Land Department",
        "url": "https://dubailand.gov.ae/",
        "authority": "Dubai Land Department",
        "scenarios": [
            "rent",
            "buy",
        ],
    },
    "dubai_rest": {
        "name": "Dubai REST",
        "url": "https://dubailand.gov.ae/en/eservices/",
        "authority": "Dubai Land Department",
        "scenarios": [
            "rent",
            "buy",
        ],
    },
    "ejari": {
        "name": "Ejari",
        "url": "https://dubailand.gov.ae/en/eservices/ejari/",
        "authority": "Dubai Land Department",
        "scenarios": [
            "rent",
        ],
    },
    "dewa": {
        "name": "Dubai Electricity and Water Authority",
        "url": "https://www.dewa.gov.ae/",
        "authority": "DEWA",
        "scenarios": [
            "rent",
            "buy",
        ],
    },
}


def get_housing_sources(
    scenario: str,
) -> list[dict[str, str]]:
    sources = []

    for source_id, source in HOUSING_SOURCES.items():
        if scenario in source["scenarios"]:
            sources.append({
                "id": source_id,
                "name": source["name"],
                "url": source["url"],
                "authority": source["authority"],
            })

    return sources


def get_source_registry_checked_at():
    return datetime.now(timezone.utc)
