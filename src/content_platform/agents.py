"""The five CrewAI agents (fast, low-verbosity configuration)."""
import os

from crewai import LLM, Agent

# Qwen first: it handles the Research Agent's search tool reliably.
# Groq's free tier limits tokens per minute PER MODEL, so agents rotate over models.
DEFAULT_MODELS = "groq/qwen/qwen3.8-27b,groq/openai/gpt-oss-120b,groq/openai/gpt-oss-20b"


def get_models() -> list[str]:
    raw = os.getenv("LLM_MODELS", DEFAULT_MODELS)
    return [m.strip() for m in raw.split(",") if m.strip()]


def get_llm(model: str | None = None) -> LLM:
    model = model or get_models()[0]
    api_key = os.getenv("GROQ_API_KEY") or os.getenv("GEMINI_API_KEY") or "missing-key"
    max_tokens = int(os.getenv("LLM_MAX_TOKENS", "2000"))  # counts towards Groq's TPM limit
    if "qwen" in model:
        # Groq free tier allows only ~1000 OUTPUT tokens per minute on Qwen
        max_tokens = min(max_tokens, 700)
    return LLM(
        model=model,
        api_key=api_key,
        temperature=0.3,
        max_tokens=max_tokens,
        reasoning_effort=os.getenv("LLM_REASONING", "low"),  # less "thinking" = faster
        timeout=120,
        max_retries=4,
    )


def get_search_tools() -> list:
    """Return the web search tool only when SERPER_API_KEY is configured."""
    if not os.getenv("SERPER_API_KEY"):
        return []
    from crewai_tools import SerperDevTool

    return [SerperDevTool()]


def create_agents(llm: LLM | None = None) -> dict[str, Agent]:
    models = get_models()

    def pick(i: int) -> LLM:
        return llm or get_llm(models[i % len(models)])

    common = {"allow_delegation": False, "max_iter": 3, "verbose": False}

    research_agent = Agent(
        role="Senior Research Analyst",
        goal="Collect accurate, relevant information about {topic} and identify the key findings.",
        backstory=(
            "You are a meticulous researcher who finds credible facts and statistics and "
            "always notes the source. Use only the search tool you were given; never try "
            "to open files or browse pages directly."
        ),
        tools=get_search_tools(),
        llm=pick(0),
        **common,
    )

    strategist_agent = Agent(
        role="Content Strategist",
        goal="Turn the research on {topic} into a clear outline for a defined target audience.",
        backstory="You pick the audience and angle and organise ideas into a logical structure.",
        llm=pick(1),
        **common,
    )

    writer_agent = Agent(
        role="Content Writer",
        goal="Write an engaging, well-structured article on {topic} using the research and outline.",
        backstory="You explain complex subjects simply and never invent facts missing from the research.",
        llm=pick(2),
        **common,
    )

    editor_agent = Agent(
        role="Editor and Fact-Checker",
        goal="Improve clarity, grammar and consistency, and verify every claim against the research.",
        backstory="You remove or flag unsupported claims and return a polished final article.",
        llm=pick(3),
        **common,
    )

    seo_agent = Agent(
        role="SEO Specialist",
        goal="Generate an SEO title, meta description, keywords and suggested headings for the article on {topic}.",
        backstory="You optimise content for search engines while keeping it natural and useful.",
        llm=pick(4),
        **common,
    )

    return {
        "researcher": research_agent,
        "strategist": strategist_agent,
        "writer": writer_agent,
        "editor": editor_agent,
        "seo": seo_agent,
    }