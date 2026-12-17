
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
        language=request.language,
        target_emirate=request.target_emirate,
        requires_human_approval=True,
        residency_visa_result=residency_visa_result,
        documents_result=documents_result,
        housing_result=housing_result,
        employment_result=employment_result,
        government_routing_result=government_routing_result,
    )
