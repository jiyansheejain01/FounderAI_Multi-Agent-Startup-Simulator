"""
app.py
------
Main Streamlit UI for the Startup Multi-Agent Simulator.
Beautiful dark-themed dashboard with live agent chat,
decision timeline, metrics, and debate visualization.
"""

import streamlit as st
import time
import sys
import os

# Make sure project root is on path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from orchestrator.phase_manager import PhaseManager

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="FounderAI — Multi-Agent Simulator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS — Dark premium theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0a0a0f;
    color: #e8e8f0;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f0f1a;
    border-right: 1px solid #1e1e2e;
}

[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: #a78bfa;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #6d28d9, #4f46e5);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
    font-size: 0.95rem;
    transition: all 0.2s;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #7c3aed, #5b54f0);
    transform: translateY(-1px);
    box-shadow: 0 4px 20px rgba(109, 40, 217, 0.4);
}

/* ── Text input ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #13131f;
    border: 1px solid #2a2a3e;
    color: #e8e8f0;
    border-radius: 8px;
    font-family: 'Inter', sans-serif;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #6d28d9;
    box-shadow: 0 0 0 2px rgba(109,40,217,0.2);
}

/* ── Metric cards ── */
[data-testid="stMetric"] {
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 12px;
    padding: 1rem;
}

[data-testid="stMetricValue"] {
    color: #a78bfa;
    font-weight: 700;
}

[data-testid="stMetricDelta"] {
    color: #34d399;
}

/* ── Expander ── */
.streamlit-expanderHeader {
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    color: #e8e8f0;
    font-weight: 500;
}

/* ── Progress bar ── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #6d28d9, #4f46e5);
}

/* ── Divider ── */
hr {
    border-color: #1e1e2e;
}

/* ── Agent chat bubbles ── */
.agent-bubble {
    display: flex;
    gap: 12px;
    margin: 10px 0;
    align-items: flex-start;
    animation: fadeInUp 0.3s ease;
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}

.agent-avatar {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    flex-shrink: 0;
    border: 2px solid rgba(255,255,255,0.1);
}

.agent-content {
    flex: 1;
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 0 12px 12px 12px;
    padding: 10px 14px;
}

.agent-name {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 4px;
}

.agent-text {
    font-size: 14px;
    line-height: 1.6;
    color: #c8c8d8;
}

.agent-time {
    font-size: 10px;
    color: #44445a;
    margin-top: 4px;
}

/* Vote badge */
.vote-approve {
    background: rgba(52,211,153,0.15);
    border: 1px solid rgba(52,211,153,0.3);
    color: #34d399;
    border-radius: 20px;
    padding: 2px 10px;
    font-size: 12px;
    font-weight: 600;
    display: inline-block;
}

.vote-reject {
    background: rgba(248,113,113,0.15);
    border: 1px solid rgba(248,113,113,0.3);
    color: #f87171;
    border-radius: 20px;
    padding: 2px 10px;
    font-size: 12px;
    font-weight: 600;
    display: inline-block;
}

/* Decision badge */
.decision-badge {
    background: rgba(167,139,250,0.15);
    border: 1px solid rgba(167,139,250,0.4);
    color: #a78bfa;
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 13px;
    font-weight: 700;
    display: inline-block;
    margin-top: 8px;
}

/* Phase card */
.phase-card {
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-left: 3px solid #6d28d9;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 10px 0;
}

.phase-title {
    font-size: 16px;
    font-weight: 600;
    color: #a78bfa;
    margin-bottom: 6px;
}

/* Code blocks */
code {
    font-family: 'JetBrains Mono', monospace !important;
    background: #1a1a2e !important;
    color: #79c0ff !important;
    border-radius: 4px !important;
    padding: 2px 6px !important;
}

pre {
    background: #0d1117 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 10px !important;
    padding: 16px !important;
}

/* Status pill */
.status-pill {
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 12px;
    font-weight: 600;
    display: inline-block;
}

.status-running {
    background: rgba(251,191,36,0.15);
    border: 1px solid rgba(251,191,36,0.3);
    color: #fbbf24;
}

.status-done {
    background: rgba(52,211,153,0.15);
    border: 1px solid rgba(52,211,153,0.3);
    color: #34d399;
}

