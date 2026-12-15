"""Assembles the crew and runs the full pipeline."""
from crewai import Crew, Process

from .agents import create_agents
from .report import build_report
from .tasks import create_tasks


def build_crew() -> Crew:
    agents = create_agents()
    tasks = create_tasks(agents)
    return Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )


def run_pipeline(topic: str) -> dict:
    if not topic or not topic.strip():
        raise ValueError("Topic must not be empty.")

    crew = build_crew()
    result = crew.kickoff(inputs={"topic": topic.strip()})
    outputs = [t.raw for t in result.tasks_output]
    research, outline, _draft, article, seo = outputs

    report = build_report(topic, research, outline, article, seo)
    return {
        "topic": topic,
        "research": research,
        "outline": outline,
        "article": article,
        "seo": seo,
        "report": report,
    }
