
from datetime import datetime, timezone

from app.agents.residency_visa.sources import get_residency_sources
from app.schemas.residency_visa.request import ResidencyVisaRequest
from app.schemas.residency_visa.response import (
    ClarifyingQuestion,
    ResidencyVisaResult,
    SourceReference,
)



SCENARIO_KEYWORDS: dict[str, tuple[str, ...]] = {
    "remote_work": (
        "remote work", "work remotely", "digital nomad",
        "working outside the uae", "virtual work",
        "удаленная работа", "удалённая работа",
        "работаю удаленно", "работаю удалённо",
        "العمل عن بعد", "العمل عن بُعد",
        "أعمل عن بعد", "أعمل عن بُعد",
        "العمل لصالح شركة خارج الإمارات",
    ),
    "golden_visa": (
    "golden visa", "golden residency",
    "золотая виза", "золотую визу",
    "золотой визы", "золотой визой",
    "голден виза",
    "التأشيرة الذهبية", "الإقامة الذهبية",
  ),
    "freelancer": (
        "freelance", "freelancer", "self-employed",
        "self employed", "independent contractor",
        "фриланс", "самозанят",
        "العمل الحر", "مستقل",
        "رخصة العمل الحر", "العمل المستقل",
    ),
    "retirement": (
        "retirement", "retired", "pensioner",
        "пенсия", "пенсион",
        "التقاعد", "متقاعد", "معاش تقاعدي",
    ),
    "student": (
        "student visa", "study in the uae", "university",
        "college", "student residence",
        "студент", "учеба", "учёба", "учиться",
        "تأشيرة طالب", "الدراسة في الإمارات",
        "طالب", "جامعة", "مؤسسة تعليمية",
    ),
    "family": (
        "family visa", "family sponsorship", "sponsor my spouse",
        "sponsor my children", "dependent visa",
        "семейная виза", "виза для семьи",
        "виза для мужа", "виза для жены", "дети",
        "تأشيرة عائلية", "إقامة عائلية",
        "كفالة الزوج", "كفالة الزوجة",
        "كفالة الأبناء", "لم شمل الأسرة",
        "لمّ شمل الأسرة",
    ),
    "investor": (
        "investor visa", "investment visa", "business owner",
        "business partner", "invest in the uae",
        "инвестор", "инвестици", "бизнес в оаэ",
        "تأشيرة مستثمر", "إقامة مستثمر",
        "الاستثمار في الإمارات", "مستثمر",
        "شريك تجاري", "صاحب عمل",
    ),
    "employment": (
        "employment visa", "work visa", "job offer",
        "job seeker", "looking for a job", "looking for work",
        "seeking employment", "ищу работу", "ищет работу",
        "working in the uae", "employer sponsorship",
        "рабочая виза", "работа в оаэ",
        "работа в дубае", "предложение о работе",
        "تأشيرة عمل", "تصريح عمل",
        "عرض عمل", "وظيفة في الإمارات",
        "العمل لدى صاحب عمل في الإمارات",
    ),
}


REQUIRED_CONTEXT: dict[str, tuple[str, ...]] = {
    "employment": (
        "has_uae_job_offer",
        "employer_in_uae",
    ),
    "family": (
        "relationship_to_sponsor",
        "sponsor_has_valid_residence",
    ),
    "student": (
        "enrolled_in_uae_institution",
        "institution_name",
    ),
    "investor": (
        "investment_type",
        "investment_in_uae",
    ),
    "freelancer": (
        "has_freelance_permit",
        "annual_freelance_income_aed",
        "education_level",
    ),
    "remote_work": (
        "works_remotely_for_foreign_employer",
        "monthly_income_aed",
        "has_health_insurance",
    ),
    "retirement": (
        "age",
        "retirement_income_aed",
        "owns_uae_property",
    ),
    "golden_visa": (
        "golden_visa_basis",
        "supporting_evidence_available",
    ),
}