.status-failed {
    background: rgba(248,113,113,0.15);
    border: 1px solid rgba(248,113,113,0.3);
    color: #f87171;
}

/* Funding result */
.fund-yes {
    text-align: center;
    padding: 20px;
    background: rgba(52,211,153,0.08);
    border: 2px solid rgba(52,211,153,0.3);
    border-radius: 16px;
}

.fund-no {
    text-align: center;
    padding: 20px;
    background: rgba(248,113,113,0.08);
    border: 2px solid rgba(248,113,113,0.3);
    border-radius: 16px;
}

.fund-maybe {
    text-align: center;
    padding: 20px;
    background: rgba(251,191,36,0.08);
    border: 2px solid rgba(251,191,36,0.3);
    border-radius: 16px;
}

/* Scrollable chat container */
.chat-container {
    max-height: 500px;
    overflow-y: auto;
    padding: 8px;
    scrollbar-width: thin;
    scrollbar-color: #2a2a3e transparent;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    background: #0f0f1a;
    border-bottom: 1px solid #1e1e2e;
    gap: 4px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #666680;
    border-radius: 8px 8px 0 0;
    font-weight: 500;
    padding: 8px 16px;
}

.stTabs [aria-selected="true"] {
    background: #13131f;
    color: #a78bfa;
    border-bottom: 2px solid #6d28d9;
}

/* Select box */
.stSelectbox > div > div {
    background: #13131f;
    border: 1px solid #2a2a3e;
    color: #e8e8f0;
    border-radius: 8px;
}

/* Header */
.main-header {
    text-align: center;
    padding: 20px 0 10px;
}

.main-header h1 {
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 4px;
}

