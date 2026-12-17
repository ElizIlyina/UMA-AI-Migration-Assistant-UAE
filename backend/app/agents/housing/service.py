
from app.agents.housing.sources import (
    get_housing_sources,
    get_source_registry_checked_at,
)
from app.schemas.housing.request import HousingRequest
from app.schemas.housing.response import HousingResult


SCENARIO_KEYWORDS = {
    "rent": {
        "en": (
            "rent", "rental", "lease", "tenant",
            "landlord", "apartment for rent",
        ),
        "ru": (
            "аренда", "арендовать", "снять квартиру",
            "снять жилье", "съём", "съем",
            "арендодатель", "договор аренды",
        ),
        "ar": (
            "إيجار", "استئجار", "أستأجر",
            "شقة للإيجار", "عقد إيجار",
        ),
    },
    "buy": {
        "en": (
            "buy a property", "buy an apartment",
            "purchase a property", "real estate purchase",
            "buy a house", "property investment",
        ),
        "ru": (
            "купить квартиру", "купить жилье",
            "покупка недвижимости", "купить дом",
            "приобрести недвижимость",
        ),
        "ar": (
            "شراء عقار", "شراء شقة",
            "أريد شراء", "شراء منزل",
        ),
    },
    "temporary_accommodation": {
        "en": (
            "temporary accommodation", "short stay",
            "hotel", "hostel", "serviced apartment",
            "temporary housing", "short-term rental",
        ),
        "ru": (
            "временное жилье", "временное жильё",
            "отель", "гостиница", "хостел",
            "временное размещение", "краткосрочная аренда",
        ),
        "ar": (
            "سكن مؤقت", "إقامة مؤقتة",
            "فندق", "شقة فندقية",
        ),
    },
}


QUESTIONS = {
    "en": {
        "accommodation_type": "Are you looking to rent, buy, or arrange temporary accommodation?",
        "target_area": "Which area or city in the UAE are you considering?",
        "monthly_budget_aed": "What is your approximate housing budget in AED?",
        "bedrooms": "How many bedrooms do you need?",
        "move_in_date": "When do you plan to move in?",
        "furnished": "Do you need furnished accommodation?",
        "family_size": "How many people will live in the accommodation?",
        "lease_duration_months": "How long do you plan to rent for, in months?",
        "has_residence_visa": "Do you currently have a valid UAE residence visa?",
        "has_emirates_id": "Do you currently have an Emirates ID?",
    },
    "ru": {
        "accommodation_type": "Вы хотите арендовать, купить или временно снять жильё?",
        "target_area": "В каком эмирате или районе ОАЭ вы планируете жить?",
        "monthly_budget_aed": "Какой у вас примерный бюджет на жильё в дирхамах ОАЭ?",
        "bedrooms": "Сколько спален вам необходимо?",
        "move_in_date": "Когда вы планируете заселиться?",
        "furnished": "Вам нужно меблированное жильё?",
        "family_size": "Сколько человек будет проживать?",
        "lease_duration_months": "На какой срок вы планируете аренду в месяцах?",
        "has_residence_visa": "Есть ли у вас действующая резидентская виза ОАЭ?",
        "has_emirates_id": "Есть ли у вас Emirates ID?",
    },
    "ar": {
        "accommodation_type": "هل ترغب في الاستئجار أم الشراء أم الإقامة المؤقتة؟",
        "target_area": "في أي إمارة أو منطقة في الإمارات ترغب في السكن؟",
        "monthly_budget_aed": "ما ميزانيتك التقريبية للسكن بالدرهم الإماراتي؟",
        "bedrooms": "كم عدد غرف النوم التي تحتاج إليها؟",
        "move_in_date": "متى تخطط للانتقال إلى السكن؟",
        "furnished": "هل تحتاج إلى سكن مفروش؟",
        "family_size": "كم عدد الأشخاص الذين سيقيمون في السكن؟",
        "lease_duration_months": "ما مدة الإيجار التي تخطط لها بالأشهر؟",
        "has_residence_visa": "هل لديك حالياً تأشيرة إقامة سارية في الإمارات؟",
        "has_emirates_id": "هل لديك حالياً بطاقة الهوية الإماراتية؟",
    },
}


