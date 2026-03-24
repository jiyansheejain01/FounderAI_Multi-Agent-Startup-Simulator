"""
base_agent.py
-------------
All agents inherit from BaseAgent. Handles Groq API calls,
memory retrieval, and message formatting.
"""

from groq import Groq
from dotenv import load_dotenv
import os
from memory.vector_store import MemoryStore

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

AGENT_EMOJIS = {
    "CEO": "🧑‍💼",
    "CTO": "👨‍💻",
    "Marketing": "📢",
    "Investor": "💰",
    "Customer": "🧑‍🤝‍🧑",
}

AGENT_COLORS = {
    "CEO":       "#FF6B6B",
    "CTO":       "#4ECDC4",
    "Marketing": "#FFE66D",
    "Investor":  "#A8E6CF",
    "Customer":  "#FF8B94",
}


class BaseAgent:
    """
    Base class for all startup agents.
    Each agent has a name, role, personality, and persistent memory.
    """

    def __init__(self, name: str, role: str, personality: str, system_prompt: str):
        self.name = name
        self.role = role
        self.personality = personality
        self.system_prompt = system_prompt
        self.memory = MemoryStore(collection_name=name.lower())
        self.emoji = AGENT_EMOJIS.get(name, "🤖")
        self.color = AGENT_COLORS.get(name, "#FFFFFF")
        self.message_history = []  # short-term context window

    def respond(self, user_message: str, context: str = "") -> str:
        """
        Generate a response using Groq + LLaMA 3.1.
        Injects relevant memory and current context into the prompt.
        """

        # Retrieve relevant past memories
        memories = self.memory.retrieve(user_message, n_results=3)
        memory_block = ""
        if memories:
            memory_block = "\n\nRelevant past decisions you remember:\n" + "\n".join(
                f"- {m}" for m in memories
            )

        # Build full system prompt
        full_system = f"{self.system_prompt}{memory_block}"
        if context:
            full_system += f"\n\nCurrent meeting context:\n{context}"

        # Build messages
        messages = [{"role": "system", "content": full_system}]
        messages += self.message_history[-6:]  # last 3 exchanges
        messages.append({"role": "user", "content": user_message})

        # Call Groq
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.85,
            max_tokens=512,
        )
        reply = response.choices[0].message.content.strip()

        # Update short-term history
        self.message_history.append({"role": "user", "content": user_message})
        self.message_history.append({"role": "assistant", "content": reply})

        # Store to long-term memory
        self.memory.store(f"[{self.name}] {reply}")

        return reply

    def vote(self, proposal: str) -> tuple[str, str]:
        """
        Returns a (vote, reason) tuple: vote is 'approve' or 'reject'.
        """
        prompt = (
            f"Proposal: {proposal}\n\n"
            f"As the {self.name} with a {self.personality} personality, "
            f"do you APPROVE or REJECT this proposal? "
            f"Reply with exactly: APPROVE or REJECT on the first line, "
            f"then one sentence of reasoning."
        )
        raw = self.respond(prompt)
        lines = raw.strip().split("\n")
        decision = "approve" if "APPROVE" in lines[0].upper() else "reject"
        reason = lines[1].strip() if len(lines) > 1 else raw
        return decision, reason

    def __repr__(self):
        return f"<{self.name} | {self.role}>"