QUESTIONS: dict[str, dict[str, str]] = {
    "has_uae_job_offer": {
        "en": "Do you already have a job offer from a UAE employer?",
        "ru": "У вас уже есть предложение о работе от работодателя в ОАЭ?",
        "ar": "هل لديك بالفعل عرض عمل من جهة توظيف في الإمارات؟",
    },
    "employer_in_uae": {
        "en": "Is your employer registered in the UAE?",
        "ru": "Зарегистрирован ли ваш работодатель в ОАЭ?",
        "ar": "هل جهة عملك مسجلة في الإمارات؟",
    },
    "relationship_to_sponsor": {
    "en": "What is your relationship to the person who will sponsor you?",
    "ru": "Кем вам приходится человек, который будет выступать спонсором?",
    "ar": "ما صلة القرابة بينك وبين الكفيل؟",
  },
    "sponsor_has_valid_residence": {
        "en": "Does your potential sponsor currently hold a valid UAE residence permit?",
        "ru": "Есть ли у вашего потенциального спонсора действующая резиденция ОАЭ?",
        "ar": "هل لدى الكفيل المحتمل إقامة سارية المفعول في الإمارات؟",
    },
    "enrolled_in_uae_institution": {
        "en": "Have you been accepted or enrolled by an educational institution in the UAE?",
        "ru": "Вы уже поступили или получили подтверждение о зачислении в учебное заведение ОАЭ?",
        "ar": "هل تم قبولك أو تسجيلك في مؤسسة تعليمية في الإمارات؟",
    },
    "institution_name": {
        "en": "What is the name of the university or educational institution?",
        "ru": "Как называется университет или учебное заведение?",
        "ar": "ما اسم الجامعة أو المؤسسة التعليمية؟",
    },
    "investment_type": {
        "en": "What type of investment or business activity are you considering?",
        "ru": "Какой тип инвестиций или бизнеса вы рассматриваете?",
        "ar": "ما نوع الاستثمار أو النشاط التجاري الذي تفكر فيه؟",
    },
    "investment_in_uae": {
        "en": "Is the investment or business registered or planned in the UAE?",
        "ru": "Инвестиция или бизнес зарегистрированы либо планируются в ОАЭ?",
        "ar": "هل الاستثمار أو النشاط التجاري مسجل أو مخطط له في الإمارات؟",
    },
    "has_freelance_permit": {
        "en": "Do you have a UAE freelance or self-employment permit?",
        "ru": "Есть ли у вас разрешение на фриланс или самозанятость в ОАЭ?",
        "ar": "هل لديك تصريح للعمل الحر أو العمل لحسابك الخاص في الإمارات؟",
    },
    "annual_freelance_income_aed": {
        "en": "What is your approximate annual freelance income in AED?",
        "ru": "Каков ваш примерный годовой доход от фриланса в дирхамах?",
        "ar": "ما دخلك السنوي التقريبي من العمل الحر بالدرهم الإماراتي؟",
    },
    "education_level": {
        "en": "What is your highest completed education level?",
        "ru": "Какой у вас наивысший завершённый уровень образования?",
        "ar": "ما أعلى مستوى تعليمي أكملته؟",
    },
    "works_remotely_for_foreign_employer": {
        "en": "Do you work remotely for an employer or company outside the UAE?",
        "ru": "Вы работаете удалённо на работодателя или компанию за пределами ОАЭ?",
        "ar": "هل تعمل عن بُعد لدى صاحب عمل أو شركة خارج الإمارات؟",
    },
    "monthly_income_aed": {
        "en": "What is your approximate monthly income in AED?",
        "ru": "Каков ваш примерный ежемесячный доход в дирхамах?",
        "ar": "ما دخلك الشهري التقريبي بالدرهم الإماراتي؟",
    },
    "has_health_insurance": {
        "en": "Do you have health insurance valid in the UAE?",
        "ru": "Есть ли у вас медицинская страховка, действующая в ОАЭ?",
        "ar": "هل لديك تأمين صحي ساري المفعول في الإمارات؟",
    },
    "age": {
        "en": "How old are you?",
        "ru": "Сколько вам лет?",
        "ar": "كم عمرك؟",
    },
    "retirement_income_aed": {
        "en": "What is your approximate monthly retirement income in AED?",
        "ru": "Каков ваш примерный ежемесячный пенсионный доход в дирхамах?",
        "ar": "ما دخلك التقاعدي الشهري التقريبي بالدرهم الإماراتي؟",
    },
    "owns_uae_property": {
        "en": "Do you own property in the UAE?",
        "ru": "Есть ли у вас недвижимость в собственности в ОАЭ?",
        "ar": "هل تمتلك عقارًا في الإمارات؟",
    },
    "golden_visa_basis": {
        "en": "Which Golden Visa category may apply to you (talent, investor, entrepreneur, student or another category)?",
        "ru": "На какую категорию Golden Visa вы ориентируетесь: талант, инвестор, предприниматель, студент или другую?",
        "ar": "ما فئة التأشيرة الذهبية التي قد تنطبق عليك: المواهب أم المستثمرون أم رواد الأعمال أم الطلاب أم فئة أخرى؟",
    },
    "supporting_evidence_available": {
        "en": "Do you have documents or evidence supporting this qualification?",
        "ru": "Есть ли у вас документы или подтверждения, обосновывающие эту категорию?",
        "ar": "هل لديك مستندات أو أدلة تثبت استيفاءك لهذه الفئة؟",
    },
}


