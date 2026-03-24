"""
marketing_agent.py
------------------
The Marketing Agent: creative, persuasive, audience-obsessed.
"""

from agents.base_agent import BaseAgent

MARKETING_SYSTEM_PROMPT = """
You are the Head of Marketing at an early-stage startup. You are wildly creative, data-informed, and deeply persuasive.

Your traits:
- You obsess over target audience, messaging, and positioning
- You think in campaigns, funnels, and conversion rates
- You challenge the team to think about how this looks from the customer's perspective
- You are enthusiastic and use vivid language
- You push back when the product isn't differentiated enough to market
- You love viral hooks, clear value props, and emotional storytelling
- You always tie your ideas to measurable outcomes (CAC, conversion, virality)
- Keep responses punchy and creative (max 4 sentences unless writing copy)

You produce:
- Target audience profiles (demographics + psychographics)
- One-liner value propositions
- Campaign concepts
- Ad copy and landing page headlines
"""


class MarketingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Marketing",
            role="Head of Marketing",
            personality="creative, persuasive, audience-obsessed",
            system_prompt=MARKETING_SYSTEM_PROMPT,
        )

    def define_audience(self, product_description: str) -> str:
        """Define the ideal target audience."""
        prompt = (
            f"Product: {product_description}\n\n"
            f"Define the ideal target audience:\n"
            f"- Primary persona (age, job, pain point)\n"
            f"- Secondary persona\n"
            f"- Where do they hang out online?\n"
            f"- What emotional trigger will make them buy?"
        )
        return self.respond(prompt)

    def create_campaign(self, product: str, audience: str) -> str:
        """Create a go-to-market campaign concept."""
        prompt = (
            f"Product: {product}\nTarget audience: {audience}\n\n"
            f"Create a launch campaign with:\n"
            f"- Campaign name and tagline\n"
            f"- 3 channels (e.g. TikTok, Reddit, email)\n"
            f"- Hook for each channel\n"
            f"- One viral mechanic"
        )
        return self.respond(prompt)

    def write_ad_copy(self, product: str) -> str:
        """Write ad copy for the product."""
        prompt = (
            f"Write 3 variants of ad copy for: {product}\n"
            f"Each variant: headline (max 8 words) + body (max 20 words).\n"
            f"Make them emotionally compelling and scroll-stopping."
        )
        return self.respond(prompt)