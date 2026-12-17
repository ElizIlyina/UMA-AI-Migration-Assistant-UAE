
from pathlib import Path

path = Path("app/agents/residency_visa/service.py")
content = path.read_text(encoding="utf-8")


def replace_section(source, start_marker, end_marker, replacement):
    start = source.find(start_marker)
    if start == -1:
        raise ValueError(f"Start marker not found: {start_marker}")

    end = source.find(end_marker, start)
    if end == -1:
        raise ValueError(f"End marker not found: {end_marker}")

    return source[:start] + replacement.rstrip() + "\n\n\n" + source[end:]


# 1. English, Russian and Arabic scenario keywords.

scenario_keywords = r'''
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
        "золотая виза", "голден виза",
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
        "working in the uae", "employer sponsorship",
        "рабочая виза", "работа в оаэ",
        "работа в дубае", "предложение о работе",
        "تأشيرة عمل", "تصريح عمل",
        "عرض عمل", "وظيفة في الإمارات",
        "العمل لدى صاحب عمل في الإمارات",
    ),
}
'''

content = replace_section(
    content,
    "SCENARIO_KEYWORDS:",
    "REQUIRED_CONTEXT:",
    scenario_keywords,
)


# 2. English, Russian and Arabic clarification questions.

questions = r'''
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
        "ar": "ما صلة القرابة بينك وبين الشخص الذي سيكفلك؟",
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
'''

content = replace_section(
    content,
    "QUESTIONS:",
    "SCENARIO_SOURCES:",
    questions,
)


# 3. Safer scenario detection: ties are not guessed.

detect_function = r'''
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
'''

content = replace_section(
    content,
    "def detect_scenario(",
    "def _is_missing(",
    detect_function,
)


# 4. Arabic clarification questions.

get_questions_function = r'''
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
'''

content = replace_section(
    content,
    "def _get_questions(",
    "def _get_sources(",
    get_questions_function,
)


# 5. Localize the general migration-goal question.

old_question = '''                    question=(
                        "What is your main reason for moving to the UAE?"
                        if request.language != "ru"
                        else "Какова ваша основная причина переезда в ОАЭ?"
                    ),'''

new_question = '''                    question={
                        "en": "What is your main reason for moving to the UAE?",
                        "ru": "Какова ваша основная причина переезда в ОАЭ?",
                        "ar": "ما السبب الرئيسي لانتقالك إلى الإمارات؟",
                    }.get(request.language, "What is your main reason for moving to the UAE?"),'''

if old_question not in content:
    raise ValueError("Could not find the undetermined question block.")

content = content.replace(old_question, new_question, 1)

path.write_text(content, encoding="utf-8")

print("Localization update completed.")
print("Arabic scenario keywords and clarification questions added.")
print("Ambiguous scenario detection updated.")
print("General migration question localized.")
