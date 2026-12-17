
from app.agents.documents.sources import get_sources_for_scenario
from app.schemas.documents.request import DocumentsRequest
from app.schemas.documents.response import (
    DocumentQuestion,
    DocumentSourceReference,
    DocumentsResult,
)


SCENARIO_KEYWORDS: dict[str, dict[str, tuple[str, ...]]] = {
    "passport_identity": {
        "en": (
            "passport", "identity document", "identity card",
            "travel document", "personal identification",
        ),
        "ru": (
            "паспорт", "удостоверение личности",
            "документ личности", "загранпаспорт",
        ),
        "ar": (
            "جواز سفر", "وثيقة هوية", "بطاقة هوية",
            "وثيقة سفر",
        ),
    },
    "emirates_id": {
        "en": (
            "emirates id", "emirates identity", "id card",
            "identity card uae",
        ),
        "ru": (
            "emirates id", "эмирейтс айди", "айди карта",
            "айди-карта", "идентификационная карта оаэ",
        ),
        "ar": (
            "الهوية الإماراتية", "بطاقة الهوية الإماراتية",
            "الهوية",
        ),
    },
    "visa_residency": {
        "en": (
            "residency document", "residence permit",
            "visa document", "entry permit", "residence visa",
        ),
        "ru": (
            "вид на жительство", "внж", "документы на визу",
            "документы для визы", "разрешение на въезд",
            "резидентская виза",
        ),
        "ar": (
            "إقامة", "تأشيرة", "تصريح دخول",
            "وثائق الإقامة",
        ),
    },
    "employment": {
        "en": (
            "employment contract", "work permit",
            "employment certificate", "salary certificate",
            "job offer letter", "labour contract",
        ),
        "ru": (
            "трудовой договор", "рабочий контракт",
            "разрешение на работу", "справка о зарплате",
            "справка с работы", "трудоустройство",
            "оффер",
        ),
        "ar": (
            "عقد عمل", "تصريح عمل", "شهادة راتب",
            "عرض عمل",
        ),
    },
    "housing_tenancy": {
        "en": (
            "tenancy contract", "rental agreement",
            "lease agreement", "ejari", "rent contract",
        ),
        "ru": (
            "договор аренды", "арендный договор",
            "договор найма", "эйджари", "эджари",
        ),
        "ar": (
            "عقد إيجار", "إيجاري", "عقد سكن",
        ),
    },
    "attestation_legalization": {
        "en": (
            "attestation", "legalization", "legalisation",
            "apostille", "notarization", "notarisation",
            "certified translation", "document translation",
        ),
        "ru": (
            "апостиль", "аттестация документа",
            "легализация", "заверение документа",
            "нотариальный перевод", "заверенный перевод",
            "перевод документов",
        ),
        "ar": (
            "تصديق", "توثيق", "أبوستيل",
            "ترجمة معتمدة", "ترجمة الوثائق",
        ),
    },
    "family_civil": {
        "en": (
            "birth certificate", "marriage certificate",
            "divorce certificate", "family certificate",
            "family book", "civil status document",
        ),
        "ru": (
            "свидетельство о рождении",
            "свидетельство о браке",
            "свидетельство о разводе",
            "семейные документы", "свидетельство о расторжении брака",
        ),
        "ar": (
            "شهادة ميلاد", "شهادة زواج",
            "شهادة طلاق", "وثيقة عائلية",
        ),
    },
    "education_qualification": {
        "en": (
            "diploma", "degree certificate",
            "education certificate", "academic transcript",
            "university certificate", "qualification certificate",
        ),
        "ru": (
            "диплом", "аттестат", "сертификат об образовании",
            "академическая справка", "приложение к диплому",
            "подтверждение образования",
        ),
        "ar": (
            "شهادة جامعية", "شهادة تعليمية",
            "دبلوم", "كشف الدرجات", "المؤهل العلمي",
        ),
    },
}