LIMITATIONS = {
    "en": [
        "This is preliminary housing guidance, not legal or financial advice.",
        "Rental and purchase conditions may differ between emirates and properties.",
        "Source links are registered but have not necessarily been verified live during this request.",
        "Prices, availability, deposits and fees must be confirmed with the relevant provider or authority.",
        "Do not share passport numbers, Emirates ID numbers or payment card details.",
    ],
    "ru": [
        "Это предварительная информационная помощь, а не юридическая или финансовая консультация.",
        "Условия аренды и покупки могут различаться в зависимости от эмирата и объекта.",
        "Ссылки на источники зарегистрированы, но не обязательно проверялись в реальном времени.",
        "Цены, доступность, депозиты и сборы необходимо уточнять у соответствующего поставщика услуг или органа.",
        "Не отправляйте номера паспорта, Emirates ID или банковских карт.",
    ],
    "ar": [
        "هذه إرشادات أولية للسكن وليست استشارة قانونية أو مالية.",
        "قد تختلف شروط الإيجار والشراء حسب الإمارة والعقار.",
        "تم تسجيل روابط المصادر، ولكن لم يتم بالضرورة التحقق منها مباشرة أثناء هذا الطلب.",
        "يجب التأكد من الأسعار والتوافر والودائع والرسوم لدى الجهة المعنية.",
        "لا تشارك أرقام جواز السفر أو الهوية الإماراتية أو البطاقات المصرفية.",
    ],
}


GUIDANCE = {
    "en": {
        "rent": [
            "Define your preferred area, budget, property size and intended move-in date.",
            "Before signing, review the tenancy contract, payment schedule, deposit and any agency fees.",
            "For a Dubai rental, check the applicable Ejari registration process through the Dubai Land Department.",
            "Confirm utility connection requirements with the relevant provider.",
        ],
        "buy": [
            "Define your budget, preferred area, property type and intended use.",
            "Verify ownership eligibility and property details with the relevant authority before committing.",
            "Review all transaction costs, payment terms and contract conditions with qualified professionals.",
            "For Dubai properties, consult the Dubai Land Department for official procedures.",
        ],
        "temporary_accommodation": [
            "Compare the total cost, location, length of stay and cancellation conditions.",
            "Confirm whether utilities, internet, cleaning and other services are included.",
            "Check the accommodation provider's registration and booking terms.",
            "Plan how and when you will transition to longer-term accommodation.",
        ],
        "undetermined": [
            "Clarify whether you need rental, purchase or temporary accommodation.",
            "Specify your preferred emirate and approximate budget.",
        ],
    },
    "ru": {
        "rent": [
            "Определите район, бюджет, размер жилья и предполагаемую дату заселения.",
            "До подписания проверьте договор аренды, график платежей, депозит и возможную комиссию агентства.",
            "Для аренды в Дубае уточните применимую процедуру регистрации Ejari через Dubai Land Department.",
            "Уточните условия подключения коммунальных услуг у соответствующего поставщика.",
        ],
        "buy": [
            "Определите бюджет, район, тип недвижимости и цель покупки.",
            "До принятия обязательств проверьте право собственности и сведения об объекте через компетентный орган.",
            "Изучите все расходы по сделке, условия оплаты и договора с квалифицированными специалистами.",
            "Для недвижимости в Дубае изучите официальные процедуры Dubai Land Department.",
        ],
        "temporary_accommodation": [
            "Сравните полную стоимость, расположение, срок проживания и условия отмены бронирования.",
            "Уточните, включены ли коммунальные услуги, интернет, уборка и другие сервисы.",
            "Проверьте условия бронирования и регистрацию поставщика услуг размещения.",
            "Продумайте, когда и как вы перейдёте к долгосрочному жилью.",
        ],
        "undetermined": [
            "Уточните, что вам нужно: аренда, покупка или временное жильё.",
            "Укажите желаемый эмират и примерный бюджет.",
        ],
    },
    "ar": {
        "rent": [
            "حدد المنطقة والميزانية وحجم السكن وتاريخ الانتقال المتوقع.",
            "راجع عقد الإيجار وجدول الدفع والتأمين ورسوم الوساطة قبل التوقيع.",
            "بالنسبة إلى الإيجار في دبي، تحقق من إجراءات تسجيل إيجاري لدى دائرة الأراضي والأملاك.",
            "تحقق من متطلبات توصيل الخدمات لدى المزود المعني.",
        ],
        "buy": [
            "حدد الميزانية والمنطقة ونوع العقار والغرض من الشراء.",
            "تحقق من أهلية التملك وتفاصيل العقار لدى الجهة المختصة قبل الالتزام.",
            "راجع تكاليف المعاملة وشروط الدفع والعقد مع مختصين مؤهلين.",
            "بالنسبة إلى عقارات دبي، راجع الإجراءات الرسمية لدى دائرة الأراضي والأملاك.",
        ],
        "temporary_accommodation": [
            "قارن التكلفة الإجمالية والموقع ومدة الإقامة وشروط الإلغاء.",
            "تحقق مما إذا كانت الخدمات والمرافق والإنترنت والتنظيف مشمولة.",
            "راجع شروط الحجز وتسجيل مزود الإقامة.",
            "خطط للانتقال إلى سكن طويل الأجل.",
        ],
        "undetermined": [
            "حدد ما إذا كنت تحتاج إلى الإيجار أو الشراء أو الإقامة المؤقتة.",
            "اذكر الإمارة والميزانية التقريبية.",
        ],
    },
}


