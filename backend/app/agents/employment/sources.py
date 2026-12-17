
from datetime import datetime, timezone


EMPLOYMENT_SOURCES = {
    "mohre": {
        "name": "Ministry of Human Resources and Emiratisation",
        "url": "https://www.mohre.gov.ae/",
        "authority": "Federal Government",
        "scenarios": [
            "job_search",
            "job_offer",
            "work_permit",
            "employment_contract",
        ],
    },
    "uae_government": {
        "name": "UAE Government Portal",
        "url": "https://u.ae/",
        "authority": "Federal Government",
        "scenarios": [
            "job_search",
            "job_offer",
            "work_permit",
            "employment_contract",
            "freelance",
            "remote_work",
        ],
    },
    "mohre_services": {
        "name": "MOHRE Digital Services",
        "url": "https://www.mohre.gov.ae/en/services",
        "authority": "Federal Government",
        "scenarios": [
            "job_offer",
            "work_permit",
            "employment_contract",
        ],
    },
}


def get_employment_sources(
    scenario: str,
) -> list[dict[str, str]]:
    sources = []

    for source_id, source in EMPLOYMENT_SOURCES.items():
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