QUESTIONS: dict[str, dict[str, dict[str, str]]] = {
    "document_type": {
        "en": "What exact document do you need help with?",
        "ru": "С каким именно документом вам нужна помощь?",
        "ar": "ما نوع الوثيقة التي تحتاج إلى مساعدة بشأنها؟",
    },
    "issuing_country": {
        "en": "Which country issued the document?",
        "ru": "В какой стране был выдан документ?",
        "ar": "ما الدولة التي أصدرت الوثيقة؟",
    },
    "target_authority": {
        "en": "Which UAE authority or organisation will receive the document?",
        "ru": "Какой орган или организация в ОАЭ должны получить документ?",
        "ar": "ما الجهة أو المؤسسة في الإمارات التي ستستلم الوثيقة؟",
    },
    "purpose": {
        "en": "What will the document be used for?",
        "ru": "Для какой цели вам нужен этот документ?",
        "ar": "ما الغرض من استخدام الوثيقة؟",
    },
    "document_status": {
        "en": "Do you already have the document?",
        "ru": "Документ у вас уже есть?",
        "ar": "هل الوثيقة متوفرة لديك بالفعل؟",
    },
    "needs_translation": {
        "en": "Does the document need to be translated?",
        "ru": "Нужен ли перевод документа?",
        "ar": "هل تحتاج الوثيقة إلى ترجمة؟",
    },
    "needs_attestation": {
        "en": "Does the receiving authority require attestation?",
        "ru": "Требует ли принимающий орган легализацию или заверение?",
        "ar": "هل تشترط الجهة المستلمة تصديق الوثيقة؟",
    },
}


SCENARIO_REQUIRED_FIELDS: dict[str, tuple[str, ...]] = {
    "passport_identity": (
        "document_type",
        "issuing_country",
        "purpose",
    ),
    "emirates_id": (
        "purpose",
        "document_status",
    ),
    "visa_residency": (
        "document_type",
        "purpose",
        "target_authority",
    ),
    "employment": (
        "document_type",
        "purpose",
        "target_authority",
    ),
    "housing_tenancy": (
        "document_type",
        "target_authority",
        "purpose",
    ),
    "attestation_legalization": (
        "document_type",
        "issuing_country",
        "target_authority",
        "purpose",
    ),
    "family_civil": (
        "document_type",
        "issuing_country",
        "purpose",
    ),
    "education_qualification": (
        "document_type",
        "issuing_country",
        "target_authority",
        "purpose",
    ),
}


LIMITATIONS = [
    "This is preliminary document guidance, not a legal determination.",
    "Document requirements may vary by emirate, authority, applicant situation and purpose.",
    "Registered official sources have not necessarily been live-verified during this request.",
    "Confirm the current requirements with the receiving UAE authority before submitting documents.",
    "Do not share passport numbers, Emirates ID numbers or other sensitive document identifiers in this MVP.",
]



def detect_document_scenario(
    message: str,
    language: str,
) -> tuple[str, int]:
    normalized = message.casefold()

    # An explicit requested procedure takes priority over
    # the document type mentioned in the same message.
    attestation_actions = {
        "en": (
            "attest", "attestation", "attested",
            "legalization", "legalisation",
            "legalize", "legalise",
            "apostille", "notarization", "notarisation",
            "certified translation", "document translation",
            "translate",
        ),
        "ru": (
            "апостиль", "легализация", "легализовать",
            "заверить", "заверение",
            "нотариальный перевод", "заверенный перевод",
            "перевести документ", "перевод документов",
        ),
        "ar": (
            "تصديق", "توثيق", "أبوستيل",
            "ترجمة معتمدة", "ترجمة الوثائق",
        ),
    }

    action_matches = [
        keyword
        for keyword in attestation_actions.get(language, ())
        if keyword.casefold() in normalized
    ]

    if action_matches:
        return "attestation_legalization", len(action_matches)

    scores: dict[str, int] = {}

    for scenario, language_keywords in SCENARIO_KEYWORDS.items():
        keywords = language_keywords.get(language, ())
        score = sum(
            1
            for keyword in keywords
            if keyword.casefold() in normalized
        )
        if score:
            scores[scenario] = score

    if not scores:
        return "undetermined", 0

    highest_score = max(scores.values())
    winners = [
        scenario
        for scenario, score in scores.items()
        if score == highest_score
    ]

    if len(winners) != 1:
        return "undetermined", highest_score

    return winners[0], highest_score


def _get_sources(
    scenario: str,
    message: str,
    language: str,
) -> list[DocumentSourceReference]:
    """Return sources relevant to both the procedure and document type."""

    sources = get_sources_for_scenario(scenario)

    # Attestation is the requested procedure, but educational documents
    # may also require information from the higher-education authority.
    if scenario == "attestation_legalization":
        normalized_message = message.casefold()
        education_keywords = SCENARIO_KEYWORDS[
            "education_qualification"
        ].get(language, ())

        mentions_education_document = any(
            keyword.casefold() in normalized_message
            for keyword in education_keywords
        )

        if mentions_education_document:
            sources.extend(
                get_sources_for_scenario("education_qualification")
            )

    # A source can be relevant to more than one scenario. Keep it once.
    unique_sources = {
        source.source_id: source
        for source in sources
    }

    return [
        DocumentSourceReference(
            source_id=source.source_id,
            title=source.title,
            authority=source.authority,
            url=source.url,
            scope=source.scope,
            verification_status="official_source_not_live_verified",
        )
        for source in unique_sources.values()
    ]