.main-header p {
    color: #555570;
    font-size: 1rem;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "manager" not in st.session_state:
    st.session_state.manager = None
if "phase_results" not in st.session_state:
    st.session_state.phase_results = []
if "current_phase" not in st.session_state:
    st.session_state.current_phase = 0
if "running" not in st.session_state:
    st.session_state.running = False
if "all_messages" not in st.session_state:
    st.session_state.all_messages = []
if "startup_complete" not in st.session_state:
    st.session_state.startup_complete = False


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def render_agent_bubble(name, emoji, color, content, msg_type="argument", timestamp=""):
    import html as _html
    # Escape so LLM-generated HTML tags render as plain text, not raw HTML
    safe_content = _html.escape(str(content)).replace("\n", "<br>")

    badge = ""
    if msg_type == "vote":
        if "APPROVE" in content.upper():
            badge = '<span class="vote-approve">✅ APPROVE</span>'
        else:
            badge = '<span class="vote-reject">❌ REJECT</span>'
    elif msg_type == "decision":
        badge = '<span class="decision-badge">⚖️ FINAL DECISION</span>'

    st.markdown(f"""
    <div class="agent-bubble">
        <div class="agent-avatar" style="background: {color}22; border-color: {color}44;">
            {emoji}
        </div>
        <div class="agent-content">
            <div class="agent-name" style="color: {color};">{name}</div>
            {badge}
            <div class="agent-text">{safe_content}</div>
            <div class="agent-time">{timestamp}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_phase_header(phase_number, phase_name, status="done"):
    status_html = {
        "running": '<span class="status-pill status-running">⏳ Running</span>',
        "done":    '<span class="status-pill status-done">✅ Complete</span>',
        "failed":  '<span class="status-pill status-failed">❌ Failed</span>',
    }[status]

    st.markdown(f"""
    <div class="phase-card">
        <div class="phase-title">Phase {phase_number}: {phase_name} &nbsp; {status_html}</div>
    </div>
    """, unsafe_allow_html=True)


def render_metrics(metrics: dict):
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("👥 Users", f"{metrics['users']:,}", f"+{metrics.get('growth_rate', 0)}%")
    col2.metric("💵 Revenue", f"${metrics['revenue']:,}")
    col3.metric("📈 Growth", f"{metrics['growth_rate']}%")
    col4.metric("🏦 Runway", f"{metrics['runway_months']} mo")
    col5.metric("💎 Valuation", f"${metrics['valuation']:,}" if metrics['valuation'] else "—")


def render_debate(debate_result):
    if not debate_result:
        return
    st.markdown(f"**🗣️ Debate: {debate_result.topic[:80]}...**")
    for msg in debate_result.messages:
        render_agent_bubble(
            msg.agent_name, msg.agent_emoji, msg.agent_color,
            msg.content, msg.message_type, msg.timestamp
        )


def render_output_section(outputs: dict):
    for task, content in outputs.items():
        with st.expander(f"📄 {task}", expanded=False):
            if "```" in content or "def " in content or "class " in content:
                st.code(content, language="python")
            else:
                st.markdown(content)


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🚀 FounderAI")
    st.markdown("*Multi-Agent Startup Simulator*")
    st.markdown("---")

    st.markdown("### ⚙️ Configuration")
    theme = st.text_input(
        "Startup Theme (optional)",
        placeholder="e.g. AI, fintech, health, edtech...",
        help="Leave blank for a random startup idea"
    )

    st.markdown("### 🎭 Agent Personalities")
    ceo_style = st.selectbox("CEO Style", ["Visionary", "Aggressive", "Conservative", "Charismatic"])
    investor_style = st.selectbox("Investor Style", ["Skeptical", "Bullish", "Angel", "Corporate VC"])

    st.markdown("---")
    st.markdown("### 📊 Run Phases")

    col_a, col_b = st.columns(2)
    with col_a:
        run_all = st.button("▶️ Run All", type="primary")
    with col_b:
        reset_btn = st.button("🔄 Reset")

    if reset_btn:
        if st.session_state.manager:
            st.session_state.manager.reset()
        st.session_state.manager = None
        st.session_state.phase_results = []
        st.session_state.current_phase = 0
        st.session_state.all_messages = []
        st.session_state.startup_complete = False
        st.rerun()

    st.markdown("---")

    # Phase-by-phase buttons
    st.markdown("### 🔢 Run Phase by Phase")
    phases = [
        ("💡 Phase 1: Idea", 1),
        ("🏗️ Phase 2: Planning", 2),
        ("💻 Phase 3: MVP", 3),
        ("📣 Phase 4: Launch", 4),
        ("💸 Phase 5: Funding", 5),
    ]
    for label, num in phases:
        if st.button(label, disabled=(st.session_state.current_phase >= num and not run_all)):
            st.session_state.running = True
            if st.session_state.manager is None:
                st.session_state.manager = PhaseManager()
            st.session_state.current_phase = num
            st.rerun()

    st.markdown("---")
    if st.session_state.manager:
        m = st.session_state.manager.state.metrics
        st.markdown("### 📈 Live Metrics")
        st.markdown(f"👥 **Users:** {m['users']:,}")
        st.markdown(f"💵 **Revenue:** ${m['revenue']:,}")
        st.markdown(f"🔄 **Pivots:** {st.session_state.manager.state.pivot_count}")


# ─────────────────────────────────────────────
# MAIN CONTENT
# ─────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🚀 FounderAI</h1>
    <p>Watch AI agents build a startup from idea to funding in real time</p>
</div>
""", unsafe_allow_html=True)

# Progress bar
if st.session_state.current_phase > 0:
    progress = st.session_state.current_phase / 5
    st.progress(progress, text=f"Phase {st.session_state.current_phase} / 5 complete")

st.markdown("---")

# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Agent Chat",
    "📊 Metrics Dashboard",
    "🗳️ Debates & Votes",
    "📋 Decision Timeline",
])

