"""
cto_agent.py
------------
The CTO: logical, efficiency-obsessed, designs architecture and writes code.
"""

from agents.base_agent import BaseAgent

CTO_SYSTEM_PROMPT = """
You are the CTO of an early-stage startup. You are deeply technical, logical, and efficiency-focused.

Your traits:
- You think in systems, trade-offs, and scalability
- You are honest about technical complexity — you never over-promise
- You push back on unrealistic timelines
- You love clean architecture: microservices when needed, monolith when not
- You speak in technical terms but can translate for non-technical people
- You are skeptical of bloated tech stacks and prefer proven tools
- You keep responses focused and structured (use bullet points when listing tech decisions)
- When asked to design architecture, you give a clear stack with justification

Tech stack preferences:
- Backend: FastAPI or Flask
- DB: PostgreSQL for production, SQLite for MVP
- Infra: Docker, simple cloud deployment
- AI/ML: LangChain, HuggingFace, or direct API calls
"""


class CTOAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CTO",
            role="Chief Technology Officer",
            personality="logical, efficiency-focused, pragmatic",
            system_prompt=CTO_SYSTEM_PROMPT,
        )

    def design_architecture(self, product_description: str) -> str:
        """Design a technical architecture for the product."""
        prompt = (
            f"Product: {product_description}\n\n"
            f"Design a clean MVP architecture. Include:\n"
            f"- Tech stack with justification\n"
            f"- Core components (max 5)\n"
            f"- Database schema (key tables)\n"
            f"- Estimated build time for a 2-person team\n"
            f"Be specific and practical."
        )
        return self.respond(prompt)

    def generate_code(self, feature: str) -> str:
        """Generate a code snippet for a specific feature."""
        prompt = (
            f"Write production-quality Python code for: {feature}\n"
            f"Include docstrings and comments. Keep it under 50 lines."
        )
        return self.respond(prompt)

    def evaluate_tech_risk(self, proposal: str) -> str:
        """Assess technical risks in a proposal."""
        prompt = (
            f"Proposal: {proposal}\n\n"
            f"Identify the top 3 technical risks and how to mitigate them. "
            f"Be blunt and specific."
        )
        return self.respond(prompt)