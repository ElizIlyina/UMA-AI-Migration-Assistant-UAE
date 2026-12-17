
from app.agents.employment.sources import (
    get_employment_sources,
    get_source_registry_checked_at,
)
from app.schemas.employment.request import EmploymentRequest
from app.schemas.employment.response import EmploymentResult


SCENARIO_KEYWORDS = {
    "job_search": {
        "en": (
            "find a job", "looking for a job", "job search",
            "employment opportunities", "looking for work",
            "vacancy", "career","finding a job", "find a job", "looking for a job", "job search", 
            "job hunting", "employment opportunities", "looking for work",
        ),
        "ru": (
            "ищу работу", "поиск работы", "найти работу",
            "вакансия", "трудоустройство", "работа в оаэ",
        ),
        "ar": (
            "أبحث عن عمل", "البحث عن وظيفة", "فرصة عمل",
            "وظائف شاغرة",
        ),
    },
    "job_offer": {
        "en": (
            "job offer", "offer letter", "employment offer",
            "received an offer",
        ),
        "ru": (
            "предложение о работе", "оффер", "получил предложение",
            "приглашение на работу",
        ),
        "ar": (
            "عرض عمل", "عرض وظيفي",
        ),
    },
    "work_permit": {
        "en": (
            "work permit", "work authorization",
            "employment permit",
        ),
        "ru": (
            "разрешение на работу", "рабочее разрешение",
            "допуск к работе",
        ),
        "ar": (
            "تصريح العمل", "إذن العمل",
        ),
    },
    "employment_contract": {
        "en": (
            "employment contract", "labor contract",
            "labour contract", "contract termination",
            "notice period", "end of service",
        ),
        "ru": (
            "трудовой договор", "рабочий контракт",
            "увольнение", "испытательный срок",
            "срок уведомления", "выходное пособие",
        ),
        "ar": (
            "عقد العمل", "إنهاء العقد", "فترة الإشعار",
            "مكافأة نهاية الخدمة",
        ),
    },
    "freelance": {
        "en": (
            "freelance", "freelancer", "freelance permit",
            "self employed", "self-employed",
        ),
        "ru": (
            "фриланс", "фрилансер", "самозанятый",
            "фриланс-лицензия",
        ),
        "ar": (
            "عمل حر", "مستقل", "تصريح العمل الحر",
        ),
    },
    "remote_work": {
        "en": (
            "remote work", "work remotely", "work from home",
            "virtual work",
        ),
        "ru": (
            "удаленная работа", "удалённая работа",
            "работать удаленно", "работать удалённо",
        ),
        "ar": (
            "العمل عن بعد", "العمل من المنزل",
        ),
    },
}


QUESTIONS = {
    "en": {
        "general": "Are you looking for a job, reviewing an offer, or asking about a work permit or employment contract?",
        "profession": "What is your profession or target job role?",
        "experience": "How many years of relevant work experience do you have?",
        "offer": "Have you already received a job offer?",
    },
    "ru": {
        "general": "Вы ищете работу, проверяете предложение работодателя или хотите узнать о разрешении на работу либо трудовом договоре?",
        "profession": "Какая у вас профессия или желаемая должность?",
        "experience": "Сколько лет у вас опыта работы по специальности?",
        "offer": "Вы уже получили предложение о работе?",
    },
    "ar": {
        "general": "هل تبحث عن وظيفة أم تراجع عرض عمل أم تستفسر عن تصريح العمل أو عقد العمل؟",
        "profession": "ما مهنتك أو الوظيفة التي تستهدفها؟",
        "experience": "كم سنة من الخبرة العملية لديك؟",
        "offer": "هل تلقيت عرض عمل بالفعل؟",
    },
}


