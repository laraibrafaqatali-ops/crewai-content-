"""Streamlit UI: streamlit run app.py"""
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent / "src"))
load_dotenv()

from content_platform.crew import run_pipeline  # noqa: E402
from content_platform.report import save_report, slugify  # noqa: E402

st.set_page_config(page_title="AI Content Research Platform", page_icon="📝", layout="wide")
st.title("📝 AI Content Research & Generation Platform")
st.caption("Research → Strategy → Writing → Editing & Fact-check → SEO, powered by CrewAI")

topic = st.text_input("Topic", placeholder="Impact of Artificial Intelligence in Healthcare")

if st.button("Generate", type="primary", disabled=not topic.strip()):
    with st.spinner("Agents are working... this can take a few minutes."):
        try:
            result = run_pipeline(topic)
        except Exception as exc:  # show a friendly error in the UI
            st.error(f"Pipeline failed: {exc}")
            st.stop()

    save_report(topic, result["report"])
    st.success("Report is ready.")

    tabs = st.tabs(["Final Article", "SEO", "Outline", "Research", "Full Report"])
    tabs[0].markdown(result["article"])
    tabs[1].markdown(result["seo"])
    tabs[2].markdown(result["outline"])
    tabs[3].markdown(result["research"])
    tabs[4].markdown(result["report"])

    st.download_button(
        "Download report (.md)",
        data=result["report"],
        file_name=f"{slugify(topic)}.md",
        mime="text/markdown",
    )
