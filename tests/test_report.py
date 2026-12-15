from content_platform.report import build_report, save_report, slugify


def test_slugify():
    assert slugify("Impact of AI in Healthcare!") == "impact-of-ai-in-healthcare"
    assert slugify("???") == "report"


def test_build_report_contains_all_sections():
    report = build_report("AI", "research text", "outline text", "article text", "seo text")
    for expected in ["# Content Report: AI", "SEO Package", "Final Article", "Content Outline", "Research Findings"]:
        assert expected in report
    assert "article text" in report


def test_save_report(tmp_path):
    path = save_report("My Topic", "hello", folder=str(tmp_path))
    assert path.name == "my-topic.md"
    assert path.read_text(encoding="utf-8") == "hello"
