# TalentScout AI 2.0
Groq-powered hiring research agent using LangGraph, LangChain, Adzuna and Streamlit. No OpenAI account required. The default GPT-OSS model is hosted by Groq.

## Setup (Python 3.11 or 3.12)
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Fill `.env` with fresh Groq and Adzuna credentials from https://console.groq.com/keys and https://developer.adzuna.com/. Never commit `.env`. Then:
```bash
python check_api.py
streamlit run app.py
python -m pytest -q
python run_samples.py
```
The sample runner prompts for clarification and writes actual JSON/Markdown locally. Inspect evidence and errors before submitting. No live samples are bundled because credentials were not available.

## Architecture
START → intake → clarify (interrupt, resume on same thread, return to intake) or plan → optional approval interrupt → fetch (model-bound tool) → analyse → broaden (max twice) or brief → END. State includes request, intake, questions, answers, plan, postings, retries, errors, analysis and brief. MemorySaver checkpoints are in-process. The sidebar stores the approval preference in a LangGraph InMemoryStore across runs in the same session; it is not durable across restarts.

## Limitations
Job counts are retrieved relevant unique IDs, not total market vacancies. No candidate supply data; outlook is directional and a zero-evidence outlook is explicitly a placeholder. Salary midpoint quartiles use annual local currency, assuming annual when the provider omits period; explicit hourly/monthly/weekly rates use 2080/12/52 multipliers. Predicted and invalid salaries excluded. No currency conversion. LLM extraction can misclassify or omit skills. Batch analysis is sequential (12 postings per call), not Send API parallelism. Free API limits may constrain large runs. The app and graph could not be executed in the build environment because dependencies could not be downloaded (DNS failure). Offline metric tests and Python compilation were run. Deployment and recorded demo remain user tasks.

## Submission
Create a public GitHub repository, commit code and verified samples, include WRITEUP.md and record a 2–3 minute walkthrough using DEMO.md. Do not include the confidential assessment PDF or credentials. Check provider terms before publishing job descriptions; redact unnecessary description text from public samples.
