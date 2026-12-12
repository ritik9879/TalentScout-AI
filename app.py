import os
import uuid
import json
import re
import streamlit as st
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from agent import build, markdown, Command
from langgraph.store.memory import InMemoryStore

# =========================================================
# ENVIRONMENT CONFIGURATION
# =========================================================

load_dotenv(Path(__file__).resolve().parent / ".env")

st.set_page_config(
    page_title="TalentScout AI | Market Intelligence",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# PROFESSIONAL UI
# =========================================================

st.markdown("""
<style>

.stApp {
    background: #0b1120;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(
        120deg, #172554, #164e63, #134e4a
    );
    padding: 35px;
    border: 1px solid #334155;
    border-radius: 22px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: white;
    margin: 10px 0;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
}

.hero small {
    color: #67e8f9;
    letter-spacing: 2px;
    font-weight: 700;
}

[data-testid="stMetric"] {
    background: #162237;
    border: 1px solid #334155;
    padding: 22px;
    border-radius: 16px;
}

[data-testid="stMetricValue"] {
    color: #67e8f9;
}

.stButton button {
    border-radius: 10px;
    min-height: 45px;
    font-weight: 600;
}

.stButton button[kind="primary"] {
    background: linear-gradient(90deg, #2563eb, #0891b2);
    border: none;
    color: white;
}

.stDownloadButton button {
    border-radius: 10px;
    width: 100%;
}

.stTextInput input,
.stTextArea textarea {
    border-radius: 10px;
}

.info-card {
    background: #162237;
    border: 1px solid #334155;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 15px;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 13px;
}

</style>

<div class="hero">
    <small>AI-POWERED TALENT INTELLIGENCE</small>
    <h1>🔎 TalentScout AI 2.1</h1>
    <p>
        Evidence-backed hiring intelligence powered by
        LangGraph, Groq and Adzuna.
    </p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "result": {},
    "error": None,
    "error_details": None,
    "completed_steps": [],
    "request_input": "",
    "config": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

if "store" not in st.session_state:
    st.session_state.store = InMemoryStore()

# =========================================================
# SAFE ERROR DETAILS
# =========================================================

def safe_error_details(exc):
    message = str(exc)

    # Remove known credentials from displayed errors
    for key in (
        "GROQ_API_KEY",
        "OPENAI_API_KEY",
        "ADZUNA_APP_ID",
        "ADZUNA_APP_KEY"
    ):
        secret = os.getenv(key)

        if secret:
            message = message.replace(secret, "[REDACTED]")

    message = re.sub(
        r"(gsk_|sk-)[A-Za-z0-9_-]+",
        "[REDACTED]",
        message
    )

    return message


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("⚡ TalentScout")
    st.caption("Talent Intelligence Workspace")

    st.divider()

    st.subheader("API Configuration")

    required_keys = {
        "GROQ_API_KEY": "Groq LLM",
        "ADZUNA_APP_ID": "Adzuna App ID",
        "ADZUNA_APP_KEY": "Adzuna API"
    }

    missing = []

    for key, label in required_keys.items():

        if os.getenv(key):
            st.success(f"{label}: Configured")
        else:
            st.error(f"{label}: Missing")
            missing.append(key)

    st.caption("Configured credentials are not necessarily verified.")

    st.divider()

    st.subheader("Model Configuration")

    model = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-20b"
    )

    st.code(model, language=None)

    st.caption("Provider: Groq")
    st.caption("Jobs data: Adzuna")

    st.divider()

    st.subheader("Agent Settings")

    pref = st.session_state.store.get(
        ("preferences",),
        "settings"
    )

    approve = st.checkbox(
        "Review search plan",
        value=pref.value.get("approve", True) if pref else True
    )

    st.session_state.store.put(
        ("preferences",),
        "settings",
        {"approve": approve}
    )

    debug_mode = st.toggle(
        "Developer debugging",
        value=True,
        help="Display sanitized provider error details."
    )

    st.divider()

    if st.button(
        "🔄 Reset Workspace",
        width="stretch"
    ):

        for key in (
            "result",
            "error",
            "error_details",
            "completed_steps",
            "config",
            "graph",
            "request_input"
        ):
            st.session_state.pop(key, None)

        st.rerun()

    st.divider()

    st.caption("TalentScout AI v2.1")
    st.caption("Human-in-the-loop market research agent")

# =========================================================
# VALIDATE CONFIGURATION
# =========================================================

if missing:

    st.error("Missing API credentials")

    st.code(
        "\n".join(missing),
        language=None
    )

    st.info(
        "Add the missing credentials to your .env file "
        "and restart Streamlit."
    )

    st.stop()

# =========================================================
# INITIALIZE LANGGRAPH
# =========================================================

if "graph" not in st.session_state:

    try:

        with st.spinner("Initializing AI agent..."):

            st.session_state.graph = build(
                store=st.session_state.store
            )

    except Exception as exc:

        st.error(
            f"Agent initialization failed: "
            f"{type(exc).__name__}"
        )

        if debug_mode:
            st.code(
                safe_error_details(exc),
                language=None
            )

        st.stop()

g = st.session_state.graph

# =========================================================
# APPLICATION OVERVIEW
# =========================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("AI Provider", "Groq")
c2.metric("Data Source", "Adzuna")
c3.metric("Workflow", "LangGraph")
c4.metric("Human Review", "Enabled")

st.divider()

# =========================================================
# USER INPUT
# =========================================================

st.subheader("🎯 Start Market Research")

st.caption(
    "Enter a job role, location and optional hiring "
    "requirements to generate a talent market brief."
)

request = st.text_input(
    "Hiring request",
    placeholder="Data Analyst, Bangalore, India",
    key="request_input"
)

with st.expander("Example hiring requests"):

    st.code("Data Analyst, Bangalore, India")
    st.code("Software Engineer, Austin, Texas")
    st.code("Engineer, Texas")
    st.code("Senior Python Developer, London")
    st.code("Machine Learning Engineer, Hyderabad, India")

# =========================================================
# AGENT EXECUTION
# =========================================================

def run(value):

    st.session_state.error = None
    st.session_state.error_details = None

    status = st.status(
        "🚀 Agent workflow running",
        expanded=True
    )

    current_step = "Starting agent"

    try:

        for event in g.stream(
            value,
            st.session_state.config,
            stream_mode="updates"
        ):

            for node in event:

                if node == "__interrupt__":
                    status.write("⏸️ Waiting for human input")
                    continue

                current_step = node

                label = node.replace("_", " ").title()

                status.write(f"✓ {label}")

                st.session_state.completed_steps.append(
                    node
                )

        snapshot = g.get_state(
            st.session_state.config
        )

        result = dict(snapshot.values)

        interrupts = [
            item
            for task in snapshot.tasks
            for item in task.interrupts
        ]

        if interrupts:

            result["__interrupt__"] = interrupts

            status.update(
                label="⏸️ Workflow paused for human input",
                state="complete",
                expanded=True
            )

        else:

            result.pop("__interrupt__", None)

            status.update(
                label="✅ Agent workflow completed",
                state="complete",
                expanded=False
            )

        st.session_state.result = result

    except Exception as exc:

        code = getattr(exc, "status_code", None)

        error_name = type(exc).__name__

        error_details = safe_error_details(exc)

        st.session_state.error = (
            f"{error_name}"
            + (f" (HTTP {code})" if code else "")
        )

        st.session_state.error_details = error_details

        st.session_state.result = {}

        status.update(
            label="❌ Agent execution failed",
            state="error",
            expanded=True
        )

        status.write(
            f"Last completed or reported step: {current_step}"
        )

        # Print sanitized error to VS Code terminal
        print("\n" + "=" * 60)
        print("TALENTSCOUT AGENT ERROR")
        print("Error type:", error_name)
        print("HTTP status:", code)
        print("Last reported step:", current_step)
        print("Error details:", error_details)
        print("=" * 60 + "\n")


# =========================================================
# START NEW ANALYSIS
# =========================================================

if st.button(
    "🚀 Start New Analysis",
    type="primary",
    width="stretch"
):

    if not request.strip():

        st.warning("Please enter a hiring request.")

    else:

        st.session_state.config = {
            "configurable": {
                "thread_id": str(uuid.uuid4())
            },
            "recursion_limit": 80
        }

        st.session_state.result = {}
        st.session_state.completed_steps = []

        run({
            "request": request.strip(),
            "approve": approve,
            "retries": 0
        })

# =========================================================
# ERROR DASHBOARD
# =========================================================

if st.session_state.get("error"):

    st.error(
        "Agent execution failed: "
        + st.session_state.error
    )

    error_text = (
        st.session_state.get("error_details") or ""
    ).lower()

    if "400" in st.session_state.error:

        st.warning(
            "The provider rejected the request. "
            "Check the model parameters, structured output "
            "schema and tool-calling configuration."
        )

    elif "401" in st.session_state.error:

        st.warning(
            "Authentication failed. Verify your API key."
        )

    elif "429" in st.session_state.error:

        st.warning(
            "API quota or rate limit reached. "
            "Wait before retrying and check provider limits."
        )

    elif "timeout" in error_text:

        st.warning(
            "The provider timed out. Try again later."
        )

    if debug_mode:

        with st.expander(
            "🛠️ Actual Provider Error — Debug Details",
            expanded=True
        ):

            st.code(
                st.session_state.get(
                    "error_details",
                    "No additional details"
                ),
                language=None
            )

            st.caption(
                "Review these details before sharing. "
                "Known API credentials have been redacted."
            )

# =========================================================
# WORKFLOW PROGRESS
# =========================================================

if st.session_state.completed_steps:

    with st.expander(
        "📍 Agent Execution History",
        expanded=False
    ):

        for index, step in enumerate(
            st.session_state.completed_steps,
            start=1
        ):

            st.write(
                f"{index}. ✓ "
                f"{step.replace('_', ' ').title()}"
            )

# =========================================================
# HUMAN-IN-THE-LOOP
# =========================================================

r = st.session_state.get("result", {})

if r.get("__interrupt__"):

    interrupt_value = r["__interrupt__"][0].value

    st.divider()

    with st.container(border=True):

        st.subheader("👤 Human Review Required")

        st.info(
            "The AI agent has paused. Your input is required "
            "before the workflow can continue."
        )

        if interrupt_value["kind"] == "clarify":

            st.markdown("### Clarification Questions")

            for index, question in enumerate(
                interrupt_value["questions"],
                start=1
            ):

                st.write(f"**Question {index}:** {question}")

            answer = st.text_area(
                "Your answers",
                placeholder=(
                    "Provide the requested role, location "
                    "or other hiring details."
                ),
                key=(
                    "answer_"
                    + str(st.session_state.config)
                    + str(len(r.get("answers", [])))
                )
            )

            if st.button(
                "▶ Resume Analysis",
                type="primary"
            ):

                if not answer.strip():

                    st.warning(
                        "Please provide your answers."
                    )

                else:

                    run(Command(resume=answer.strip()))
                    st.rerun()

        else:

            st.markdown("### Review Search Strategy")

            st.caption(
                "Approve or edit the proposed search plan "
                "before collecting job postings."
            )

            plan = st.text_area(
                "Search plan",
                value=json.dumps(
                    interrupt_value["plan"],
                    indent=2
                ),
                height=250,
                key="plan_" + str(st.session_state.config)
            )

            if st.button(
                "✅ Approve and Fetch Jobs",
                type="primary"
            ):

                try:

                    approved_plan = json.loads(plan)

                    if not isinstance(approved_plan, dict):
                        raise ValueError(
                            "Search plan must be a JSON object."
                        )

                except ValueError as exc:

                    st.error(f"Invalid search plan: {exc}")

                else:

                    run(Command(resume=approved_plan))
                    st.rerun()

# =========================================================
# FINAL MARKET INTELLIGENCE DASHBOARD
# =========================================================

if r.get("brief"):

    b = r["brief"]
    m = r["analysis"]["metrics"]
    rec = b["recommendations"]

    st.divider()

    if b.get("run_notes", {}).get("analysis_blocked"):
        st.warning("Partial report: analysis interrupted; unverified jobs excluded.")
    else:
        st.success("Market intelligence report generated.")

    st.header("📊 Talent Market Intelligence")

    # -----------------------------------------------------
    # KPI CARDS
    # -----------------------------------------------------

    a, c, d, e = st.columns(4)

    a.metric(
        "Relevant Postings",
        m["count"]
    )

    c.metric(
        "Recent Postings",
        m["recent_30_days"],
        help="Postings from the last 30 days"
    )

    d.metric(
        "Salary Disclosure",
        f"{m['salary_share']:.1%}"
    )

    median = m.get("median")

    e.metric(
        "Median Annual Salary",
        (
            (f"₹{median / 100000:.2f} LPA" if rec.get("currency") == "INR" else f"{rec.get('currency', '')} {median:,.0f}")
            if median is not None
            else "Unavailable"
        )
    )

    # -----------------------------------------------------
    # HIRING OUTLOOK
    # -----------------------------------------------------

    outlook = b.get("hiring_outlook", "Unavailable")

    if outlook == "Favourable":

        st.success(f"Hiring Outlook: {outlook}")

    elif outlook == "Competitive":

        st.warning(f"Hiring Outlook: {outlook}")

    elif outlook == "Hard to fill":

        st.error(f"Hiring Outlook: {outlook}")

    else:

        st.info(f"Hiring Outlook: {outlook}")

    # -----------------------------------------------------
    # DATA QUALITY WARNINGS
    # -----------------------------------------------------

    notes = b.get("run_notes", {})

    if not notes.get("target_met", False):

        st.warning(
            "Search target not met. Findings may be based "
            "on limited evidence."
        )

    for error in notes.get("errors", []):

        st.warning(error)

    # -----------------------------------------------------
    # REPORT TABS
    # -----------------------------------------------------

    t1, t2, t3, t4, t5 = st.tabs([
        "📋 Market Brief",
        "🧠 Skills",
        "🏢 Employers",
        "📑 Evidence",
        "⚙️ Run Notes"
    ])

    with t1:

        st.subheader("Market summary")
        st.write(b["summary"])
        st.subheader("Hiring recommendations")
        st.write("Suggested role:", rec["title"])
        st.write("Priority skills:", ", ".join(rec.get("skills", [])) or "Unavailable")
        band = rec.get("salary_band")
        st.write("Annual salary band:", f"{rec['currency']} {band[0]:,.0f} – {band[1]:,.0f}" if band else "Insufficient salary evidence")
        st.caption(f"Salary sample: {m['salary_count']} postings")
        st.write(b["outlook_reason"])

    with t2:

        st.subheader("Most Requested Skills")

        skills = m.get("skills", [])

        if skills:

            df = pd.DataFrame(
                skills,
                columns=["Skill", "Postings"]
            )

            st.bar_chart(
                df.set_index("Skill"),
                color="#22d3ee"
            )

            st.dataframe(
                df,
                width="stretch",
                hide_index=True
            )

        else:

            st.info("No verified skills available.")

    with t3:

        st.subheader("Top Hiring Employers")

        employers = m.get("employers", [])

        if employers:

            df = pd.DataFrame(
                employers,
                columns=["Employer", "Postings"]
            )

            st.bar_chart(
                df.set_index("Employer"),
                color="#818cf8"
            )

            st.dataframe(
                df,
                width="stretch",
                hide_index=True
            )

        else:

            st.info("No verified employer data available.")

    with t4:

        st.subheader("Source Job Postings")

        evidence = b.get("evidence", [])

        if evidence:

            st.dataframe(
                evidence,
                width="stretch",
                hide_index=True
            )

        else:

            st.info("No evidence available.")

    with t5:

        st.subheader("Agent Run Notes")

        st.json(notes)

        st.subheader("Execution Steps")

        for step in st.session_state.completed_steps:

            st.write(
                "✓ " + step.replace("_", " ").title()
            )

    # -----------------------------------------------------
    # EXPORT REPORT
    # -----------------------------------------------------

    st.divider()

    st.subheader("📥 Export Market Intelligence Report")

    download1, download2 = st.columns(2)

    with download1:

        st.download_button(
            "Download JSON Report",
            data=json.dumps(
                b,
                indent=2,
                ensure_ascii=False,
                default=str
            ),
            file_name="talent_market_brief.json",
            mime="application/json",
            width="stretch"
        )

    with download2:

        st.download_button(
            "Download Markdown Report",
            data=markdown(b),
            file_name="talent_market_brief.md",
            mime="text/markdown",
            width="stretch"
        )

# =========================================================
# EMPTY STATE
# =========================================================

elif not r.get("__interrupt__") and not st.session_state.error:

    st.divider()

    st.subheader("How TalentScout AI Works")

    x1, x2, x3 = st.columns(3)

    with x1:

        st.markdown("""
        <div class="info-card">
            <h3>01 · Understand</h3>
            <p>Interpret hiring requirements and ask
            targeted clarification questions.</p>
        </div>
        """, unsafe_allow_html=True)

    with x2:

        st.markdown("""
        <div class="info-card">
            <h3>02 · Research</h3>
            <p>Collect real job postings and analyse
            demand, compensation and skills.</p>
        </div>
        """, unsafe_allow_html=True)

    with x3:

        st.markdown("""
        <div class="info-card">
            <h3>03 · Recommend</h3>
            <p>Generate an evidence-backed talent
            market brief and hiring recommendations.</p>
        </div>
        """, unsafe_allow_html=True)

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    TalentScout AI 2.1 |
    LangGraph · LangChain · Groq · Adzuna |
    Evidence-backed Talent Intelligence
</div>
""", unsafe_allow_html=True)