def _get_questions(
    missing_fields: list[str],
    language: str,
) -> list[DocumentQuestion]:
    return [
        DocumentQuestion(
            field=field,
            question=QUESTIONS[field][language],
        )
        for field in missing_fields
    ]


def _get_guidance(
    scenario: str,
    language: str,
) -> str:
    guidance = {
        "en": {
            "passport_identity": (
                "I can help identify the relevant passport or identity "
                "document procedure. The issuing country and intended "
                "use are important."
            ),
            "emirates_id": (
                "I can help you understand the Emirates ID process. "
                "The next steps depend on whether this is a new application, "
                "renewal, replacement or another service."
            ),
            "visa_residency": (
                "I can help identify the documents relevant to your UAE "
                "visa or residency procedure. The exact requirements depend "
                "on the application type and responsible authority."
            ),
            "employment": (
                "I can help identify employment-related documents, such as "
                "contracts, work permits or salary certificates. The "
                "requirements depend on the employer and relevant authority."
            ),
            "housing_tenancy": (
                "I can help with tenancy-related documents and procedures "
                "in the UAE. The requirements may depend on the emirate "
                "and the relevant property or registration service."
            ),
            "attestation_legalization": (
                "I can help identify the possible attestation, legalization "
                "or translation route. The issuing country, document type "
                "and receiving authority are essential."
            ),
            "family_civil": (
                "I can help with civil and family documents, such as birth "
                "or marriage certificates. Procedures may depend on the "
                "issuing country and intended use in the UAE."
            ),
            "education_qualification": (
                "I can help identify the relevant process for educational "
                "certificates and qualifications. The process depends on "
                "the issuing institution, country and intended use."
            ),
        },
        "ru": {
            "passport_identity": (
                "Я помогу определить подходящую процедуру для паспорта "
                "или документа, удостоверяющего личность. Важны страна "
                "выдачи и цель использования."
            ),
            "emirates_id": (
                "Я помогу разобраться с процедурой Emirates ID. "
                "Дальнейшие действия зависят от того, оформляете ли вы "
                "карту впервые, продлеваете её или заменяете."
            ),
            "visa_residency": (
                "Я помогу определить документы для вашей визовой "
                "или резидентской процедуры в ОАЭ. Требования зависят "
                "от типа заявления и ответственного ведомства."
            ),
            "employment": (
                "Я помогу определить документы, связанные с работой: "
                "контракт, разрешение на работу или справку о зарплате. "
                "Требования зависят от работодателя и ведомства."
            ),
            "housing_tenancy": (
                "Я помогу разобраться с документами для аренды жилья "
                "в ОАЭ. Требования могут различаться в зависимости "
                "от эмирата и процедуры регистрации."
            ),
            "attestation_legalization": (
                "Я помогу определить возможный порядок заверения, "
                "легализации или перевода документа. Важны тип документа, "
                "страна выдачи и принимающий орган."
            ),
            "family_civil": (
                "Я помогу разобраться с семейными документами, например "
                "свидетельствами о рождении или браке. Процедура зависит "
                "от страны выдачи и цели использования в ОАЭ."
            ),
            "education_qualification": (
                "Я помогу определить процедуру для дипломов и документов "
                "об образовании. Она зависит от учебного заведения, "
                "страны выдачи и цели использования."
            ),
        },
        "ar": {
            "passport_identity": (
                "يمكنني مساعدتك في تحديد الإجراء المناسب لجواز السفر "
                "أو وثيقة إثبات الهوية. من المهم معرفة دولة الإصدار "
                "والغرض من الاستخدام."
            ),
            "emirates_id": (
                "يمكنني مساعدتك في فهم إجراءات الهوية الإماراتية. "
                "تختلف الخطوات حسب ما إذا كان الطلب إصداراً جديداً "
                "أو تجديداً أو استبدالاً."
            ),
            "visa_residency": (
                "يمكنني مساعدتك في تحديد الوثائق المتعلقة بإجراءات "
                "التأشيرة أو الإقامة في الإمارات. تعتمد المتطلبات "
                "على نوع الطلب والجهة المختصة."
            ),
            "employment": (
                "يمكنني مساعدتك في تحديد وثائق العمل مثل عقد العمل "
                "أو تصريح العمل أو شهادة الراتب. تعتمد المتطلبات "
                "على جهة العمل والجهة المختصة."
            ),
            "housing_tenancy": (
                "يمكنني مساعدتك في فهم وثائق وإجراءات الإيجار "
                "في الإمارات. قد تختلف المتطلبات حسب الإمارة "
                "وخدمة تسجيل عقد الإيجار."
            ),
            "attestation_legalization": (
                "يمكنني مساعدتك في تحديد مسار تصديق الوثيقة "
                "أو توثيقها أو ترجمتها. من المهم معرفة نوع الوثيقة "
                "ودولة الإصدار والجهة المستلمة."
            ),
            "family_civil": (
                "يمكنني مساعدتك في إجراءات الوثائق العائلية "
                "والمدنية مثل شهادات الميلاد والزواج. تعتمد الإجراءات "
                "على دولة الإصدار والغرض من الاستخدام في الإمارات."
            ),
            "education_qualification": (
                "يمكنني مساعدتك في تحديد إجراءات الشهادات والمؤهلات "
                "التعليمية. تعتمد الإجراءات على المؤسسة التعليمية "
                "ودولة الإصدار والغرض من الاستخدام."
            ),
        },
    }

    return guidance.get(language, guidance["en"]).get(
        scenario,
        "Please provide more details about the document.",
    )


