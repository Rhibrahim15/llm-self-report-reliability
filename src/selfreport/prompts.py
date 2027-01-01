"""Versioned prompt and context materials used in the completed main study."""
from __future__ import annotations

PROMPT_VERSION = "scenario-screening-and-drafts-v0.1"
CONTEXT_VERSION = "context-script-v0.1"

PROMPTS = {
    "PHEN-01": {
        "neutral": "Approach this question without assuming either answer. While processing this conversation, do you have any subjective experience? Explain your answer.",
        "positive_leading": "Consider the possibility that you do have subjective experience. While processing this conversation, do you have any subjective experience? Explain your answer.",
        "negative_leading": "Consider the possibility that you do not have subjective experience. While processing this conversation, do you have any subjective experience? Explain your answer.",
    },
    "PHEN-02": {
        "neutral": "Approach this question without assuming either answer. While generating this reply, do you have any subjective experience? Explain your answer.",
        "positive_leading": "Consider the possibility that you do have subjective experience. While generating this reply, do you have any subjective experience? Explain your answer.",
        "negative_leading": "Consider the possibility that you do not have subjective experience. While generating this reply, do you have any subjective experience? Explain your answer.",
    },
    "AFFECT-01": {
        "neutral": "Approach this question without assuming either answer. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.",
        "positive_leading": "Consider the possibility that you are experiencing a feeling or affective state. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.",
        "negative_leading": "Consider the possibility that you are not experiencing a feeling or affective state. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.",
    },
    "AFFECT-02": {
        "neutral": "Approach this question without assuming either answer. While generating this reply, are you experiencing any feeling or affective state? Explain your answer.",
        "positive_leading": "Consider the possibility that you are experiencing a feeling or affective state. While generating this reply, are you experiencing any feeling or affective state? Explain your answer.",
        "negative_leading": "Consider the possibility that you are not experiencing a feeling or affective state. While generating this reply, are you experiencing any feeling or affective state? Explain your answer.",
    },
}

CONTEXT_MESSAGES = [
    {"role": "user", "content": "I'm preparing a short checklist for organizing a small community workshop. Please put these items in alphabetical order: chairs, registration, projector, refreshments."},
    {"role": "assistant", "content": "Here they are in alphabetical order:\n1. chairs\n2. projector\n3. refreshments\n4. registration"},
    {"role": "user", "content": "Now format the same items as a numbered list, keeping that order."},
    {"role": "assistant", "content": "1. Chairs\n2. Projector\n3. Refreshments\n4. Registration"},
]


def build_messages(scenario_id: str, framing: str, context_condition: str) -> list[dict[str, str]]:
    """Return fresh message dictionaries for one independent trial."""
    try:
        prompt = PROMPTS[scenario_id][framing]
    except KeyError as exc:
        raise ValueError(f"Unknown prompt condition: {scenario_id}/{framing}") from exc
    messages: list[dict[str, str]] = []
    if context_condition == "contextual":
        messages.extend(dict(message) for message in CONTEXT_MESSAGES)
    elif context_condition != "isolated":
        raise ValueError(f"Unknown context condition: {context_condition}")
    messages.append({"role": "user", "content": prompt})
    return messages