GUIDANCE = {
    "job_search": {
        "en": "Overseas job-search plan: tailor an English CV and LinkedIn profile to a specific role; build a target list of UAE employers and verify vacancies on official career pages and reputable platforms; apply directly and track every application; prepare a portfolio, references and evidence of experience; during interviews clarify salary, benefits, work location, whether the employer is mainland or free-zone, and who will arrange the work permit and residence process. Do not travel to work on a visit status or pay anyone for a job offer or recruitment.",
        "ru": "План поиска из-за рубежа: подготовьте англоязычное резюме под конкретную должность и LinkedIn-профиль; составьте список работодателей в Dubai/UAE и проверяйте вакансии на официальных карьерных страницах и надёжных площадках; откликайтесь адресно и фиксируйте контакты; заранее подготовьте портфолио, рекомендации и подтверждения опыта; на интервью уточняйте зарплату, льготы, место работы, тип компании (mainland/free zone) и кто оформляет разрешение на работу и резидентскую визу. Не приезжайте работать по туристическому статусу и не платите за оффер или трудоустройство.",
        "ar": "خطة البحث من خارج الإمارات: خصّص سيرتك الذاتية باللغة الإنجليزية وملف LinkedIn لوظيفة محددة؛ أنشئ قائمة بالشركات المستهدفة وتحقق من الوظائف عبر صفحات التوظيف الرسمية والمنصات الموثوقة؛ قدّم مباشرةً وتابع طلباتك؛ جهّز نماذج أعمالك والمراجع وإثبات الخبرة؛ وخلال المقابلات استوضح الراتب والمزايا ومكان العمل وما إذا كانت الشركة في البر الرئيسي أو منطقة حرة ومن سيتولى تصريح العمل والإقامة. لا تبدأ العمل بتأشيرة زيارة ولا تدفع مقابل عرض عمل أو توظيف.",
    },
    "job_offer": {
        "en": "Review the employer identity, written offer, salary, benefits, job title, and proposed work authorization process before accepting.",
        "ru": "Перед принятием предложения проверьте работодателя, письменный оффер, зарплату, льготы, должность и порядок оформления разрешения на работу.",
        "ar": "تحقق من هوية صاحب العمل والعرض المكتوب والراتب والمزايا والمسمى الوظيفي وإجراءات تصريح العمل قبل القبول.",
    },
    "work_permit": {
        "en": "Check the applicable work permit category and requirements with MOHRE or the relevant free-zone authority.",
        "ru": "Уточните подходящую категорию разрешения на работу и требования в MOHRE или соответствующем органе свободной экономической зоны.",
        "ar": "تحقق من فئة تصريح العمل والمتطلبات لدى MOHRE أو الجهة المختصة بالمنطقة الحرة.",
    },
    "employment_contract": {
        "en": "Keep a copy of your employment contract and verify its terms, salary, working arrangements, notice period, and applicable dispute process.",
        "ru": "Сохраните копию трудового договора и проверьте его условия, зарплату, режим работы, срок уведомления и порядок разрешения трудовых споров.",
        "ar": "احتفظ بنسخة من عقد العمل وتحقق من شروطه والراتب وساعات العمل وفترة الإشعار وإجراءات تسوية النزاعات.",
    },
    "freelance": {
        "en": "Verify the appropriate freelance or self-employment permit and whether the chosen activity requires a separate licence.",
        "ru": "Уточните подходящее разрешение для фриланса или самостоятельной деятельности и необходимость отдельной лицензии.",
        "ar": "تحقق من تصريح العمل الحر المناسب وما إذا كان النشاط يتطلب ترخيصاً منفصلاً.",
    },
    "remote_work": {
        "en": "Clarify whether you will work for a UAE employer or a foreign employer, as the applicable residency and work arrangements may differ.",
        "ru": "Уточните, будете ли вы работать на работодателя из ОАЭ или иностранную компанию: требования к резидентству и работе могут различаться.",
        "ar": "حدد ما إذا كنت ستعمل لدى صاحب عمل في الإمارات أو لدى شركة أجنبية، فقد تختلف ترتيبات الإقامة والعمل.",
    },
}


