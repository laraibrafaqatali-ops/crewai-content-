"""Tasks, one per agent. Each task receives earlier outputs through `context`."""
from crewai import Agent, Task


def create_tasks(agents: dict[str, Agent]) -> list[Task]:
    research_task = Task(
        description=(
            "Research the topic: {topic}.\n"
            "Collect 5 key findings with statistics, real-world examples, benefits, "
            "challenges and future trends. Keep each finding to 1-2 lines and name its source. "
            "Keep the whole answer under 250 words."
        ),
        expected_output="A bullet list of key findings, each followed by its source.",
        agent=agents["researcher"],
    )

    outline_task = Task(
        description=(
            "Using the research, define the target audience and create a detailed outline "
            "for an article on {topic}: a title, an introduction, 4 sections with "
            "short sub-points, and a conclusion. Keep it under 150 words."
        ),
        expected_output="Target audience description and a section-by-section outline.",
        agent=agents["strategist"],
        context=[research_task],
    )

    write_task = Task(
        description=(
            "Write a structured article of about 450-550 words on {topic} following the "
            "outline. Use only facts from the research. Use Markdown headings."
        ),
        expected_output="A complete Markdown article with title, introduction, sections and conclusion.",
        agent=agents["writer"],
        context=[research_task, outline_task],
    )

    edit_task = Task(
        description=(
            "Review the article for clarity, grammar and consistency. Check every factual "
            "claim against the research. Remove or fix unsupported claims. Return the final "
            "corrected article, then add a short section titled 'Editor Notes' listing what you changed."
        ),
        expected_output="The final polished Markdown article followed by an 'Editor Notes' section.",
        agent=agents["editor"],
        context=[write_task, research_task],
    )

    seo_task = Task(
        description=(
            "Based on the final article, generate: an SEO title (max 60 characters), a meta "
            "description (max 160 characters), 8-10 keywords, and suggested H2/H3 headings."
        ),
        expected_output="SEO title, meta description, keyword list and suggested headings.",
        agent=agents["seo"],
        context=[edit_task],
    )

    return [research_task, outline_task, write_task, edit_task, seo_task]