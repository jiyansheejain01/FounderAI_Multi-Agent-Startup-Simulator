"""
phase_manager.py
----------------
Orchestrates the full 5-phase startup lifecycle.
Each phase calls the right agents and returns structured data
that the Streamlit UI can render.
"""

from dataclasses import dataclass, field
from datetime import datetime
from agents import CEOAgent, CTOAgent, MarketingAgent, InvestorAgent, CustomerAgent
from orchestrator.debate_engine import DebateEngine, DebateResult
from orchestrator.pivot_engine import PivotEngine


@dataclass
class PhaseResult:
    phase_number: int
    phase_name: str
    outputs: dict  # keyed by agent name or task name
    debate_result: DebateResult | None = None
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%H:%M:%S"))
    success: bool = True


@dataclass
class StartupState:
    idea: str = ""
    product_description: str = ""
    architecture: str = ""
    target_audience: str = ""
    campaign: str = ""
    funding_decision: str = ""
    funding_reason: str = ""
    pivot_count: int = 0
    metrics: dict = field(default_factory=lambda: {
        "revenue": 0,
        "users": 0,
        "growth_rate": 0,
        "runway_months": 18,
        "valuation": 0,
    })
    phase_results: list = field(default_factory=list)


class PhaseManager:
    """
    Runs the startup simulation phase by phase.
    Yields results incrementally so Streamlit can stream them live.
    """

    def __init__(self):
        self.ceo = CEOAgent()
        self.cto = CTOAgent()
        self.marketing = MarketingAgent()
        self.investor = InvestorAgent()
        self.customer = CustomerAgent()

        self.all_agents = [self.ceo, self.cto, self.marketing, self.investor, self.customer]
        self.non_ceo_agents = [self.cto, self.marketing, self.investor, self.customer]

        self.debate_engine = DebateEngine(self.non_ceo_agents, self.ceo)
        self.pivot_engine = PivotEngine(self.ceo, self.investor)
        self.state = StartupState()

    def run_phase_1(self, theme: str = "") -> PhaseResult:
        """Phase 1: Idea generation + team debate."""
        outputs = {}

        # CEO generates idea
        idea = self.ceo.generate_idea(theme)
        self.state.idea = idea
        outputs["CEO — Idea Pitch"] = idea

        # Team debates the idea
        debate = self.debate_engine.run(
            topic=f"Should we pursue this startup idea: {idea[:200]}...",
            context=idea,
        )

        # If rejected, pivot
        if not debate.approved:
            pivot = self.pivot_engine.pivot(idea, "Team rejected initial idea")
            self.state.idea = pivot
            self.state.pivot_count += 1
            outputs["🔄 Pivot"] = pivot

        self._update_metrics(phase=1)

        result = PhaseResult(
            phase_number=1,
            phase_name="💡 Idea Generation & Debate",
            outputs=outputs,
            debate_result=debate,
            success=True,
        )
        self.state.phase_results.append(result)
        return result

    def run_phase_2(self) -> PhaseResult:
        """Phase 2: Product planning — CTO architecture + marketing audience."""
        outputs = {}

        # CTO designs architecture
        arch = self.cto.design_architecture(self.state.idea)
        self.state.architecture = arch
        outputs["CTO — Architecture"] = arch

        # Marketing defines audience
        audience = self.marketing.define_audience(self.state.idea)
        self.state.target_audience = audience
        outputs["Marketing — Target Audience"] = audience

        # CEO refines vision
        vision = self.ceo.respond(
            f"Given this architecture:\n{arch}\n\nAnd this audience:\n{audience}\n\n"
            f"Refine our product vision into one powerful paragraph."
        )
        self.state.product_description = vision
        outputs["CEO — Refined Vision"] = vision

        # Investor challenges
        challenge = self.investor.challenge_assumption(
            f"Our target audience is: {audience[:200]}"
        )
        outputs["Investor — Challenge"] = challenge

        self._update_metrics(phase=2)

        result = PhaseResult(
            phase_number=2,
            phase_name="🏗️ Product Planning",
            outputs=outputs,
        )
        self.state.phase_results.append(result)
        return result

    def run_phase_3(self) -> PhaseResult:
        """Phase 3: MVP creation — CTO builds, customer reacts."""
        outputs = {}

        # CTO generates MVP code
        code = self.cto.generate_code(
            f"Core feature for: {self.state.idea[:200]}"
        )
        outputs["CTO — MVP Code"] = code

        # Tech risk assessment
        risks = self.cto.evaluate_tech_risk(self.state.product_description)
        outputs["CTO — Tech Risks"] = risks

        # Customer first impression
        impression = self.customer.give_first_impression(self.state.product_description)
        outputs["Customer — First Impression"] = impression

        # Customer feature requests
        features = self.customer.request_features(self.state.idea[:100])
        outputs["Customer — Feature Requests"] = features

        self._update_metrics(phase=3)

        result = PhaseResult(
            phase_number=3,
            phase_name="💻 MVP Creation",
            outputs=outputs,
        )
        self.state.phase_results.append(result)
        return result

    def run_phase_4(self) -> PhaseResult:
        """Phase 4: Go-to-market — marketing launches, customer reacts."""
        outputs = {}

        # Marketing creates campaign
        campaign = self.marketing.create_campaign(
            self.state.idea[:200], self.state.target_audience[:200]
        )
        self.state.campaign = campaign
        outputs["Marketing — Campaign"] = campaign

        # Ad copy
        ads = self.marketing.write_ad_copy(self.state.idea[:150])
        outputs["Marketing — Ad Copy"] = ads

        # Customer willingness to pay
        wtp = self.customer.willingness_to_pay(self.state.idea[:150])
        outputs["Customer — Pricing Feedback"] = wtp

        self._update_metrics(phase=4)

        result = PhaseResult(
            phase_number=4,
            phase_name="📣 Go-To-Market",
            outputs=outputs,
        )
        self.state.phase_results.append(result)
        return result

    def run_phase_5(self) -> PhaseResult:
        """Phase 5: Funding pitch — CEO pitches, investor decides."""
        outputs = {}

        # Build full pitch
        full_pitch = (
            f"STARTUP PITCH\n\n"
            f"Idea: {self.state.idea}\n\n"
            f"Product: {self.state.product_description}\n\n"
            f"Architecture: {self.state.architecture[:300]}\n\n"
            f"Target Audience: {self.state.target_audience[:200]}\n\n"
            f"Campaign: {self.state.campaign[:200]}\n\n"
            f"Metrics: {self.state.metrics}"
        )

        # CEO delivers pitch
        pitch = self.ceo.respond(
            f"Deliver our funding pitch in 3 powerful paragraphs:\n{full_pitch}"
        )
        outputs["CEO — Funding Pitch"] = pitch

        # Investor evaluates
        evaluation = self.investor.evaluate_pitch(pitch)
        outputs["Investor — Evaluation"] = evaluation

        # Final funding decision
        decision, reason = self.investor.funding_decision(full_pitch)
        self.state.funding_decision = decision
        self.state.funding_reason = reason
        outputs["Investor — Final Decision"] = f"**{decision}**\n\n{reason}"

        # Update valuation if funded
        if decision in ("FUND", "CONDITIONAL"):
            self.state.metrics["valuation"] = 2_500_000
            self.state.metrics["runway_months"] = 24

        self._update_metrics(phase=5)

        result = PhaseResult(
            phase_number=5,
            phase_name="💸 Funding Pitch",
            outputs=outputs,
            success=decision != "PASS",
        )
        self.state.phase_results.append(result)
        return result

    def _update_metrics(self, phase: int):
        """Simulate metric growth as phases complete."""
        growth = {
            1: {"users": 0,    "revenue": 0,       "growth_rate": 0},
            2: {"users": 50,   "revenue": 0,        "growth_rate": 5},
            3: {"users": 250,  "revenue": 2500,     "growth_rate": 15},
            4: {"users": 1200, "revenue": 12000,    "growth_rate": 35},
            5: {"users": 3500, "revenue": 45000,    "growth_rate": 68},
        }
        m = growth.get(phase, {})
        self.state.metrics.update(m)

    def reset(self):
        """Reset for a new startup run."""
        for agent in self.all_agents:
            agent.memory.clear()
            agent.message_history = []
        self.state = StartupState()