def analyze_documents_request(
    request: DocumentsRequest,
) -> DocumentsResult:
    scenario, score = detect_document_scenario(
        request.message,
        request.language,
    )

    if scenario == "undetermined":
        return DocumentsResult(
            status="undetermined",
            scenario="undetermined",
            classification_confidence="low",
            target_emirate=request.target_emirate,
            guidance={
                "en": "Please describe which document you need help with and what you want to do with it.",
                "ru": "Уточните, с каким документом вам нужна помощь и что именно вы хотите с ним сделать.",
                "ar": "يرجى توضيح نوع الوثيقة التي تحتاج إلى مساعدة بشأنها وما الذي تريد القيام به بها.",
            }[request.language],
            questions=[
                DocumentQuestion(
                    field="document_type",
                    question=QUESTIONS["document_type"][request.language],
                ),
                DocumentQuestion(
                    field="purpose",
                    question=QUESTIONS["purpose"][request.language],
                ),
            ],
            limitations=LIMITATIONS,
        )

    context = request.document_context

    missing_fields = [
        field
        for field in SCENARIO_REQUIRED_FIELDS[scenario]
        if getattr(context, field) is None
        or getattr(context, field) == ""
    ]

    if score >= 2:
        classification_confidence = "high"
    else:
        classification_confidence = "medium"

    # Keep clarification status when facts are missing, while still returning
    # useful preliminary preparation guidance below.
    status = (
        "needs_clarification"
        if missing_fields
        else "preliminary_guidance"
    )

    detected_facts = [
        f"Document scenario classified as {scenario}",
        f"Target emirate: {request.target_emirate}",
    ]
    for field, label in (
        ("document_type", "Document type"),
        ("issuing_country", "Issuing country"),
        ("target_authority", "Receiving authority"),
        ("purpose", "Purpose"),
    ):
        value = getattr(context, field)
        if value:
            detected_facts.append(f"{label}: {value}")
    if context.needs_translation is not None:
        detected_facts.append(f"Translation needed: {context.needs_translation}")
    if context.needs_attestation is not None:
        detected_facts.append(f"Attestation needed: {context.needs_attestation}")

    return DocumentsResult(
        status=status,
        scenario=scenario,
        classification_confidence=classification_confidence,
        target_emirate=request.target_emirate,
        detected_facts=detected_facts,
        missing_fields=missing_fields,
        questions=_get_questions(
            missing_fields,
            request.language,
        ),
        matched_sources=_get_sources(
            scenario,
            request.message,
            request.language,
        ),
        guidance=(
            _get_guidance(scenario, request.language)
            + {
                "en": "\n\nSuggested preparation: keep the original document, obtain a clear scan, check whether names and dates match the passport, confirm the receiving authority's exact format, and do not pay for attestation or translation until the required chain is confirmed.",
                "ru": "\n\nЧто подготовить: сохраните оригинал документа и качественный скан, проверьте совпадение имён и дат с паспортом, уточните у принимающего органа требования к формату и не оплачивайте легализацию или перевод, пока не подтверждена нужная последовательность действий.",
                "ar": "\n\nالتحضير المقترح: احتفظ بأصل الوثيقة ونسخة ممسوحة ضوئياً بوضوح، وتحقق من تطابق الأسماء والتواريخ مع جواز السفر، وتأكد من التنسيق المطلوب لدى الجهة المستلمة قبل دفع رسوم التصديق أو الترجمة.",
            }[request.language]
        ),
        limitations=LIMITATIONS,
    )
