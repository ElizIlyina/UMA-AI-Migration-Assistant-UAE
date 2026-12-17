
from dataclasses import dataclass


@dataclass(frozen=True)
class OfficialSource:
    source_id: str
    title: str
    authority: str
    url: str
    scope: str
    emirates: tuple[str, ...]
    source_type: str = "official_government"
    requires_freshness_check: bool = True


UAE_EMIRATES = (
    "Abu Dhabi",
    "Ajman",
    "Dubai",
    "Fujairah",
    "Ras Al Khaimah",
    "Sharjah",
    "Umm Al Quwain",
)


RESIDENCY_SOURCES: tuple[OfficialSource, ...] = (
    OfficialSource(
        source_id="uae_residence_visa_types",
        title="Types of visas and residence visas",
        authority="UAE Government",
        url="https://u.ae/en/information-and-services/visa-and-emirates-id/residence-visas",
        scope="Overview of UAE residence visa categories",
        emirates=UAE_EMIRATES,
    ),
    OfficialSource(
        source_id="uae_work_residence",
        title="Residence visa for working in the UAE",
        authority="UAE Government",
        url="https://u.ae/en/information-and-services/visa-and-emirates-id/residence-visas/residence-visa-for-working-in-the-uae",
        scope="Standard employment residence and Green Visa for work",
        emirates=UAE_EMIRATES,
    ),
    OfficialSource(
        source_id="uae_family_residence",
        title="Residence visa for family members",
        authority="UAE Government / ICP",
        url="https://u.ae/en/information-and-services/visa-and-emirates-id/residence-visas/residence-visa-for-family-members",
        scope="Family sponsorship and dependent residence",
        emirates=UAE_EMIRATES,
    ),
    OfficialSource(
        source_id="uae_business_green_visa",
        title="Residence visa for doing business in the UAE",
        authority="UAE Government / ICP",
        url="https://u.ae/en/information-and-services/visa-and-emirates-id/residence-visas/residence-visa-for-doing-business-in-the-uae",
        scope="Investor, business partner and Green Visa categories",
        emirates=UAE_EMIRATES,
    ),
    OfficialSource(
        source_id="uae_golden_visa",
        title="Golden Visa",
        authority="UAE Government / ICP",
        url="https://u.ae/en/information-and-services/visa-and-emirates-id/residence-visas/golden-visa",
        scope="Golden residence categories and eligibility conditions",
        emirates=UAE_EMIRATES,
    ),
    OfficialSource(
        source_id="uae_residence_general_rules",
        title="General provisions for the residence visa",
        authority="UAE Government / ICP",
        url="https://u.ae/en/information-and-services/visa-and-emirates-id/Visa-information/general-provisions-for-the-residence-visa",
        scope="Validity, medical fitness, documents, renewal and cancellation",
        emirates=UAE_EMIRATES,
    ),
    OfficialSource(
        source_id="dubai_residency_services",
        title="Residency, Passport and National ID",
        authority="Dubai Government / GDRFA",
        url="https://www.dubai.ae/web/dubai.ae/residency-",
        scope="Dubai-specific residency authorities and service routing",
        emirates=("Dubai",),
    ),
    OfficialSource(
        source_id="uae_foreigners_residence_regulations",
        title="Executive Regulations on Entry and Residence of Foreigners",
        authority="UAE Legislation",
        url="https://uaelegislation.gov.ae/en/legislations/1601/download",
        scope="Federal legal framework for entry and residence",
        emirates=UAE_EMIRATES,
    ),
)


def get_residency_sources(
    target_emirate: str | None = None,
) -> list[OfficialSource]:
    if not target_emirate:
        return list(RESIDENCY_SOURCES)

    normalized_emirate = target_emirate.strip().casefold()

    return [
        source
        for source in RESIDENCY_SOURCES
        if any(
            emirate.casefold() == normalized_emirate
            for emirate in source.emirates
        )
    ]


def get_source_by_id(source_id: str) -> OfficialSource | None:
    return next(
        (
            source
            for source in RESIDENCY_SOURCES
            if source.source_id == source_id
        ),
        None,
    )