def detect_housing_scenario(
    message: str,
    language: str,
) -> tuple[str, int]:
    normalized = message.casefold()

    scores = {
        scenario: sum(
            1
            for keyword in keywords.get(language, ())
            if keyword.casefold() in normalized
        )
        for scenario, keywords in SCENARIO_KEYWORDS.items()
    }

    highest_score = max(scores.values(), default=0)

    if highest_score == 0:
        return "undetermined", 0

    winners = [
        scenario
        for scenario, score in scores.items()
        if score == highest_score
    ]

    if len(winners) != 1:
        return "undetermined", highest_score

    return winners[0], highest_score


def _get_missing_fields(
    scenario: str,
    context,
) -> list[str]:
    required_fields = {
        # Only the core planning facts block a preliminary recommendation.
        # Bedrooms, household size and lease duration refine the shortlist but
        # should not prevent the agent from returning useful initial guidance.
        "rent": [
            "target_area",
            "monthly_budget_aed",
            "move_in_date",
        ],
        "buy": [
            "target_area",
            "monthly_budget_aed",
        ],
        "temporary_accommodation": [
            "target_area",
            "monthly_budget_aed",
            "move_in_date",
        ],
    }

    missing = []

    for field in required_fields.get(scenario, []):
        value = getattr(context, field, None)

        if value is None or value == "":
            missing.append(field)

    return missing


def _get_questions(
    missing_fields: list[str],
    language: str,
) -> list[str]:
    localized_questions = QUESTIONS.get(
        language,
        QUESTIONS["en"],
    )

    return [
        localized_questions[field]
        for field in missing_fields
        if field in localized_questions
    ]


def analyze_housing_request(
    request: HousingRequest,
) -> HousingResult:
    scenario, score = detect_housing_scenario(
        request.message,
        request.language,
    )

    context = request.housing_context

    if scenario == "undetermined" and context.accommodation_type:
        scenario = {
            "rent": "rent",
            "buy": "buy",
            "temporary": "temporary_accommodation",
        }[context.accommodation_type]

    if scenario == "undetermined":
        return HousingResult(
            status="undetermined",
            scenario="undetermined",
            classification_confidence="low",
            target_emirate=request.target_emirate,
            missing_fields=[
                "accommodation_type",
                "target_area",
                "monthly_budget_aed",
            ],
            questions=_get_questions(
                [
                    "accommodation_type",
                    "target_area",
                    "monthly_budget_aed",
                ],
                request.language,
            ),
            matched_sources=get_housing_sources(
                "temporary_accommodation"
            ),
            guidance=GUIDANCE[request.language]["undetermined"],
            limitations=LIMITATIONS[request.language],
            source_registry_checked_at=get_source_registry_checked_at(),
        )

    missing_fields = _get_missing_fields(
        scenario,
        context,
    )

    detected_facts = []

    if context.target_area:
        detected_facts.append(
            f"Preferred area: {context.target_area}"
        )

    if context.monthly_budget_aed is not None:
        detected_facts.append(
            f"Budget: {context.monthly_budget_aed:g} AED"
        )

    if context.bedrooms is not None:
        detected_facts.append(
            f"Bedrooms: {context.bedrooms}"
        )

    if context.move_in_date:
        detected_facts.append(
            f"Move-in date: {context.move_in_date}"
        )

    if context.furnished is not None:
        detected_facts.append(
            "Furnished accommodation requested: "
            + ("yes" if context.furnished else "no")
        )

    if context.family_size is not None:
        detected_facts.append(
            f"Occupants: {context.family_size}"
        )

    if context.lease_duration_months is not None:
        detected_facts.append(
            f"Lease duration: {context.lease_duration_months} months"
        )

    if context.has_residence_visa is not None:
        detected_facts.append(
            "Residence visa status provided"
        )

    if context.has_emirates_id is not None:
        detected_facts.append(
            "Emirates ID status provided"
        )

    return HousingResult(
        status=(
            "needs_clarification"
            if missing_fields
            else "preliminary_guidance"
        ),
        scenario=scenario,
        classification_confidence=(
            "high" if score >= 2 else "medium"
        ),
        target_emirate=request.target_emirate,
        detected_facts=detected_facts,
        missing_fields=missing_fields,
        questions=_get_questions(
            missing_fields,
            request.language,
        ),
        matched_sources=get_housing_sources(scenario),
        guidance=GUIDANCE[request.language][scenario],
        limitations=LIMITATIONS[request.language],
        source_registry_checked_at=get_source_registry_checked_at(),
    )
