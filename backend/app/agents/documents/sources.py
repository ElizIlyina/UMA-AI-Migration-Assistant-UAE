from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentSource:
    source_id: str
    title: str
    authority: str
    url: str
    scope: str
    scenarios: tuple[str, ...]


DOCUMENT_SOURCES: tuple[DocumentSource, ...] = (
    DocumentSource(
        source_id="uae_government_documents",
        title="UAE Government Portal",
        authority="UAE Government",
        url="https://u.ae/en",
        scope="General information about government services and documentation in the UAE",
        scenarios=(
            "passport_identity",
            "emirates_id",
            "visa_residency",
            "family_civil",
            "other",
        ),
    ),
    DocumentSource(
        source_id="icp_identity_residency",
        title="Federal Authority for Identity, Citizenship, Customs and Port Security",
        authority="ICP",
        url="https://icp.gov.ae/en/",
        scope="Identity services, Emirates ID, residency and related applications",
        scenarios=(
            "passport_identity",
            "emirates_id",
            "visa_residency",
            "family_civil",
        ),
    ),
    DocumentSource(
        source_id="gdrfa_dubai",
        title="General Directorate of Residency and Foreigners Affairs – Dubai",
        authority="GDRFA Dubai",
        url="https://www.gdrfad.gov.ae/en",
        scope="Dubai residency, entry permits and immigration services",
        scenarios=(
            "visa_residency",
            "family_civil",
            "passport_identity",
        ),
    ),
    DocumentSource(
        source_id="mohre_employment",
        title="Ministry of Human Resources and Emiratisation",
        authority="MOHRE",
        url="https://www.mohre.gov.ae/en",
        scope="Employment contracts, work permits and labour-related services",
        scenarios=(
            "employment",
            "visa_residency",
        ),
    ),
    DocumentSource(
        source_id="mofa_attestation",
        title="Document Attestation Services",
        authority="Ministry of Foreign Affairs",
        url="https://www.mofa.gov.ae/en/services/attestation",
        scope="Attestation of documents for use in the UAE and abroad",
        scenarios=(
            "attestation_legalization",
            "family_civil",
            "education_qualification",
            "employment",
        ),
    ),
    DocumentSource(
        source_id="mohesr_education",
        title="Certificate Recognition Services",
        authority="Ministry of Higher Education and Scientific Research",
        url="https://www.mohesr.gov.ae/en",
        scope="Recognition and verification of higher education qualifications",
        scenarios=(
            "education_qualification",
            "employment",
        ),
    ),
    DocumentSource(
        source_id="dubai_land_department",
        title="Dubai Land Department",
        authority="Dubai Land Department",
        url="https://dubailand.gov.ae/en/",
        scope="Dubai real estate services and tenancy-related procedures",
        scenarios=(
            "housing_tenancy",
        ),
    ),
    DocumentSource(
        source_id="uae_family_services",
        title="UAE Government Social and Family Services",
        authority="UAE Government",
        url="https://u.ae/en/information-and-services/social-affairs",
        scope="General information about family and social services",
        scenarios=(
            "family_civil",
        ),
    ),
)


def get_sources_for_scenario(
    scenario: str,
) -> list[DocumentSource]:
    """Return registered sources relevant to a document scenario."""

    return [
        source
        for source in DOCUMENT_SOURCES
        if scenario in source.scenarios
    ]