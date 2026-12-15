import pytest

pytest.importorskip("crewai")

from content_platform.agents import create_agents  # noqa: E402
from content_platform.crew import run_pipeline  # noqa: E402
from content_platform.tasks import create_tasks  # noqa: E402


@pytest.fixture(autouse=True)
def fake_keys(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.delenv("SERPER_API_KEY", raising=False)


def test_five_agents_created():
    agents = create_agents()
    assert set(agents) == {"researcher", "strategist", "writer", "editor", "seo"}


def test_five_tasks_with_context_chain():
    tasks = create_tasks(create_agents())
    assert len(tasks) == 5
    research, outline, write, edit, seo = tasks
    assert outline.context == [research]
    assert research in write.context and outline in write.context
    assert write in edit.context and research in edit.context
    assert seo.context == [edit]


def test_empty_topic_rejected():
    with pytest.raises(ValueError):
        run_pipeline("   ")
