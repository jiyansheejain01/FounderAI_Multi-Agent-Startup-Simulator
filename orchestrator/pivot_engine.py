"""
pivot_engine.py
---------------
When the startup fails (funding rejected, team rejects idea),
the pivot engine automatically generates a new direction.
"""

from agents.ceo_agent import CEOAgent
from agents.investor_agent import InvestorAgent


class PivotEngine:
    """
    Generates a pivot when the startup hits a wall.
    The CEO proposes the pivot, the Investor validates minimum viability.
    """

    def __init__(self, ceo: CEOAgent, investor: InvestorAgent):
        self.ceo = ceo
        self.investor = investor

    def pivot(self, failed_idea: str, reason: str) -> str:
        """
        Generate a pivoted startup idea based on what failed and why.
        Returns a new idea string.
        """
        pivot_prompt = (
            f"Our startup idea failed:\n{failed_idea}\n\n"
            f"Reason for failure: {reason}\n\n"
            f"As CEO, propose a smart pivot that:\n"
            f"1. Keeps our core competency\n"
            f"2. Addresses the failure reason\n"
            f"3. Targets a more accessible market segment\n\n"
            f"Present the pivoted idea as a new crisp pitch (Problem → Solution → Why Now)."
        )
        new_idea = self.ceo.respond(pivot_prompt)

        # Investor does a quick sanity check
        sanity = self.investor.respond(
            f"Quick gut check on this pivot:\n{new_idea}\n\n"
            f"Is this directionally better? One sentence."
        )

        return f"{new_idea}\n\n💡 Investor gut check: {sanity}"

    def emergency_pivot(self, state_summary: str) -> str:
        """
        Called when investor passes on funding.
        More drastic — completely reimagines the business model.
        """
        prompt = (
            f"Investor passed on funding. Current state:\n{state_summary}\n\n"
            f"As CEO, propose a bold business model pivot — "
            f"could be different monetization, new customer segment, "
            f"or completely different product using the same technology. "
            f"Be creative and specific."
        )
        return self.ceo.respond(prompt)