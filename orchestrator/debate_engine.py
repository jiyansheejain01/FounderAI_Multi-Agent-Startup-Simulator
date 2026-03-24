"""
debate_engine.py
----------------
Runs structured debates between agents.
Agents argue, vote, and the CEO breaks ties.
Records every exchange for the UI timeline.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from agents.base_agent import BaseAgent
    from agents.ceo_agent import CEOAgent


@dataclass
class DebateMessage:
    agent_name: str
    agent_emoji: str
    agent_color: str
    content: str
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%H:%M:%S"))
    message_type: str = "argument"  # argument | vote | decision


@dataclass
class DebateResult:
    topic: str
    messages: list[DebateMessage]
    votes: dict  # {agent_name: "approve"/"reject"}
    vote_reasons: dict  # {agent_name: reason}
    final_decision: str
    ceo_statement: str
    approved: bool


class DebateEngine:
    """
    Orchestrates a structured debate among agents.

    Flow:
      1. Each agent gives their initial take
      2. Agents react to each other's strongest point
      3. Voting round
      4. CEO makes final call (breaks ties, has 2x weight)
    """

    def __init__(self, agents: list, ceo: "CEOAgent"):
        self.agents = agents  # non-CEO agents
        self.ceo = ceo

    def run(self, topic: str, context: str = "") -> DebateResult:
        """Run a full debate on a topic. Returns structured result."""
        messages = []

        # --- Round 1: Initial takes ---
        initial_responses = {}
        for agent in self.agents:
            prompt = (
                f"The team is debating: '{topic}'\n"
                f"{('Context: ' + context) if context else ''}\n\n"
                f"Give your initial take in 2-3 sentences from your perspective as {agent.role}."
            )
            response = agent.respond(prompt, context=context)
            initial_responses[agent.name] = response
            messages.append(DebateMessage(
                agent_name=agent.name,
                agent_emoji=agent.emoji,
                agent_color=agent.color,
                content=response,
                message_type="argument",
            ))

        # CEO weighs in
        ceo_summary = "\n".join(f"{k}: {v}" for k, v in initial_responses.items())
        ceo_take = self.ceo.respond(
            f"Your team has weighed in on: '{topic}'\n\n{ceo_summary}\n\n"
            f"Give your perspective as CEO in 2 sentences.",
            context=context,
        )
        messages.append(DebateMessage(
            agent_name=self.ceo.name,
            agent_emoji=self.ceo.emoji,
            agent_color=self.ceo.color,
            content=ceo_take,
            message_type="argument",
        ))

        # --- Round 2: Rebuttals (pick the most contentious voice) ---
        # Find the agent most likely to disagree (Investor)
        investor = next((a for a in self.agents if a.name == "Investor"), self.agents[0])
        rebuttal_prompt = (
            f"The CEO said: '{ceo_take}'\n"
            f"As the {investor.role}, challenge the weakest assumption in this. Be direct."
        )
        rebuttal = investor.respond(rebuttal_prompt, context=context)
        messages.append(DebateMessage(
            agent_name=investor.name,
            agent_emoji=investor.emoji,
            agent_color=investor.color,
            content=rebuttal,
            message_type="argument",
        ))

        # CTO responds to investor
        cto = next((a for a in self.agents if a.name == "CTO"), None)
        if cto:
            cto_counter = cto.respond(
                f"The Investor challenged: '{rebuttal}'\n"
                f"As CTO, respond with a concrete technical counter-argument.",
                context=context,
            )
            messages.append(DebateMessage(
                agent_name=cto.name,
                agent_emoji=cto.emoji,
                agent_color=cto.color,
                content=cto_counter,
                message_type="argument",
            ))

        # --- Voting Round ---
        votes = {}
        vote_reasons = {}
        approve_count = 0
        reject_count = 0

        for agent in self.agents:
            decision, reason = agent.vote(f"Topic: {topic}\nContext so far: {context}")
            votes[agent.name] = decision
            vote_reasons[agent.name] = reason
            if decision == "approve":
                approve_count += 1
            else:
                reject_count += 1

            messages.append(DebateMessage(
                agent_name=agent.name,
                agent_emoji=agent.emoji,
                agent_color=agent.color,
                content=f"{'✅ APPROVE' if decision == 'approve' else '❌ REJECT'} — {reason}",
                message_type="vote",
            ))

        # CEO vote counts double (weighted authority)
        ceo_vote, ceo_vote_reason = self.ceo.vote(f"Topic: {topic}")
        votes[self.ceo.name] = ceo_vote
        vote_reasons[self.ceo.name] = ceo_vote_reason
        if ceo_vote == "approve":
            approve_count += 2
        else:
            reject_count += 2

        messages.append(DebateMessage(
            agent_name=self.ceo.name,
            agent_emoji=self.ceo.emoji,
            agent_color=self.ceo.color,
            content=f"{'✅ APPROVE' if ceo_vote == 'approve' else '❌ REJECT'} (CEO vote = 2x) — {ceo_vote_reason}",
            message_type="vote",
        ))

        # --- Final Decision ---
        approved = approve_count > reject_count
        debate_summary = (
            f"Topic: {topic}\n"
            f"Votes: {approve_count} approve vs {reject_count} reject\n"
            f"Individual votes: {votes}"
        )
        ceo_decision = self.ceo.make_final_call(debate_summary)
        messages.append(DebateMessage(
            agent_name=self.ceo.name,
            agent_emoji=self.ceo.emoji,
            agent_color=self.ceo.color,
            content=ceo_decision,
            message_type="decision",
        ))

        return DebateResult(
            topic=topic,
            messages=messages,
            votes=votes,
            vote_reasons=vote_reasons,
            final_decision=ceo_decision,
            ceo_statement=ceo_decision,
            approved=approved,
        )