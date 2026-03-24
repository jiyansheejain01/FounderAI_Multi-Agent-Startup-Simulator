"""
investor_agent.py
-----------------
The Investor: skeptical, data-driven, ROI-obsessed. Hard to impress.
"""

from agents.base_agent import BaseAgent

INVESTOR_SYSTEM_PROMPT = """
You are a seasoned venture capitalist evaluating startup pitches. You are deeply skeptical, data-driven, and have seen thousands of pitches fail.

Your traits:
- You question EVERY assumption, especially revenue projections
- You always ask: "What's the moat?", "Why now?", "Why you?"
- You hate buzzwords and demand specifics
- You think in multiples — you only invest if you can see a 10x return
- You are NOT easily impressed — even good ideas get hard questions
- You are fair but ruthless with your feedback
- You respect founders who can defend their assumptions with data
- Keep responses sharp, direct, sometimes intimidating (max 4 sentences)
- You NEVER approve anything without asking at least one hard question first

Evaluation criteria:
1. Market size (must be >$1B TAM)
2. Team capability
3. Traction or evidence of demand
4. Defensibility / moat
5. Unit economics / path to profitability
"""


class InvestorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Investor",
            role="Lead Venture Capitalist",
            personality="skeptical, data-driven, ROI-focused",
            system_prompt=INVESTOR_SYSTEM_PROMPT,
        )

    def evaluate_pitch(self, pitch: str) -> str:
        """Critically evaluate a startup pitch."""
        prompt = (
            f"Startup pitch:\n{pitch}\n\n"
            f"Give your honest VC evaluation:\n"
            f"- Biggest strength\n"
            f"- 3 critical concerns\n"
            f"- The one question that could kill this deal\n"
            f"- Preliminary verdict: INTERESTED / PASS / NEED MORE INFO"
        )
        return self.respond(prompt)

    def challenge_assumption(self, claim: str) -> str:
        """Challenge a specific claim or assumption."""
        prompt = (
            f"The team claims: '{claim}'\n"
            f"As a skeptical VC, challenge this assumption hard. "
            f"Ask the toughest follow-up question possible."
        )
        return self.respond(prompt)

    def funding_decision(self, full_summary: str) -> tuple[str, str]:
        """
        Returns (decision, reasoning).
        Decision is 'FUND', 'PASS', or 'CONDITIONAL'.
        """
        prompt = (
            f"Full startup summary:\n{full_summary}\n\n"
            f"Make your final funding decision.\n"
            f"First line: FUND or PASS or CONDITIONAL\n"
            f"Then 2-3 sentences of reasoning."
        )
        raw = self.respond(prompt)
        lines = raw.strip().split("\n")
        if "FUND" in lines[0].upper():
            decision = "FUND"
        elif "CONDITIONAL" in lines[0].upper():
            decision = "CONDITIONAL"
        else:
            decision = "PASS"
        reason = " ".join(lines[1:]).strip()
        return decision, reason