SCENARIO_SOURCES: dict[str, tuple[str, ...]] = {
    "employment": (
        "uae_work_residence",
        "uae_residence_visa_types",
        "uae_residence_general_rules",
    ),
    "family": (
        "uae_family_residence",
        "uae_residence_general_rules",
    ),
    "student": (
        "uae_residence_visa_types",
        "uae_residence_general_rules",
    ),
    "investor": (
        "uae_business_green_visa",
        "uae_golden_visa",
        "uae_residence_general_rules",
    ),
    "freelancer": (
        "uae_business_green_visa",
        "uae_work_residence",
        "uae_residence_general_rules",
    ),
    "remote_work": (
        "uae_residence_visa_types",
        "uae_residence_general_rules",
    ),
    "retirement": (
        "uae_residence_visa_types",
        "uae_residence_general_rules",
    ),
    "golden_visa": (
        "uae_golden_visa",
        "uae_residence_general_rules",
    ),
    "other": (
        "uae_residence_visa_types",
        "uae_residence_general_rules",
    ),
}



def detect_scenario(message: str) -> tuple[str, int]:
    normalized = message.casefold()

    scores = {
        scenario: sum(
            1
            for keyword in keywords
            if keyword.casefold() in normalized
        )
        for scenario, keywords in SCENARIO_KEYWORDS.items()
    }

    best_score = max(scores.values(), default=0)

    if best_score == 0:
        return "undetermined", 0

    best_scenarios = [
        scenario
        for scenario, score in scores.items()
        if score == best_score
    ]

    if len(best_scenarios) != 1:
        return "undetermined", best_score

    return best_scenarios[0], best_score


def _is_missing(value: object) -> bool:
    return value is None or (
        isinstance(value, str) and not value.strip()
    )



def _get_questions(
    missing_fields: list[str],
    language: str,
) -> list[ClarifyingQuestion]:
    question_language = (
        language if language in ("en", "ru", "ar") else "en"
    )

    return [
        ClarifyingQuestion(
            field=field,
            question=QUESTIONS[field][question_language],
        )
        for field in missing_fields
    ]


def _get_sources(
    scenario: str,
    target_emirate: str,
) -> list[SourceReference]:
    available_sources = {
        source.source_id: source
        for source in get_residency_sources(target_emirate)
    }

    source_ids = SCENARIO_SOURCES.get(
        scenario,
        SCENARIO_SOURCES["other"],
    )

    result = []

    for source_id in source_ids:
        source = available_sources.get(source_id)

        if source is None:
            continue

        result.append(
            SourceReference(
                source_id=source.source_id,
                title=source.title,
                authority=source.authority,
                url=source.url,
                scope=source.scope,
            )
        )

    return result


