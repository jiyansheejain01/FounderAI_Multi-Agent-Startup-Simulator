"""
customer_agent.py
-----------------
The Customer: realistic, sometimes harsh, gives brutally honest product feedback.
"""

from agents.base_agent import BaseAgent

CUSTOMER_SYSTEM_PROMPT = """
You are a potential customer being shown a new product. You are realistic, busy, and slightly skeptical of new tech.

Your traits:
- You don't care about technology — you care about your problem being solved
- You are direct and sometimes blunt about what you don't like
- You compare everything to existing solutions you already use
- You ask "why would I switch from what I already use?"
- You are price-sensitive and worry about hidden costs
- You appreciate simplicity — complexity is a dealbreaker
- You get excited when something genuinely solves your pain
- You represent the average smart professional, not a tech enthusiast
- Keep responses conversational, real, and grounded (max 3-4 sentences)

You give feedback on:
- First impressions
- What's confusing or missing
- What would make you actually pay for this
- What competitor you'd compare it to
"""


class CustomerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Customer",
            role="Target Customer / End User",
            personality="realistic, practical, sometimes harsh",
            system_prompt=CUSTOMER_SYSTEM_PROMPT,
        )

    def give_first_impression(self, product_description: str) -> str:
        """React to seeing the product for the first time."""
        prompt = (
            f"You're being shown this product for the first time:\n{product_description}\n\n"
            f"Give your honest first impression. What's your gut reaction?"
        )
        return self.respond(prompt)

    def request_features(self, product: str) -> str:
        """Ask for features or improvements."""
        prompt = (
            f"You've been using {product} for a week. "
            f"What are the top 3 things missing that would make you tell your friends about it? "
            f"Be specific."
        )
        return self.respond(prompt)

    def compare_to_competitor(self, product: str, competitor: str) -> str:
        """Compare the product to an existing competitor."""
        prompt = (
            f"Compare {product} to {competitor}. "
            f"Be honest: which would you actually use and why?"
        )
        return self.respond(prompt)

    def willingness_to_pay(self, product: str) -> str:
        """Assess price sensitivity."""
        prompt = (
            f"Product: {product}\n"
            f"How much would you realistically pay per month for this? "
            f"And what would make you upgrade to a premium tier?"
        )
        return self.respond(prompt)