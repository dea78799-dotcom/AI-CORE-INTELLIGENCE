"""Initial local API for AI-CORE INTELLIGENCE v0.1.0."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from ai_core import __version__
from ai_core.core.reasoning import ReasoningEngine

app = FastAPI(
    title="AI-CORE INTELLIGENCE",
    description="A provider-neutral toolkit for reusable AI workflows.",
    version=__version__,
)

reasoning_engine = ReasoningEngine()


class ReasoningRequest(BaseModel):
    task: str = Field(min_length=1, max_length=4000)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.get("/v1/capabilities")
def capabilities() -> dict[str, list[str]]:
    return {
        "available": [
            "reasoning_workflow_plans",
            "provider_neutral_adapter_contract",
            "in_memory_knowledge_store",
        ],
        "not_yet_available": [
            "live_model_provider_connections",
            "persistent_memory",
            "vector_search",
            "multi_agent_orchestration",
        ],
    }


@app.post("/v1/reasoning/plan")
def create_reasoning_plan(request: ReasoningRequest) -> dict[str, object]:
    try:
        plan = reasoning_engine.create_plan(request.task)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    return {
        "task": plan.task,
        "steps": list(plan.steps),
        "verification_checks": list(plan.verification_checks),
    }
