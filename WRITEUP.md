# Technical write-up — TalentScout AI 2.0
**Architecture:** A typed LangGraph state separates intake, planning, fetching, analysis and reporting. Conditional routing handles clarification and insufficient relevant postings. Groq ChatGroq binds the Adzuna tool and uses Pydantic structured responses. Deterministic Python computes counts, salary quartiles and normalized skill frequencies from extracted evidence.

**Human-in-the-loop:** The clarification and optional approval nodes call interrupt(). The UI retains the thread ID and resumes with Command(resume=...). MemorySaver retains checkpoints within the process. A session-scoped InMemoryStore remembers the approval preference across runs.

**Failure modes:** Missing credentials stop the UI before graph initialization. Provider errors may limit evidence; search retries are bounded. Missing or predicted salaries are excluded; hourly and monthly rates are annualized with explicit assumptions. LLM relevance and skill extraction can be wrong. Job ads are not a measure of candidate supply, so outlook is provisional. Confidence thresholds (15 and 50 observations) are heuristic sample-size indicators, not statistical guarantees. No live API or graph verification was possible in the build environment; offline tests cover market computations only.

**Next:** Verify live clear and ambiguous runs, add graph integration tests and parallel Send analysis, durable storage, currency conversion and calibrated outlook using independent supply data.
