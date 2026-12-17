
from datetime import datetime, timezone


GOVERNMENT_SOURCES = {
    "icp": {
        "name": "Federal Authority for Identity, Citizenship, Customs and Port Security (ICP)",
        "url": "https://icp.gov.ae/",
        "authority": "Federal Government",
        "scenarios": ["residency_visa", "general"],
    },
    "gdrfa": {
        "name": "General Directorate of Identity and Foreigners Affairs – Dubai",
        "url": "https://www.gdrfad.gov.ae/",
        "authority": "Dubai Government",
        "scenarios": ["residency_visa"],
    },
    "mohre": {
        "name": "Ministry of Human Resources and Emiratisation (MOHRE)",
        "url": "https://www.mohre.gov.ae/",
        "authority": "Federal Government",
        "scenarios": ["work_employment"],
    },
    "mofa": {
        "name": "Ministry of Foreign Affairs (MOFA)",
        "url": "https://www.mofa.gov.ae/",
        "authority": "Federal Government",
        "scenarios": ["document_attestation"],
    },
    "dubai_land": {
        "name": "Dubai Land Department",
        "url": "https://dubailand.gov.ae/",
        "authority": "Dubai Government",
        "scenarios": ["housing_tenancy"],
    },
    "dha": {
        "name": "Dubai Health Authority (DHA)",
        "url": "https://www.dha.gov.ae/",
        "authority": "Dubai Government",
        "scenarios": ["healthcare"],
    },
    "mohap": {
        "name": "Ministry of Health and Prevention (MOHAP)",
        "url": "https://mohap.gov.ae/",
        "authority": "Federal Government",
        "scenarios": ["healthcare"],
    },
    "det": {
        "name": "Dubai Department of Economy and Tourism (DET)",
        "url": "https://www.dubaidet.gov.ae/",
        "authority": "Dubai Government",
        "scenarios": ["business"],
    },
    "mohesr": {
        "name": "Ministry of Higher Education and Scientific Research",
        "url": "https://www.mohesr.gov.ae/",
        "authority": "Federal Government",
        "scenarios": ["education"],
    },
    "uae_portal": {
        "name": "UAE Government Portal",
        "url": "https://u.ae/",
        "authority": "Federal Government",
        "scenarios": ["general"],
    },
}


def get_government_sources(
    scenario: str,
    target_emirate: str,
) -> list[dict[str, str]]:
    sources = []

    for source_id, source in GOVERNMENT_SOURCES.items():
        if scenario not in source["scenarios"]:
            continue

        # Dubai-specific authorities are not recommended for other emirates.
        if (
            target_emirate.casefold() != "dubai"
            and source["authority"] == "Dubai Government"
        ):
            continue

        sources.append({
            "id": source_id,
            "name": source["name"],
            "url": source["url"],
            "authority": source["authority"],
        })

    return sources


def get_source_registry_checked_at():
    return datetime.now(timezone.utc)
