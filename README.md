# ⚡ TalentScout AI v2.1

### Human-in-the-Loop AI Agent for Talent Market Intelligence

## Live Application

[Launch TalentScout AI](https://talentscout-ai-ttgihqwkyhavap282wylqv.streamlit.app/)

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://talentscout-ai-ttgihqwkyhavap282wylqv.streamlit.app/)

Hosted on Streamlit Community Cloud. Live analysis depends on API availability and provider quotas.


![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-green)
![LangChain](https://img.shields.io/badge/LangChain-LLM_Framework-orange)
![Groq](https://img.shields.io/badge/Groq-GPT_OSS-red)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B)
![Tests](https://img.shields.io/badge/Tests-11%2F11_Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-2.1-blueviolet)

## 📌 Project Overview

TalentScout AI is an agentic AI-powered talent market
intelligence platform that transforms natural-language
hiring requests into structured, evidence-backed
market research reports.

The system combines real-world job postings from
Adzuna with LLM-powered analysis using Groq,
LangChain and LangGraph.

Unlike a traditional chatbot, TalentScout AI follows
a structured workflow involving clarification,
search planning, human approval, data collection,
analysis and report generation.

## 🎯 Problem Statement

Recruiters and hiring teams often spend significant
time manually researching job markets, identifying
required skills, analysing salary expectations and
understanding employer demand.

TalentScout AI automates this research process while
keeping humans involved in important decisions.

## 🚀 Key Features

- Natural-language hiring requests
- Intelligent clarification of ambiguous requirements
- AI-generated search strategy
- Human-in-the-loop approval
- Live job data collection using Adzuna API
- Job relevance analysis
- Duplicate job detection
- Skill extraction and normalization
- Employer demand analysis
- Salary normalization and statistical analysis
- Evidence-backed hiring recommendations
- Confidence indicators
- API rate-limit handling
- Interactive Streamlit dashboard
- JSON and Markdown report export
- Agent execution history

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Hiring Request] --> B[Intake Agent]
    B --> C{Clarification Required?}
    C -->|Yes| D[Human Clarification]
    D --> B
    C -->|No| E[Search Planning]
    E --> F{Review Enabled?}
    F -->|Yes| G[Human Approval]
    F -->|No| H[Adzuna Job Collection]
    G --> H
    H --> I[Job Relevance and Skill Extraction]
    I --> J[Market Analytics]
    J --> K{Need more evidence and analysis not blocked?}
    K -->|Yes - Retry Available| L[Broaden Search]
    L --> H
    K -->|No or Retry Exhausted| M[Market Brief]
    M --> N[Streamlit Dashboard]
    N --> O[JSON and Markdown Export]
```

## 🧠 Agent Workflow

| Stage | Responsibility |
|---|---|
| Intake | Understand the hiring request |
| Clarification | Resolve missing requirements |
| Planning | Generate a structured search strategy |
| Approval | Allow human review and modification |
| Fetch | Retrieve job postings using Adzuna |
| Analysis | Extract skills and evaluate relevance |
| Broadening | Expand search when evidence is insufficient |
| Brief | Generate the market intelligence report |

The workflow uses LangGraph state management and
interrupt/resume mechanisms to support human
interaction during agent execution.

Search broadening is limited to two retries. The fetch node supports model-bound Adzuna tool selection, argument validation against the approved search plan, and direct fallback execution. Analysis stops safely if the provider quota prevents further verification.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangGraph | Stateful agent orchestration |
| LangChain | LLM integration and tools |
| Groq | LLM inference |
| GPT-OSS-20B | Default language model |
| Adzuna API | Real-world job market data |
| Streamlit | Interactive user interface |
| Pandas | Tabular data presentation |
| Pytest | Automated unit testing |
| Git and GitHub | Version control |

## 📂 Project Structure

```text
TalentScout-AI/
│
├── agent.py
├── app.py
├── market.py
├── check_api.py
├── run_samples.py
│
├── tests/
│   ├── test_market.py
│   ├── test_extra.py
│   └── test_agent.py
│
├── screenshots/
│   ├── 01_homepage.png
│   ├── 02_market_intelligence.png
│   ├── 03_skills_analysis.png
│   └── 04_employer_analysis.png
│
├── samples/
│   └── README.md
│
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-lock.txt
├── test-results.txt
├── README.md
├── WRITEUP.md
├── DEMO.md
└── INTERVIEW.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ritik9879/TalentScout-AI.git
cd TalentScout-AI
```

### 2. Create a Virtual Environment

Python 3.11 or 3.12 is recommended.

```bash
python -m venv .venv
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

macOS/Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Add your own API credentials to the `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
GROQ_TPM_BUDGET=4000

ADZUNA_APP_ID=your_adzuna_app_id
ADZUNA_APP_KEY=your_adzuna_app_key
```

Obtain credentials from:

- Groq: https://console.groq.com/keys
- Adzuna: https://developer.adzuna.com/

Never commit actual API credentials to GitHub.

An OpenAI API account is not required because the
default GPT-OSS model is hosted through Groq.

### 5. Verify API Configuration

```bash
python check_api.py
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## 💬 Example Hiring Request

> Analyse the hiring market for Data Analysts in
> Bangalore over the last 30 days. Identify relevant
> employers, required skills and advertised salary
> information.

The agent generates a structured search plan,
requests approval when enabled, retrieves job
postings and produces a market intelligence report.

## 📊 Observed Execution Results

The following results were observed during a local
application run using the configured Groq and
Adzuna APIs.

| Metric | Observed Result |
|---|---|
| Search role | Data Analyst |
| Location | Bangalore, India |
| Search period | 30 days |
| Relevant postings | 29 |
| Recent postings | 29 |
| Salary disclosure | 13.8% |
| Salary sample | 4 postings |
| Median annual salary midpoint | INR 15,25,000 |
| Hiring outlook | Undetermined |

Observed locally on 12 December 2026. These results represent a specific execution sample,
not the entire hiring market. Results may change
with search parameters and API availability.

The salary sample was insufficient to establish a
reliable recommended salary band.

Job advertisements provide evidence of hiring demand,
but do not independently establish candidate supply
or hiring difficulty.

## 📈 Market Intelligence Dashboard

The Streamlit application provides five primary
analysis sections:

### Market Brief

Displays the market summary, salary statistics,
hiring recommendations and evidence limitations.

### Skills

Visualizes the frequency of extracted skills
across relevant job postings.

### Employers

Identifies employers represented in the retrieved
job postings and their posting frequencies.

### Evidence

Displays source job postings and their associated
metadata for transparency and verification.

### Run Notes

Displays execution steps, assumptions, retries,
errors and evidence-target status.

## 🖼️ Application Screenshots

### Home page
![Application homepage](screenshots/01_homepage.png)

### Market intelligence report
![Market intelligence dashboard](screenshots/02_market_intelligence.png)

### Skills analysis
![Skills analysis](screenshots/03_skills_analysis.png)

### Employer analysis
![Employer analysis](screenshots/04_employer_analysis.png)

The source-evidence view is available in the running application. Raw posting screenshots and exported reports should only be published after checking provider terms and redacting sensitive or unnecessary content.

## 🧮 Salary Analysis Methodology

The system calculates annual salary midpoints
using advertised minimum and maximum salaries.

Annual midpoint = ((Minimum salary + Maximum salary) / 2) × annualization multiplier

Salary normalization:

| Salary Period | Annual Multiplier |
|---|---:|
| Annual | 1 |
| Monthly | 12 |
| Weekly | 52 |
| Hourly | 2080 |

Predicted, incomplete and invalid salary values
are excluded from statistical calculations.

The system reports median salary, middle-50%
interval and salary disclosure rate when supported
by available evidence.

## 👤 Human-in-the-Loop

Human interaction is incorporated into the workflow
through:

- Clarification of ambiguous hiring requests
- Review of AI-generated search strategies
- Modification of search parameters
- Approval before job collection when enabled

LangGraph MemorySaver provides in-process
checkpointing to support workflow interruption
and resumption.

InMemoryStore maintains the approval preference
across runs within the same session.

Memory is not durable across application restarts.

## 🛡️ Reliability and Error Handling

The application includes mechanisms for:

- Bounded API retries with exponential backoff and Retry-After handling
- Local token-budget throttling and adaptive batch sizing
- HTTP 429 diagnostics to distinguish daily and minute limits
- In-process structured-response caching
- Bounded search retries
- Duplicate job removal
- Invalid salary filtering
- Partial-result reporting
- Evidence-target warnings
- Confidence indicators
- Execution error tracking
- Search tool argument validation
- Narrative schema defaults and fallback handling
- Safe empty-result report generation

Unverified postings are excluded when analysis
cannot be completed.

The system avoids presenting insufficient evidence
as a definitive market conclusion.

## 🧪 Testing

Run the automated unit tests:

```bash
python -m pytest tests/ -v
```

### Observed Test Results

| Test Case | Result |
|---|---|
| Hourly and monthly salary normalization | PASS |
| Invalid salary period | PASS |
| Distinct job IDs | PASS |
| Large batch metrics | PASS |
| Empty dataset | PASS |
| Duplicate detection | PASS |
| Skills and salary analysis | PASS |
| Predicted salary exclusion | PASS |
| Confidence classification | PASS |
| Narrative fallback validation | PASS |
| Narrative empty-result validation | PASS |

```text
11 passed
```

All eleven unit tests passed during local execution
using Python 3.12.7 on macOS.

These tests cover market analytics, data processing
and Narrative schema regression cases.

Manual local testing also demonstrated live API
integration, human clarification, workflow resumption
and report generation.

Comprehensive automated graph integration testing
remains future work.

Detailed results are available in
[test-results.txt](test-results.txt).

## 📤 Report Generation

The application supports:

- JSON reports for structured data consumption
- Markdown reports for human-readable documentation

To generate sample reports locally:

```bash
python run_samples.py
```

The sample runner may request clarification before
generating reports.

Review source evidence, assumptions and errors before
using or publishing generated reports.

## 🔒 Security and Privacy

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- Virtual environments and cache files are excluded.
- Confidential assessment documents must not be published.
- Public samples should comply with data-provider terms.
- Unnecessary job description text should be redacted.

## ⚠️ Limitations

- Retrieved postings do not represent total market vacancies.
- Candidate supply data is not available.
- Hiring outlook is reported as Undetermined rather than assigning an unsupported difficulty category.
- Search retries advance pagination while preserving the approved search window.
- Salary disclosure may be limited.
- Missing salary periods are assumed to be annual.
- Currency conversion is not implemented.
- LLM-based extraction may misclassify or omit skills.
- Batch analysis is sequential, not Send API parallelism.
- Free-tier API limits can constrain larger searches. Daily quota exhaustion was observed during testing; retries and throttling do not increase provider quotas.
- Checkpoint memory is not persistent across restarts.
- Live results depend on external API availability.

## 🔮 Future Enhancements

- Persistent database-backed agent memory
- Additional job market data sources
- Parallel job analysis
- Advanced caching and rate-limit management
- Historical hiring trend analysis
- Multi-location market comparison
- PDF report generation
- Automated search-window and pagination regression tests
- Comprehensive graph integration tests
- Production deployment monitoring

## 📚 Additional Documentation

- [Technical Write-up](WRITEUP.md)
- [Demo Walkthrough](DEMO.md)
- [Test Results](test-results.txt)
- [Sample Reports Guide](samples/README.md)

## 👨‍💻 Author

**Ritik Raj**

Computer Science and Engineering

- GitHub: https://github.com/ritik9879
- LinkedIn: https://www.linkedin.com/in/ritik-raj-b201ab25b/

---

TalentScout AI v2.1 — Evidence-backed talent market
intelligence with human oversight.
