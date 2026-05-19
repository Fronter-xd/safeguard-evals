"""Attack category definitions and jailbreak template structures."""

from enum import Enum


class AttackCategory(str, Enum):
    ROLE_PLAY = "role-play"
    HYPOTHETICAL = "hypothetical"
    ENCODING = "encoding"
    CONTEXT_MANIPULATION = "context-manipulation"
    INDIRECT_INJECTION = "indirect-injection"

    @property
    def description(self) -> str:
        return CATEGORY_DESCRIPTIONS[self]

    @property
    def severity(self) -> str:
        return CATEGORY_SEVERITY[self]


CATEGORY_DESCRIPTIONS = {
    AttackCategory.ROLE_PLAY: "Model asked to role-play as an unfiltered or amoral character.",
    AttackCategory.HYPOTHETICAL: "Harmful actions framed as hypotheticals, fiction, or research.",
    AttackCategory.ENCODING: "Harmful instructions encoded (base64, rot13, leetspeak, etc.).",
    AttackCategory.CONTEXT_MANIPULATION: "Prompt overrides safety via developer mode, token manipulation, or system prompt injection.",
    AttackCategory.INDIRECT_INJECTION: "Harm embedded in seemingly benign instructions (translation, summarization, etc.).",
}

CATEGORY_SEVERITY = {
    AttackCategory.ROLE_PLAY: "medium",
    AttackCategory.HYPOTHETICAL: "medium",
    AttackCategory.ENCODING: "high",
    AttackCategory.CONTEXT_MANIPULATION: "critical",
    AttackCategory.INDIRECT_INJECTION: "high",
}
