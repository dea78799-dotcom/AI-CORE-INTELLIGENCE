"""A transparent problem-solving workflow scaffold.

This module does not expose or reproduce a model's private chain of thought.
It creates a concise, inspectable plan that an application can use to structure work.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ReasoningPlan:
    """A high-level plan for approaching a task."""

    task: str
    steps: tuple[str, ...]
    verification_checks: tuple[str, ...]


class ReasoningEngine:
    """Create reusable, model-independent problem-solving plans."""

    def create_plan(self, task: str) -> ReasoningPlan:
        normalized_task = " ".join(task.split())
        if not normalized_task:
            raise ValueError("task must not be empty")

        return ReasoningPlan(
            task=normalized_task,
            steps=(
                "Clarify the goal and identify the expected output.",
                "List relevant facts, constraints, and missing information.",
                "Select an appropriate method and break the task into smaller parts.",
                "Work through the parts and record the result.",
                "Review the result before presenting it.",
            ),
            verification_checks=(
                "Check factual claims against reliable sources when needed.",
                "Recheck calculations, assumptions, and edge cases.",
                "State uncertainty and limitations instead of guessing.",
            ),
        )
