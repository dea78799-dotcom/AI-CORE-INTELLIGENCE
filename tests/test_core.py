import pytest

from ai_core.core.knowledge import InMemoryKnowledgeStore
from ai_core.core.reasoning import ReasoningEngine


def test_reasoning_engine_creates_a_plan():
    plan = ReasoningEngine().create_plan("  Explain photosynthesis  ")
    assert plan.task == "Explain photosynthesis"
    assert len(plan.steps) >= 3
    assert plan.verification_checks


def test_reasoning_engine_rejects_empty_task():
    with pytest.raises(ValueError):
        ReasoningEngine().create_plan("   ")


def test_knowledge_store_adds_and_searches_items():
    store = InMemoryKnowledgeStore()
    store.add("biology-1", "Plants use photosynthesis to convert light energy.")
    results = store.search("photosynthesis light")
    assert len(results) == 1
    assert results[0].identifier == "biology-1"


def test_knowledge_store_returns_no_results_for_blank_query():
    store = InMemoryKnowledgeStore()
    store.add("note-1", "A sample note.")
    assert store.search("   ") == []
