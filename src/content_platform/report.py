"""Builds the final Markdown report from the agents' outputs."""
from datetime import datetime
from pathlib import Path


def build_report(topic: str, research: str, outline: str, article: str, seo: str) -> str:
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    return (
        f"# Content Report: {topic}\n\n"
        f"_Generated on {stamp} by the CrewAI Content Platform_\n\n"
        f"---\n\n## 1. SEO Package\n\n{seo.strip()}\n\n"
        f"---\n\n## 2. Final Article\n\n{article.strip()}\n\n"
        f"---\n\n## 3. Content Outline\n\n{outline.strip()}\n\n"
        f"---\n\n## 4. Research Findings\n\n{research.strip()}\n"
    )


def slugify(text: str) -> str:
    cleaned = "".join(c.lower() if c.isalnum() else "-" for c in text)
    return "-".join(part for part in cleaned.split("-") if part)[:60] or "report"


def save_report(topic: str, content: str, folder: str = "reports") -> Path:
    out_dir = Path(folder)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{slugify(topic)}.md"
    path.write_text(content, encoding="utf-8")
    return path
