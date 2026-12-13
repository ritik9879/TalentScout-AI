# Technical Write-up — TalentScout AI v2.1

## Architecture

TalentScout AI is an evidence-backed hiring market research agent developed using Python, LangGraph, LangChain, Groq, Adzuna and Streamlit.

The system uses a typed LangGraph state to manage request intake, clarification, search planning, human approval, job retrieval, relevance analysis and report generation.

## Human-in-the-Loop

The agent identifies ambiguous hiring requests and pauses execution using LangGraph interrupts. Users can provide clarification, review search strategies and approve search plans before job retrieval.

MemorySaver maintains workflow checkpoints within the running process, while InMemoryStore maintains session-level approval preferences.

## Tool Calling and Validation

The Groq language model selects the bound Adzuna search tool. Generated arguments are validated against the approved search plan. A direct fallback mechanism is available when valid model-generated tool calls cannot be obtained.

Search retries are bounded, and duplicate successful searches are prevented.

## Evidence-Based Analysis

The system analyses retrieved job postings, extracts relevant skills and calculates market metrics using deterministic Python functions.

Salary analysis excludes predicted and invalid salary values. Available salary periods are normalized to annual values.

## Testing and Validation

- All 11 automated tests passed, including nine market computation tests and two Narrative regression tests.
- Live Groq and Adzuna integration was demonstrated.
- Model-driven tool execution was verified.
- Ambiguous request clarification and workflow resumption were demonstrated.
- Empty-result report generation was demonstrated without the previous Narrative validation crash.

## Deployment

The application is hosted using Streamlit Community Cloud.

Source code: https://github.com/ritik9879/TalentScout-AI

Live application: https://talentscout-ai-ttgihqwkyhavap282wylqv.streamlit.app/

## Limitations

Job advertisements measure advertised demand rather than candidate supply. Therefore, hiring outlook is reported as Undetermined, which intentionally differs from the assessment's three outlook categories.

LLM-based relevance classification and skill extraction may contain errors. Salary confidence depends on available evidence. Provider rate limits can restrict analysis completeness.

Search retries preserve the approved search window and advance pagination. Workflow checkpoints are not durable across process restarts.

## Future Enhancements

- Comprehensive automated graph integration tests.
- Automated search-window and pagination regression tests.
- Parallel batch analysis using LangGraph Send.
- Persistent checkpoint storage.
- Independent candidate supply data.
- Improved relevance classification and confidence calibration.