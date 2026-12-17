
import logging
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

from app.agents.documents.service import analyze_documents_request
from app.agents.employment.service import analyze_employment_request
from app.agents.government_routing.service import (
    analyze_government_routing_request,
)
from app.agents.housing.service import analyze_housing_request
from app.agents.residency_visa.service import analyze_residency_request

from app.orchestrator.router import route_request
from app.orchestrator.context_extractor import enrich_contexts

from app.schemas.documents.request import DocumentsRequest
from app.schemas.employment.request import EmploymentRequest
from app.schemas.government_routing.request import GovernmentRoutingRequest
from app.schemas.housing.request import HousingRequest
from app.schemas.orchestrator.request import OrchestratorRequest
from app.schemas.orchestrator.response import (
    AgentTask,
    OrchestratorResponse,
)
from app.schemas.residency_visa.request import ResidencyVisaRequest


logger = logging.getLogger(__name__)


def _build_agent_summary(
    tasks: list[AgentTask],
    language: str,
) -> tuple[str, list[str]]:

    completed = [
        task.agent for task in tasks
        if task.status == "completed"
    ]

    clarification = [
        task.agent for task in tasks
        if task.status == "requires_clarification"
    ]

    planned = [
        task.agent for task in tasks
        if task.status == "planned"
    ]

    failed = [
        task.agent for task in tasks
        if task.status == "failed"
    ]

    labels = {
        "en": {
            "completed": "Completed",
            "clarification": "Needs clarification",
            "planned": "Not yet implemented",
            "failed": "Failed",
        },
        "ru": {
            "completed": "Завершено",
            "clarification": "Требуется уточнение",
            "planned": "Ожидает реализации",
            "failed": "Ошибка выполнения",
        },
        "ar": {
            "completed": "مكتمل",
            "clarification": "يتطلب توضيحاً",
            "planned": "لم يتم تنفيذه بعد",
            "failed": "فشل التنفيذ",
        },
    }

    text = labels.get(language, labels["en"])

    sections = []

    for key, agents in (
        ("completed", completed),
        ("clarification", clarification),
        ("planned", planned),
        ("failed", failed),
    ):
        if agents:
            sections.append(
                f"{text[key]}: {', '.join(agents)}"
            )

    if language == "ru":
        summary = (
            "Результаты обработки запроса: "
            + (
                "; ".join(sections)
                if sections
                else "нет активных задач"
            )
            + "."
        )

        next_steps = []

        if clarification:
            next_steps.append(
                "Ответьте на уточняющие вопросы соответствующих агентов."
            )

        if planned:
            next_steps.append(
                "Для оставшихся направлений потребуется подключение "
                "соответствующих специализированных агентов."
            )

        if failed:
            next_steps.append(
                "Повторите обработку задач, завершившихся ошибкой."
            )

        if completed:
            next_steps.append(
                "Проверьте полученные рекомендации перед принятием решений."
            )

        if not tasks:
            next_steps.append(
                "Опишите подробнее вашу ситуацию и цель переезда."
            )

    elif language == "ar":
        summary = (
            "ملخص معالجة الطلب: "
            + (
                "؛ ".join(sections)
                if sections
                else "لا توجد مهام نشطة"
            )
            + "."
        )

        next_steps = []

        if clarification:
            next_steps.append(
                "يرجى الإجابة عن أسئلة التوضيح الخاصة بالوكلاء المعنيين."
            )

        if planned:
            next_steps.append(
                "تحتاج المجالات المتبقية إلى وكلاء متخصصين."
            )

        if failed:
            next_steps.append(
                "يرجى إعادة معالجة المهام التي فشل تنفيذها."
            )

        if completed:
            next_steps.append(
                "راجع الإرشادات والتوصيات قبل اتخاذ القرارات."
            )

        if not tasks:
            next_steps.append(
                "يرجى تقديم مزيد من التفاصيل حول وضعك وهدف الانتقال."
            )

    else:
        summary = (
            "Request processing summary: "
            + (
                "; ".join(sections)
                if sections
                else "no active tasks"
            )
            + "."
        )

        next_steps = []

        if clarification:
            next_steps.append(
                "Answer the clarification questions from the relevant agents."
            )

        if planned:
            next_steps.append(
                "The remaining domains require their specialist agents "
                "to be implemented."
            )

        if failed:
            next_steps.append(
                "Retry the tasks that failed during processing."
            )

        if completed:
            next_steps.append(
                "Review the recommendations before making decisions."
            )

        if not tasks:
            next_steps.append(
                "Provide more details about your situation and migration goal."
            )

    return summary, next_steps


