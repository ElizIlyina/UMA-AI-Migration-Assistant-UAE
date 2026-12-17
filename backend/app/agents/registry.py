
from dataclasses import dataclass


@dataclass(frozen=True)
class AgentDefinition:
    name: str
    description: str
    keywords: tuple[str, ...]


AGENTS: tuple[AgentDefinition, ...] = (
    AgentDefinition(
        name="residency_visa",
        description="UAE residency permits, visas and entry requirements",
        keywords=(
            # English
            "visa", "visas", "residency", "residence",
            "resident", "permit", "entry permit",
            "golden visa", "work visa", "family visa",
            "student visa", "freelance visa",
            "remote work visa", "visa renewal",
            "visa extension", "visa cancellation",
            "sponsorship", "sponsor",

            # Russian
            "виза", "визу", "виз", "визовый",
            "резидент", "резидентство", "резидентская",
            "вид на жительство", "разрешение на въезд",
            "золотая виза", "рабочая виза",
            "семейная виза", "студенческая виза",
            "продление визы", "отмена визы",
            "спонсорство",

            # Arabic
            "إقامة", "تأشيرة", "تأشيرات",
            "تأشيرة ذهبية", "تأشيرة عمل",
            "تأشيرة عائلية", "تأشيرة طالب",
            "تصريح دخول", "تجديد التأشيرة",
            "إلغاء التأشيرة", "كفالة",
        ),
    ),

    AgentDefinition(
        name="employment",
        description=(
            "UAE job search, employment contracts, "
            "work permits and freelance work"
        ),
        keywords=(
            # English
            "employment", "job", "jobs", "job search",
            "find a job", "looking for a job",
            "job offer", "work permit",
            "employment contract", "freelance",
            "freelancer", "remote work",
            "career", "vacancy", "vacancies",
            "recruitment", "recruiter",
            "salary", "wage", "internship",
            "probation period", "notice period",
            "resignation", "termination",
            "unemployment insurance",

            # Russian
            "ищу работу", "поиск работы",
            "найти работу", "работа", "вакансия",
            "вакансии", "трудоустройство",
            "предложение о работе",
            "разрешение на работу",
            "трудовой договор", "фриланс",
            "фрилансер", "удаленная работа",
            "удалённая работа", "карьера",
            "зарплата", "заработная плата",
            "стажировка", "испытательный срок",
            "увольнение", "уволиться",
            "поиск работодателя",

            # Arabic
            "وظيفة", "وظائف", "البحث عن وظيفة",
            "عرض عمل", "تصريح العمل",
            "عقد العمل", "العمل عن بعد",
            "عمل حر", "راتب", "رواتب",
            "توظيف", "استقالة",
        ),
    ),

    AgentDefinition(
        name="documents",
        description=(
            "Documents, certificates, attestations "
            "and translations"
        ),
        keywords=(
            # English
            "document", "documents",
            "certificate", "certificates",
            "attestation", "attest",
            "attested", "legalization",
            "legalisation", "legalize", "legalise",
            "apostille", "notarization",
            "notarisation", "translation",
            "translate", "translated",
            "diploma", "degree",
            "passport", "emirates id",
            "identity card", "birth certificate",
            "marriage certificate",
            "employment contract",
            "salary certificate",
            "police clearance certificate",
            "good conduct certificate",
            "academic transcript",
            "power of attorney",
            "document verification",

            # Russian
            "паспорт", "документ", "документы",
            "справка", "справки", "перевод",
            "перевести документ", "легализация",
            "апостиль", "заверение",
            "диплом", "аттестат", "свидетельство",
            "эмиратс айди", "эмирейтс айди",
            "трудовой договор", "справка о зарплате",
            "справка о несудимости",
            "доверенность", "нотариус",
            "академическая выписка",

            # Arabic
            "وثيقة", "وثائق", "مستند", "مستندات",
            "شهادة", "تصديق", "توثيق",
            "ترجمة", "جواز سفر",
            "الهوية الإماراتية", "دبلوم",
            "شهادة ميلاد", "شهادة زواج",
            "شهادة راتب", "توكيل",
        ),
    ),

    AgentDefinition(
        name="housing",
        description="Housing, rental accommodation and residential areas",
        keywords=(
            # English
            "housing", "rent", "rental", "renting",
            "apartment", "accommodation",
            "house", "room", "studio",
            "shared accommodation",
            "lease", "tenancy", "tenancy contract",
            "landlord", "tenant",
            "security deposit", "ejari",
            "property", "real estate",
            "residential area",
            "furnished apartment",
            "unfurnished apartment",
            "short-term rental",

            # Russian
            "квартира", "квартиры", "квартиру",
            "квартире", "аренда", "аренды",
            "аренде", "аренду", "арендой",
            "жильё", "жилье", "жилья",
            "жильём", "жильем", "недвижимость",
            "снять жилье", "снять жильё",
            "снять квартиру", "съем квартиры",
            "съём квартиры", "комната",
            "студия", "арендодатель",
            "залог за квартиру", "договор аренды",
            "район для проживания",

            # Arabic
            "سكن", "إيجار", "شقة",
            "غرفة", "استوديو",
            "عقد إيجار", "مالك العقار",
            "مستأجر", "وديعة تأمين",
            "عقارات",
        ),
    ),

    AgentDefinition(
        name="government_routing",
        description="UAE government authorities and service routing",
        keywords=(
            # English
            "government", "authority", "authorities",
            "department", "government office",
            "ministry", "government service",
            "government department",
            "immigration office",
            "immigration authority",
            "public services",
            "government application",
            "government approval",
            "ICP", "GDRFA", "MOHRE", "MOFA",
            "TAMM", "DubaiNow",

            # Russian
            "государственный", "государственная",
            "государственные", "ведомство",
            "ведомства", "министерство",
            "госорган", "государственная служба",
            "государственный орган",
            "иммиграционная служба",
            "государственное учреждение",
            "госуслуги", "государственное одобрение",

            # Arabic
            "حكومة", "وزارة", "جهة حكومية",
            "جهات حكومية", "دائرة حكومية",
            "خدمات حكومية", "الهيئة الاتحادية",
            "الإدارة العامة للإقامة",
        ),
    ),
)
