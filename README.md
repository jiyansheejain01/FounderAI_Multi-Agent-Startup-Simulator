# 🚀 StartupOS — Multi-Agent Startup Simulator

A production-grade multi-agent AI system that simulates a full startup team debating, building, and pitching a company — all powered by **Groq + LLaMA 3.1 70B** and visualized in a stunning **Streamlit** dashboard.

---

## 🎭 The Agents

| Agent | Role | Personality |
|-------|------|-------------|
| 🧑‍💼 CEO | Drives vision & makes final calls | Visionary, decisive, risk-taker |
| 👨‍💻 CTO | Designs architecture, writes code | Logical, pragmatic, efficiency-focused |
| 📢 Marketing | Audience research, campaigns, copy | Creative, persuasive, data-informed |
| 💰 Investor | Evaluates ROI, challenges assumptions | Skeptical, data-driven, ruthless |
| 🧑‍🤝‍🧑 Customer | Gives product feedback | Realistic, blunt, practical |

---

## 🔄 5-Phase Lifecycle

1. **💡 Idea Generation** — CEO pitches, team debates, investor challenges
2. **🏗️ Product Planning** — CTO architects, marketing defines audience
3. **💻 MVP Creation** — CTO generates code, customer reacts
4. **📣 Go-To-Market** — Marketing launches campaigns, customer gives pricing feedback
5. **💸 Funding Pitch** — CEO pitches, investor makes final fund/pass decision

---

## ⚡ Setup

### 1. Clone / open in PyCharm
```bash
cd startup_agents
```

### 2. Create virtual environment (PyCharm does this automatically)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get your free Groq API key
- Go to [console.groq.com](https://console.groq.com)
- Sign up for free (no credit card needed)
- Create an API key

### 5. Add your API key
Edit `.env`:
```
GROQ_API_KEY=your_actual_key_here
```

### 6. Run the app
```bash
python main.py
```
Or directly:
```bash
streamlit run ui/app.py
```

Open [http://localhost:8501](http://localhost:8501) 🎉

---

## 🏗️ Project Structure

```
startup_agents/
├── agents/              # Individual agent classes
│   ├── base_agent.py    # Shared base with Groq + memory
│   ├── ceo_agent.py
│   ├── cto_agent.py
│   ├── marketing_agent.py
│   ├── investor_agent.py
│   └── customer_agent.py
├── orchestrator/        # Coordination logic
│   ├── phase_manager.py # Runs 5-phase lifecycle
│   ├── debate_engine.py # Conflict + voting system
│   └── pivot_engine.py  # Auto-pivot on failure
├── memory/              # Persistent vector memory
│   └── vector_store.py  # ChromaDB wrapper
├── ui/                  # Streamlit frontend
│   └── app.py           # Full dashboard
├── chroma_db/           # Auto-created: agent memories
├── main.py              # Entry point
├── requirements.txt
└── .env                 # API keys (never commit this!)
```

---

## ✨ Key Features

- **Real agent conflict** — Investor challenges CEO, CTO pushes back, debates are structured
- **Weighted voting** — CEO vote counts 2x, majority rules
- **Persistent memory** — ChromaDB stores every decision; agents remember past meetings
- **Auto-pivot engine** — If startup fails, CEO pivots automatically
- **Live metrics simulation** — Users, revenue, growth tracked across phases
- **Beautiful dark UI** — Custom CSS, animated chat bubbles, Plotly charts

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| LLM | Groq API + LLaMA 3.1 70B |
| Agents | Custom Python classes |
| Memory | ChromaDB (persistent vector DB) |
| UI | Streamlit + custom CSS |
| Charts | Plotly |
| Config | python-dotenv |

---

## 💡 Interview Talking Points

- **Multi-agent orchestration** with role-based system prompts and conflict resolution
- **Persistent semantic memory** using vector embeddings (ChromaDB)
- **Structured debate protocol** with voting, weighted authority, and tiebreaking
- **Modular architecture** — each agent, phase, and tool is independently testable
- **Streaming-ready** — can be extended to FastAPI + WebSocket for real-time output

---

## 📝 Extending the Project

- Add a **Tester agent** that validates the CTO's code
- Plug in **real web search** (SerpAPI) for market research
- Add **actual code execution** via subprocess sandbox
- Deploy to **Streamlit Cloud** for free hosting
- Add **LangChain tools** for PDF reports, spreadsheet export