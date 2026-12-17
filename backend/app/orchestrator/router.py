
import re

from app.agents.registry import AGENTS


def _keyword_matches(keyword: str, message: str) -> bool:
    keyword = keyword.casefold()
    message = message.casefold()

    # English keywords must match complete words or phrases.
    if keyword.isascii():
        pattern = (
            r"(?<![a-z0-9_])"
            + re.escape(keyword)
            + r"(?![a-z0-9_])"
        )
        return re.search(pattern, message) is not None

    # Preserve substring matching for Russian and Arabic.
    return keyword in message


def route_request(message: str) -> list[dict[str, str]]:
    matched_agents: list[dict[str, str]] = []

    for agent in AGENTS:
        matched_keywords = [
            keyword
            for keyword in agent.keywords
            if _keyword_matches(keyword, message)
        ]

        if matched_keywords:
            matched_agents.append({
                "agent": agent.name,
                "reason": (
                    "Detected relevant terms: "
                    + ", ".join(matched_keywords)
                ),
            })

    return matched_agents
