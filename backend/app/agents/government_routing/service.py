
from app.agents.government_routing.sources import (
    get_government_sources,
    get_source_registry_checked_at,
)
from app.schemas.government_routing.request import GovernmentRoutingRequest
from app.schemas.government_routing.response import GovernmentRoutingResult


SCENARIO_KEYWORDS = {
    "residency_visa": {
        "en": (
            "visa", "residency", "residence permit", "immigration",
            "entry permit", "golden visa", "emirates id",
        ),
        "ru": (
            "виза", "резидентство", "вид на жительство",
            "разрешение на въезд", "золотая виза", "эмиратес айди",
        ),
        "ar": (
            "تأشيرة", "إقامة", "الهوية الإماراتية",
            "الإقامة الذهبية",
        ),
    },
    "work_employment": {
        "en": (
            "work permit", "employment", "labor", "labour",
            "work contract", "job offer", "salary", "mohre",
        ),
        "ru": (
            "работа", "трудоустройство", "разрешение на работу",
            "трудовой договор", "зарплата", "работодатель",
        ),
        "ar": (
            "عمل", "وظيفة", "تصريح العمل", "عقد العمل", "راتب",
        ),
    },
    "document_attestation": {
        "en": (
            "attestation", "document legalization",
            "certificate legalization", "apostille",
            "certify documents",
        ),
        "ru": (
            "легализация документов", "заверение документов",
            "апостиль", "заверить диплом", "аттестация документов",
        ),
        "ar": (
            "تصديق الوثائق", "تصديق المستندات", "توثيق الشهادات",
        ),
    },
    "housing_tenancy": {
        "en": (
            "rent", "rental", "tenancy", "ejari",
            "landlord", "tenant", "lease agreement",
        ),
        "ru": (
            "аренда", "арендовать", "договор аренды",
            "арендодатель", "арендатор", "эйджари",
        ),
        "ar": (
            "إيجار", "إيجاري", "عقد الإيجار", "مؤجر", "مستأجر",
        ),
    },
    "healthcare": {
        "en": (
            "healthcare", "health insurance", "medical",
            "hospital", "doctor", "clinic",
        ),
        "ru": (
            "медицина", "медицинская страховка", "больница",
            "врач", "клиника", "здравоохранение",
        ),
        "ar": (
            "الصحة", "التأمين الصحي", "مستشفى", "طبيب", "عيادة",
        ),
    },
    "business": {
        "en": (
            "business license", "company registration",
            "start a business", "trade license",
            "business setup", "company formation",
        ),
        "ru": (
            "бизнес", "открыть компанию", "регистрация компании",
            "лицензия на бизнес", "торговая лицензия",
        ),
        "ar": (
            "تأسيس شركة", "رخصة تجارية", "إنشاء شركة", "الأعمال",
        ),
    },
    "education": {
        "en": (
            "university", "education", "student",
            "school admission", "study permit", "enrollment",
        ),
        "ru": (
            "университет", "образование", "студент",
            "поступление", "школа", "учеба",
        ),
        "ar": (
            "جامعة", "تعليم", "طالب", "مدرسة", "دراسة",
        ),
    },
}


QUESTIONS = {
    "en": {
        "general": "Could you clarify what government service or procedure you need?",
        "emirate": "Which emirate does your question concern?",
    },
    "ru": {
        "general": "Уточните, пожалуйста, какая государственная услуга или процедура вам нужна.",
        "emirate": "К какому эмирату относится ваш вопрос?",
    },
    "ar": {
        "general": "يرجى توضيح الخدمة أو الإجراء الحكومي الذي تحتاج إليه.",
        "emirate": "ما الإمارة التي يتعلق بها طلبك؟",
    },
}


GUIDANCE = {
    "residency_visa": {
        "en": "For federal residency and identity services, start with ICP. For Dubai immigration procedures, check GDRFA Dubai.",
        "ru": "По федеральным вопросам резидентства и идентификации обратитесь к ICP. По иммиграционным процедурам Дубая проверьте GDRFA Dubai.",
        "ar": "لخدمات الإقامة والهوية الاتحادية، ابدأ بالهيئة الاتحادية ICP. لإجراءات الهجرة في دبي، راجع الإدارة العامة للإقامة وشؤون الأجانب في دبي.",
    },
    "work_employment": {
        "en": "For private-sector employment matters, consult MOHRE and verify which employment rules apply to your situation.",
        "ru": "По вопросам трудоустройства в частном секторе обратитесь в MOHRE и уточните, какие правила применяются к вашей ситуации.",
        "ar": "لشؤون العمل في القطاع الخاص، راجع وزارة الموارد البشرية والتوطين MOHRE وتحقق من القواعد التي تنطبق على حالتك.",
    },
    "document_attestation": {
        "en": "For document attestation, check MOFA requirements and confirm whether prior certification by the issuing country is required.",
        "ru": "По вопросам заверения документов проверьте требования MOFA и уточните, требуется ли предварительное заверение в стране выдачи.",
        "ar": "لتصديق الوثائق، تحقق من متطلبات وزارة الخارجية MOFA وما إذا كان التصديق المسبق في بلد الإصدار مطلوباً.",
    },
    "housing_tenancy": {
        "en": "For Dubai tenancy and property registration matters, consult the Dubai Land Department and its official services.",
        "ru": "По вопросам аренды и регистрации недвижимости в Дубае обратитесь в Dubai Land Department и проверьте его официальные сервисы.",
        "ar": "لشؤون الإيجار وتسجيل العقارات في دبي، راجع دائرة الأراضي والأملاك في دبي وخدماتها الرسمية.",
    },
    "healthcare": {
        "en": "For healthcare matters, check the relevant emirate health authority. Dubai residents can start with DHA; federal services are available through MOHAP.",
        "ru": "По вопросам здравоохранения проверьте ведомство соответствующего эмирата. Для Дубая начните с DHA, для федеральных услуг — с MOHAP.",
        "ar": "للشؤون الصحية، راجع الجهة الصحية المختصة في الإمارة. يمكن لسكان دبي البدء بهيئة الصحة بدبي DHA، وللخدمات الاتحادية مراجعة MOHAP.",
    },
    "business": {
        "en": "For business setup in Dubai, consult DET. Licensing requirements may differ between mainland and free-zone jurisdictions.",
        "ru": "По вопросам открытия бизнеса в Дубае обратитесь в DET. Требования к лицензированию могут различаться для mainland и свободных экономических зон.",
        "ar": "لتأسيس الأعمال في دبي، راجع دائرة الاقتصاد والسياحة DET. قد تختلف متطلبات الترخيص بين البر الرئيسي والمناطق الحرة.",
    },
    "education": {
        "en": "For higher education and qualification-related federal services, check MOHESR. School-related procedures may involve emirate-level authorities.",
        "ru": "По вопросам высшего образования и федеральных процедур признания квалификаций проверьте MOHESR. Школьные вопросы могут относиться к ведомствам эмирата.",
        "ar": "لخدمات التعليم العالي والاعتراف بالمؤهلات على المستوى الاتحادي، راجع MOHESR. قد تتطلب إجراءات المدارس التواصل مع الجهات المحلية في الإمارة.",
    },
}


