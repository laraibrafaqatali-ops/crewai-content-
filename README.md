# AI Content Research & Generation Platform (CrewAI)

Enter a topic such as **"Impact of Artificial Intelligence in Healthcare"** and five AI agents
collaborate to research it, plan an outline, write an article, fact-check it, optimise it for SEO
and produce a final report.

## Agents (sequential pipeline)

| # | Agent | Responsibility |
|---|-------|----------------|
| 1 | Research Agent | Collects information and key findings (with sources) |
| 2 | Content Strategist | Outline, target audience, sections |
| 3 | Content Writer | Writes the structured article |
| 4 | Editor & Fact-Checker | Clarity, grammar, consistency, verifies claims against research |
| 5 | SEO Agent | SEO title, meta description, keywords, suggested headings |

```
Topic -> Research -> Strategist -> Writer -> Editor/Fact-Checker -> SEO -> Final Report (.md)
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then add your API keys
```

## Run

```bash
# Web UI
streamlit run app.py

# Command line
set PYTHONPATH=src               # Windows; on Linux/Mac: export PYTHONPATH=src
python -m content_platform.main "Impact of Artificial Intelligence in Healthcare"
```

Reports are saved in the `reports/` folder.

## Tests and lint

```bash
pytest -v
ruff check src tests app.py
```

## CI/CD (GitHub Actions)

`.github/workflows/ci-cd.yml`

- **Every pull request / push**: install, lint (ruff), test (pytest).
- **After merge to `main`** (i.e. an approved update): build the Docker image, push it to GHCR and
  trigger the deployment hook.

### One-time GitHub setup
1. Repo -> Settings -> Branches -> add a rule for `main`: *Require a pull request before merging*,
   *Require approvals (1)* and *Require status checks to pass* (select `Lint and test`).
2. Repo -> Settings -> Secrets and variables -> Actions -> add `RENDER_DEPLOY_HOOK_URL`
   (from Render: Service -> Settings -> Deploy Hook). Without it, the deploy step is skipped.
3. On Render, create a Web Service from the Docker image / repo and set `GROQ_API_KEY`,
   `SERPER_API_KEY` and `LLM_MODEL` as environment variables.

## Project structure

```
crewai-content-platform/
├── app.py                      # Streamlit UI
├── src/content_platform/
│   ├── agents.py               # 5 agents
│   ├── tasks.py                # 5 tasks with context chaining
│   ├── crew.py                 # Crew + run_pipeline()
│   ├── report.py               # final report builder
│   └── main.py                 # CLI
├── tests/
├── .github/workflows/ci-cd.yml
├── Dockerfile
├── requirements.txt
└── .env.example
```