def _get_task_status(agent: str, result) -> str:
    if result is None:
        return "failed"

    status = result.status

    if agent == "residency_visa":
        return (
            "completed"
            if status == "preliminary_assessment"
            else "requires_clarification"
        )

    if agent in {
        "documents",
        "housing",
        "employment",
        "government_routing",
    }:
        return (
            "completed"
            if status == "preliminary_guidance"
            else "requires_clarification"
        )

    return "planned"



def _build_migration_roadmap(language: str) -> list[str]:
    """Return a conservative, editable 12-week planning template."""
    roadmaps = {
        "en": [
            "Weeks 1–2 — Confirm the migration route: define the work or study goal, shortlist the appropriate visa/residency pathway, verify passport validity, and list documents that may need translation or attestation.",
            "Weeks 3–4 — Prepare the job and document package: tailor the CV, collect certificates and references, check document names/dates, and confirm attestation requirements with the receiving authority before paying for services.",
            "Weeks 5–8 — Progress applications: apply and interview with employers, assess written offers carefully, confirm who is responsible for work authorisation and residency, and compare housing areas against the stated budget.",
            "Weeks 9–10 — Prepare arrival logistics: proceed only when the appropriate entry/residency arrangements are confirmed; organise temporary accommodation, keep digital and paper copies, and plan essential expenses.",
            "Weeks 11–12 — Settle after arrival: complete the applicable immigration and identity steps, finalise a compliant tenancy and required registrations, and verify healthcare, banking and other services through official channels.",
        ],
        "ru": [
            "Недели 1–2 — Уточнить маршрут переезда: определить цель (работа/учёба/семья), выбрать предварительный визовый сценарий, проверить срок действия паспорта и составить список документов для возможного перевода или легализации.",
            "Недели 3–4 — Подготовить пакет для работы и документов: адаптировать резюме, собрать дипломы и рекомендации, проверить написание имён и дат, заранее уточнить у принимающего органа требования к легализации.",
            "Недели 5–8 — Продвигать заявки: откликаться на вакансии и проходить интервью, проверять письменные предложения, выяснять, кто оформляет разрешение на работу и резидентскую визу, сопоставлять районы жилья с бюджетом.",
            "Недели 9–10 — Подготовить приезд: планировать поездку только после подтверждения подходящего въездного/резидентского основания; организовать временное жильё, копии документов и резерв на первоначальные расходы.",
            "Недели 11–12 — Начать обустройство: пройти применимые иммиграционные и идентификационные процедуры, оформить аренду и необходимые регистрации, уточнить медицинские, банковские и другие услуги по официальным каналам.",
        ],
        "ar": [
            "الأسبوعان 1–2 — تحديد مسار الانتقال: تحديد الهدف واختيار مسار أولي للتأشيرة أو الإقامة والتحقق من صلاحية جواز السفر وحصر الوثائق التي قد تحتاج إلى ترجمة أو تصديق.",
            "الأسبوعان 3–4 — تجهيز ملف العمل والوثائق: إعداد السيرة الذاتية وجمع الشهادات والمراجع والتحقق من الأسماء والتواريخ وتأكيد متطلبات التصديق مع الجهة المستلمة.",
            "الأسابيع 5–8 — متابعة الطلبات: التقدم للوظائف وإجراء المقابلات ومراجعة عروض العمل المكتوبة وتحديد مسؤولية تصريح العمل والإقامة ومقارنة السكن بالميزانية.",
            "الأسبوعان 9–10 — تجهيز الوصول: لا تخطط للسفر إلا بعد تأكيد أساس الدخول أو الإقامة المناسب، ورتب السكن المؤقت ونسخ الوثائق والميزانية الأولية.",
            "الأسبوعان 11–12 — بدء الاستقرار: استكمل إجراءات الهجرة والهوية المنطبقة وسجل عقد الإيجار والخدمات المطلوبة وتحقق من الخدمات الصحية والمصرفية عبر القنوات الرسمية.",
        ],
    }
    return roadmaps.get(language, roadmaps["en"])