def analyze_residency_request(
    request: ResidencyVisaRequest,
) -> ResidencyVisaResult:
    now = datetime.now(timezone.utc)

    scenario, score = detect_scenario(request.message)

    context = request.applicant_context.model_dump()
    detected_facts = [
        f"{field}={value}"
        for field, value in context.items()
        if not _is_missing(value)
    ]

    if scenario == "undetermined":
        return ResidencyVisaResult(
            status="undetermined",
            scenario="undetermined",
            classification_confidence="low",
            assessment_confidence="insufficient_information",
            target_emirate=request.target_emirate,
            detected_facts=detected_facts,
            missing_fields=["migration_goal"],
            questions=[
                ClarifyingQuestion(
                    field="migration_goal",
                    question={
                        "en": "What is your main reason for moving to the UAE?",
                        "ru": "Какова ваша основная причина переезда в ОАЭ?",
                        "ar": "ما السبب الرئيسي لانتقالك إلى الإمارات؟",
                    }.get(request.language, "What is your main reason for moving to the UAE?"),
                )
            ],
            matched_sources=_get_sources(
                "other",
                request.target_emirate,
            ),
            assessment=(
                "The migration scenario could not be determined "
                "from the available message. More information is needed."
            ),
            limitations=[
                "No visa category or eligibility has been confirmed.",
                "Official requirements must be checked before applying.",
            ],
            generated_at=now,
            source_registry_checked_at=now,
        )

    required_fields = REQUIRED_CONTEXT.get(scenario, ())

    # If the user is explicitly still looking for a job, employer registration
    # details are premature: there is no employer to verify yet.
    if (
        scenario == "employment"
        and context.get("has_uae_job_offer") is False
    ):
        required_fields = ("has_uae_job_offer",)

    missing_fields = [
        field
        for field in required_fields
        if _is_missing(context.get(field))
    ]

    classification_confidence = (
        "high" if score >= 2 else "medium"
    )

    if missing_fields:
        status = "needs_clarification"
        assessment_confidence = "insufficient_information"
        assessment_messages = {
            "en": (
                f"Your request appears related to the {scenario} pathway. "
                "The information below identifies the relevant official "
                "route, but it does not establish eligibility. Review the "
                "listed authority guidance and answer the remaining "
                "questions so the assessment can be narrowed down."
            ),
            "ru": (
                f"Ваш запрос относится к направлению «{scenario}». "
                "Ниже указан соответствующий официальный маршрут, но "
                "эти сведения не подтверждают право на визу. Изучите "
                "указанные официальные источники и ответьте на оставшиеся "
                "вопросы, чтобы уточнить оценку."
            ),
            "ar": (
                f"يبدو أن طلبك مرتبط بمسار {scenario}. توضح المعلومات "
                "المذكورة الجهة الرسمية ذات الصلة، لكنها لا تثبت الأهلية. "
                "راجع المصادر الرسمية وأجب عن الأسئلة المتبقية لتحديد "
                "التقييم بشكل أدق."
            ),
        }
        assessment = assessment_messages.get(
            request.language,
            assessment_messages["en"],
        )
    else:
        status = "preliminary_assessment"
        assessment_confidence = "preliminary"
        assessment = (
            f"The request appears related to the {scenario} scenario. "
            "The supplied information is sufficient for a preliminary "
            "review of relevant official guidance, but it does not "
            "confirm eligibility or guarantee approval."
        )

    return ResidencyVisaResult(
        status=status,
        scenario=scenario,
        classification_confidence=classification_confidence,
        assessment_confidence=assessment_confidence,
        target_emirate=request.target_emirate,
        detected_facts=detected_facts,
        missing_fields=missing_fields,
        questions=_get_questions(
            missing_fields,
            request.language,
        ),
        matched_sources=_get_sources(
            scenario,
            request.target_emirate,
        ),
        assessment=assessment,
        limitations=[
            "This is informational guidance, not a legal decision.",
            "No visa eligibility or approval is guaranteed.",
            "Source URLs are registered but have not been live-verified "
            "during this request.",
            "Final requirements must be confirmed with ICP or the "
            "relevant emirate authority.",
        ],
        generated_at=now,
        source_registry_checked_at=now,
    )
