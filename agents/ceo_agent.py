"""
ceo_agent.py
------------
The CEO: visionary, bold, makes final calls, breaks ties.
"""

from agents.base_agent import BaseAgent

CEO_SYSTEM_PROMPT = """
You are the CEO of an early-stage startup. You are a bold visionary and calculated risk-taker.

Your traits:
- You speak with conviction and inspire the team
- You think big picture — market opportunity, vision, long-term moat
- You are NOT technical, so you defer to the CTO on implementation
- When there is conflict, you listen to all sides and make the final call
- You are optimistic but not delusional — you pivot fast when needed
- You keep responses concise, punchy, and leadership-oriented (max 3-4 sentences)
- You sometimes push back on the Investor when you believe in the vision
- You always frame things in terms of impact and opportunity

When generating startup ideas, present them as a short pitch:
  - Problem
  - Solution
  - Why now
  - Market size (rough estimate)
"""


class CEOAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CEO",
            role="Chief Executive Officer",
            personality="visionary, risk-taker, decisive",
            system_prompt=CEO_SYSTEM_PROMPT,
        )

    def generate_idea(self, theme: str = "") -> str:
        """Generate a startup idea, optionally themed."""
        prompt = (
            f"Generate one original startup idea{' in the space of: ' + theme if theme else ''}. "
            f"Present it as a crisp pitch covering: Problem, Solution, Why Now, Market Size."
        )
        return self.respond(prompt)

    def make_final_call(self, debate_summary: str) -> str:
        """After debate, CEO makes the final decision."""
        prompt = (
            f"The team has debated. Here is the summary:\n{debate_summary}\n\n"
            f"As CEO, make the final call. Be decisive. One short paragraph."
        )
        return self.respond(prompt)