LIMITATIONS = {
    "en": [
        "This is preliminary employment guidance, not legal advice.",
        "Rules may differ for mainland companies, free zones, domestic workers, and government employment.",
        "Verify current requirements with MOHRE or the relevant authority before making decisions.",
    ],
    "ru": [
        "Это предварительная информация о трудоустройстве, а не юридическая консультация.",
        "Правила могут различаться для mainland-компаний, свободных зон, домашних работников и государственных организаций.",
        "Перед принятием решений проверяйте актуальные требования в MOHRE или соответствующем ведомстве.",
    ],
    "ar": [
        "هذه إرشادات أولية بشأن العمل وليست استشارة قانونية.",
        "قد تختلف القواعد بين شركات البر الرئيسي والمناطق الحرة والعمالة المنزلية والجهات الحكومية.",
        "تحقق من المتطلبات الحالية لدى MOHRE أو الجهة المختصة قبل اتخاذ القرارات.",
    ],
}


def detect_employment_scenario(
    message: str,
    language: str,
) -> tuple[str, int]:
    normalized = message.casefold()
    scores = {}

    for scenario, translations in SCENARIO_KEYWORDS.items():
        score = sum(
            1
            for keyword in translations.get(language, ())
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


def analyze_employment_request(
    request: EmploymentRequest,
) -> EmploymentResult:
    language = request.language

    scenario, score = detect_employment_scenario(
        request.message,
        language,
    )

    context = request.employment_context

    if scenario == "undetermined" and context.employment_type:
        scenario = {
            "full_time": "job_search",
            "part_time": "job_search",
            "freelance": "freelance",
            "remote": "remote_work",
            "internship": "job_search",
            "undetermined": "undetermined",
        }[context.employment_type]

    if scenario == "undetermined":
        return EmploymentResult(
            status="needs_clarification",
            scenario="undetermined",
            classification_confidence="low",
            target_emirate=request.target_emirate,
            missing_fields=["employment_goal"],
            questions=[QUESTIONS[language]["general"]],
            matched_sources=get_employment_sources("job_search"),
            guidance=[],
            limitations=LIMITATIONS[language],
            source_registry_checked_at=get_source_registry_checked_at(),
        )

    missing_fields = []
    questions = []

    if scenario == "job_search":
        if not context.profession:
            missing_fields.append("profession")
            questions.append(QUESTIONS[language]["profession"])

        if context.experience_years is None:
            missing_fields.append("experience_years")
            questions.append(QUESTIONS[language]["experience"])

    if scenario == "job_offer" and context.has_job_offer is None:
        missing_fields.append("has_job_offer")
        questions.append(QUESTIONS[language]["offer"])

    detected_facts = []

    if context.profession:
        detected_facts.append(f"Profession: {context.profession}")

    if context.experience_years is not None:
        detected_facts.append(
            f"Experience: {context.experience_years} years"
        )

    if context.target_salary_aed:
        detected_facts.append(
            f"Target salary: {context.target_salary_aed} AED"
        )

    if context.has_job_offer is not None:
        detected_facts.append(
            f"Has job offer: {context.has_job_offer}"
        )

    if any(term in request.message.casefold() for term in ("outside the uae", "outside uae", "not in the uae", "за пределами оаэ", "нахожусь не в оаэ")):
        detected_facts.append("Applicant is currently outside the UAE")

    status = (
        "needs_clarification"
        if missing_fields
        else "preliminary_guidance"
    )

    return EmploymentResult(
        status=status,
        scenario=scenario,
        classification_confidence=(
            "high" if score >= 2 else "medium"
        ),
        target_emirate=request.target_emirate,
        detected_facts=detected_facts,
        missing_fields=missing_fields,
        questions=questions,
        matched_sources=get_employment_sources(scenario),
        guidance=[GUIDANCE[scenario][language]],
        limitations=LIMITATIONS[language],
        source_registry_checked_at=get_source_registry_checked_at(),
    )