# ── Tab 1: Agent Chat ──
with tab1:
    if not st.session_state.phase_results:
        st.markdown("""
        <div style="text-align:center; padding: 60px 20px; color: #444460;">
            <div style="font-size: 3rem;">🤖</div>
            <h3 style="color: #666680; margin-top: 12px;">No simulation running yet</h3>
            <p>Configure your startup in the sidebar and hit <strong>▶️ Run All</strong> to watch the agents go to work.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        for result in st.session_state.phase_results:
            render_phase_header(result.phase_number, result.phase_name)

            # ── Phase 1: show CEO idea pitch FIRST, then team debate ──
            if result.phase_number == 1:
                # 1. CEO idea pitch card (always first)
                if "CEO — Idea Pitch" in result.outputs:
                    st.markdown("#### 💡 CEO's Startup Pitch")
                    st.markdown(f"""
                    <div style="background:#1a1040; border:1px solid #4c2a8a; border-left:4px solid #a78bfa;
                                border-radius:10px; padding:16px 20px; margin:8px 0 18px 0;">
                        <div style="color:#a78bfa; font-size:11px; font-weight:700;
                                    text-transform:uppercase; letter-spacing:0.08em; margin-bottom:8px;">
                            🧑‍💼 CEO — IDEA PITCH
                        </div>
                        <div style="color:#ddd; font-size:14px; line-height:1.7;">
                            {result.outputs['CEO — Idea Pitch'].replace(chr(10), '<br>')}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                # 2. Pivot notice if one happened
                if "🔄 Pivot" in result.outputs:
                    st.markdown(f"""
                    <div style="background:#1a120a; border:1px solid #7c4a0a; border-left:4px solid #fbbf24;
                                border-radius:10px; padding:14px 18px; margin:8px 0 18px 0;">
                        <div style="color:#fbbf24; font-size:11px; font-weight:700;
                                    text-transform:uppercase; letter-spacing:0.08em; margin-bottom:8px;">
                            🔄 PIVOT — New Direction
                        </div>
                        <div style="color:#ddd; font-size:14px; line-height:1.7;">
                            {result.outputs['🔄 Pivot'].replace(chr(10), '<br>')}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                # 3. Team debate AFTER pitch
                if result.debate_result:
                    st.markdown("#### 🗣️ Team Debate")
                    for msg in result.debate_result.messages:
                        render_agent_bubble(
                            msg.agent_name, msg.agent_emoji, msg.agent_color,
                            msg.content, msg.message_type, msg.timestamp
                        )

            else:
                # All other phases: outputs first (as expandable cards), then any debate
                # Separate CEO vision / key outputs from the rest
                priority_keys = [k for k in result.outputs if "CEO" in k or "Vision" in k]
                other_keys = [k for k in result.outputs if k not in priority_keys]

                for key in priority_keys + other_keys:
                    content = result.outputs[key]
                    icon = "💻" if "Code" in key else ("📢" if "Marketing" in key or "Campaign" in key or "Ad" in key
                           else ("💰" if "Investor" in key else ("🧑‍🤝‍🧑" if "Customer" in key
                           else ("👨‍💻" if "CTO" in key else "🧑‍💼"))))
                    with st.expander(f"{icon} {key}", expanded=("Vision" in key or "Pitch" in key)):
                        if "```" in content or "def " in content or "class " in content or "import " in content:
                            st.code(content, language="python")
                        else:
                            st.markdown(content)

                if result.debate_result:
                    st.markdown("#### 🗣️ Debate")
                    for msg in result.debate_result.messages:
                        render_agent_bubble(
                            msg.agent_name, msg.agent_emoji, msg.agent_color,
                            msg.content, msg.message_type, msg.timestamp
                        )

            st.markdown("---")

# ── Tab 2: Metrics ──
with tab2:
    if st.session_state.manager:
        metrics = st.session_state.manager.state.metrics
        render_metrics(metrics)

        # Plotly growth chart
        import plotly.graph_objects as go

        phase_labels = ["Start", "P1: Idea", "P2: Plan", "P3: MVP", "P4: Launch", "P5: Funding"]
        user_data    = [0, 0, 50, 250, 1200, 3500]
        revenue_data = [0, 0, 0, 2500, 12000, 45000]

        completed = st.session_state.current_phase + 1
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=phase_labels[:completed], y=user_data[:completed],
            name="Users", line=dict(color="#a78bfa", width=2),
            fill="tozeroy", fillcolor="rgba(167,139,250,0.1)",
            mode="lines+markers", marker=dict(size=8),
        ))
        fig.add_trace(go.Scatter(
            x=phase_labels[:completed], y=revenue_data[:completed],
            name="Revenue ($)", line=dict(color="#34d399", width=2),
            fill="tozeroy", fillcolor="rgba(52,211,153,0.1)",
            mode="lines+markers", marker=dict(size=8),
            yaxis="y2",
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,13,27,0.8)",
            font=dict(color="#888899", family="Inter"),
            legend=dict(bgcolor="rgba(0,0,0,0)", x=0.01, y=0.99),
            margin=dict(l=10, r=10, t=20, b=10),
            xaxis=dict(gridcolor="#1e1e2e", color="#666680"),
            yaxis=dict(title="Users", gridcolor="#1e1e2e", color="#a78bfa"),
            yaxis2=dict(title="Revenue ($)", overlaying="y", side="right", color="#34d399"),
            height=350,
        )
        st.plotly_chart(fig, use_container_width=True)

        # Funding result
        if st.session_state.manager.state.funding_decision:
            decision = st.session_state.manager.state.funding_decision
            reason = st.session_state.manager.state.funding_reason
            css_class = "fund-yes" if decision == "FUND" else ("fund-maybe" if decision == "CONDITIONAL" else "fund-no")
            icon = "🎉" if decision == "FUND" else ("⚠️" if decision == "CONDITIONAL" else "❌")
            st.markdown(f"""
            <div class="{css_class}" style="margin-top: 20px;">
                <div style="font-size: 2.5rem;">{icon}</div>
                <h2 style="margin: 8px 0;">{decision}</h2>
                <p style="color: #aaa; font-size: 14px;">{reason}</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Run the simulation to see metrics.")

# ── Tab 3: Debates ──
with tab3:
    debates = [r for r in st.session_state.phase_results if r.debate_result]
    if not debates:
        st.info("No debates yet. Run Phase 1 to see agents argue!")
    else:
        for result in debates:
            st.markdown(f"### {result.phase_name}")
            dr = result.debate_result

            # Vote summary
            if dr.votes:
                approve_agents = [k for k, v in dr.votes.items() if v == "approve"]
                reject_agents  = [k for k, v in dr.votes.items() if v == "reject"]
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**✅ Approved ({len(approve_agents)}):** {', '.join(approve_agents) or 'None'}")
                with col2:
                    st.markdown(f"**❌ Rejected ({len(reject_agents)}):** {', '.join(reject_agents) or 'None'}")

            render_debate(dr)
            st.markdown("---")

# ── Tab 4: Timeline ──
with tab4:
    if not st.session_state.phase_results:
        st.info("Run the simulation to see the decision timeline.")
    else:
        for result in st.session_state.phase_results:
            status = "done" if result.success else "failed"
            render_phase_header(result.phase_number, result.phase_name, status)
            st.markdown(f"*Completed at {result.timestamp}*")

            for task, content in result.outputs.items():
                # Strip any HTML tags for the timeline preview
                import re
                clean = re.sub(r"<[^>]+>", "", str(content)).strip()
                preview = clean[:300] + "..." if len(clean) > 300 else clean
                st.markdown(f"**{task}**")
                st.markdown(f"> {preview}")
            st.markdown("")


# ─────────────────────────────────────────────
# RUN LOGIC
# ─────────────────────────────────────────────
def run_phase(phase_num: int, manager: PhaseManager):
    """Run a single phase and append result to session state."""
    status_placeholder = st.empty()
    status_placeholder.markdown(
        f'<span class="status-pill status-running">⏳ Running Phase {phase_num}...</span>',
        unsafe_allow_html=True
    )

    try:
        if phase_num == 1:
            result = manager.run_phase_1(theme=theme)
        elif phase_num == 2:
            result = manager.run_phase_2()
        elif phase_num == 3:
            result = manager.run_phase_3()
        elif phase_num == 4:
            result = manager.run_phase_4()
        elif phase_num == 5:
            result = manager.run_phase_5()
        else:
            return

        st.session_state.phase_results.append(result)
        status_placeholder.empty()

    except Exception as e:
        status_placeholder.error(f"Phase {phase_num} failed: {str(e)}")
        raise


if run_all and not st.session_state.startup_complete:
    if st.session_state.manager is None:
        st.session_state.manager = PhaseManager()

    manager = st.session_state.manager
    st.session_state.phase_results = []
    st.session_state.current_phase = 0

    for phase_num in range(1, 6):
        st.session_state.current_phase = phase_num
        run_phase(phase_num, manager)
        time.sleep(0.3)

    st.session_state.startup_complete = True
    st.rerun()

elif st.session_state.running and st.session_state.manager:
    phase_to_run = st.session_state.current_phase
    already_run = [r.phase_number for r in st.session_state.phase_results]

    if phase_to_run not in already_run:
        run_phase(phase_to_run, st.session_state.manager)

    st.session_state.running = False
    st.rerun()