def process_request(
    request: OrchestratorRequest,
) -> OrchestratorResponse:

    planned_tasks = route_request(request.message)

    applicant_context, document_context, housing_context, employment_context = enrich_contexts(
        message=request.message,
        target_emirate=request.target_emirate,
        applicant=request.applicant_context,
        documents=request.document_context,
        housing=request.housing_context,
        employment=request.employment_context,
    )

    detected_agents = {
        item["agent"] for item in planned_tasks
    }

    results = {}
    errors = set()
    jobs = {}

    # Residency Visa
    if "residency_visa" in detected_agents:
        visa_request = ResidencyVisaRequest(
            message=request.message,
            language=request.language,
            target_emirate=request.target_emirate,
            applicant_context=applicant_context,
        )

        jobs["residency_visa"] = (
            analyze_residency_request,
            visa_request,
        )

    # Documents
    if "documents" in detected_agents:
        document_request = DocumentsRequest(
            message=request.message,
            language=request.language,
            target_emirate=request.target_emirate,
            document_context=document_context,
        )

        jobs["documents"] = (
            analyze_documents_request,
            document_request,
        )

    # Housing
    if "housing" in detected_agents:
        housing_request = HousingRequest(
            message=request.message,
            language=request.language,
            target_emirate=request.target_emirate,
            housing_context=housing_context,
        )

        jobs["housing"] = (
            analyze_housing_request,
            housing_request,
        )

    # Employment
    if "employment" in detected_agents:
        employment_request = EmploymentRequest(
            message=request.message,
            language=request.language,
            target_emirate=request.target_emirate,
            employment_context=employment_context,
        )

        jobs["employment"] = (
            analyze_employment_request,
            employment_request,
        )

    # Government Routing
    if "government_routing" in detected_agents:
        government_request = GovernmentRoutingRequest(
            message=request.message,
            language=request.language,
            target_emirate=request.target_emirate,
        )

        jobs["government_routing"] = (
            analyze_government_routing_request,
            government_request,
        )

    # Execute detected agents concurrently.
    if jobs:
        with ThreadPoolExecutor(
            max_workers=len(jobs)
        ) as executor:

            futures = {
                name: executor.submit(function, agent_request)
                for name, (function, agent_request) in jobs.items()
            }

            for name, future in futures.items():
                try:
                    results[name] = future.result()

                except Exception:
                    logger.exception(
                        "Agent execution failed: %s",
                        name,
                    )
                    errors.add(name)

    # Collect individual results.
    residency_visa_result = results.get("residency_visa")
    documents_result = results.get("documents")
    housing_result = results.get("housing")
    employment_result = results.get("employment")
    government_routing_result = results.get("government_routing")

    # Build task statuses.
    tasks = []

    for item in planned_tasks:
        agent = item["agent"]

        if agent in errors:
            task_status = "failed"
        else:
            task_status = _get_task_status(
                agent,
                results.get(agent),
            )

        tasks.append(
            AgentTask(
                agent=agent,
                reason=item["reason"],
                status=task_status,
            )
        )

    # Determine overall request status.
    if not tasks:
        status = "accepted"
        message = (
            "Request received, but no specialized migration domain "
            "was detected. Please provide more details."
        )

    elif all(
        task.status == "completed"
        for task in tasks
    ):
        status = "completed"
        message = (
            "All detected specialist agents completed their tasks. "
            "Human approval is still required."
        )

    elif all(
        task.status == "failed"
        for task in tasks
    ):
        status = "failed"
        message = (
            "All detected specialist agents failed during processing. "
            "Please try again later."
        )

    else:
        status = "accepted"
        message = (
            "Migration request processed by available specialist agents. "
            "Some tasks require clarification, remain planned, or failed."
        )

    # Build multilingual summary and next steps.
    agent_summary, next_steps = _build_agent_summary(
        tasks,
        request.language,
    )

    return OrchestratorResponse(
        request_id=str(uuid4()),
        status=status,
        detected_domains=[
            task.agent for task in tasks
        ],
        tasks=tasks,
        message=message,
        agent_summary=agent_summary,
        next_steps=next_steps,
        migration_roadmap=_build_migration_roadmap(request.language),
        language=request.language,
        target_emirate=request.target_emirate,
        requires_human_approval=True,
        residency_visa_result=residency_visa_result,
        documents_result=documents_result,
        housing_result=housing_result,
        employment_result=employment_result,
        government_routing_result=government_routing_result,
    )