GENERAL_GUIDANCE = {
    "en": "Start with the UAE Government Portal to identify the relevant federal or emirate-level authority.",
    "ru": "Начните с портала правительства ОАЭ, чтобы определить подходящее федеральное ведомство или орган конкретного эмирата.",
    "ar": "ابدأ ببوابة حكومة الإمارات لتحديد الجهة الاتحادية أو المحلية المختصة.",
}


LIMITATIONS = {
    "en": [
        "This is preliminary government-authority routing, not legal advice.",
        "The responsible authority may depend on the emirate, free zone, visa type, and individual circumstances.",
        "Official procedures, fees, and eligibility must be verified with the authority before taking action.",
    ],
    "ru": [
        "Это предварительное определение ведомства, а не юридическая консультация.",
        "Ответственный орган может зависеть от эмирата, свободной экономической зоны, типа визы и обстоятельств заявителя.",
        "Процедуры, сборы и условия необходимо проверять у ведомства перед обращением.",
    ],
    "ar": [
        "هذا توجيه أولي إلى الجهة الحكومية المختصة وليس استشارة قانونية.",
        "قد تختلف الجهة المسؤولة حسب الإمارة أو المنطقة الحرة أو نوع التأشيرة وظروف مقدم الطلب.",
        "يجب التحقق من الإجراءات والرسوم وشروط الأهلية لدى الجهة المختصة قبل اتخاذ أي إجراء.",
    ],
}


def detect_government_scenarios(
    message: str,
    language: str,
) -> list[tuple[str, int]]:
    """Return every government-service category explicitly mentioned."""
    normalized = message.casefold()
    scores: dict[str, int] = {}

    for category, translations in SCENARIO_KEYWORDS.items():
        score = sum(
            1
            for keyword in translations.get(language, ())
            if keyword.casefold() in normalized
        )
        if score:
            scores[category] = score

    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def detect_government_scenario(
    message: str,
    language: str,
) -> tuple[str, int]:
    """Backward-compatible single-category classifier."""
    categories = detect_government_scenarios(message, language)
    if not categories:
        return "undetermined", 0
    if len(categories) > 1 and categories[0][1] == categories[1][1]:
        return "undetermined", categories[0][1]
    return categories[0]


def analyze_government_routing_request(
    request: GovernmentRoutingRequest,
) -> GovernmentRoutingResult:
    language = request.language
    detected = detect_government_scenarios(request.message, language)

    if not detected:
        sources = get_government_sources("general", request.target_emirate)
        return GovernmentRoutingResult(
            status="needs_clarification",
            scenario="undetermined",
            detected_categories=[],
            classification_confidence="low",
            target_emirate=request.target_emirate,
            recommended_authorities=sources,
            missing_fields=["government_service_or_procedure"],
            questions=[
                QUESTIONS[language]["general"],
                QUESTIONS[language]["emirate"],
            ],
            guidance=[GENERAL_GUIDANCE[language]],
            limitations=LIMITATIONS[language],
            source_registry_checked_at=get_source_registry_checked_at(),
        )

    categories = [category for category, _ in detected]
    primary_category, primary_score = detected[0]
    scenario = (
        primary_category
        if len(detected) == 1 or primary_score > detected[1][1]
        else "undetermined"
    )

    authorities_by_id: dict[str, dict[str, str]] = {}
    for category in categories:
        for authority in get_government_sources(category, request.target_emirate):
            authorities_by_id[authority["id"]] = authority

    guidance = [GUIDANCE[category][language] for category in categories]
    confidence = "high" if any(score >= 2 for _, score in detected) else "medium"

    return GovernmentRoutingResult(
        status="preliminary_guidance",
        scenario=scenario,
        detected_categories=categories,
        classification_confidence=confidence,
        target_emirate=request.target_emirate,
        recommended_authorities=list(authorities_by_id.values()),
        detected_facts=[
            "Detected government service categories: " + ", ".join(categories),
            f"Target emirate: {request.target_emirate}",
        ],
        guidance=guidance,
        limitations=LIMITATIONS[language],
        source_registry_checked_at=get_source_registry_checked_at(),
    )

