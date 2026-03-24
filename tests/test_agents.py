"""
test_agents.py
--------------
Unit tests for agents and core modules.
Run with: python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from unittest.mock import patch, MagicMock


# ── Memory Store ──
class TestMemoryStore:
    def test_store_and_retrieve(self):
        from memory.vector_store import MemoryStore
        store = MemoryStore("test_collection")
        store.clear()
        store.store("We decided to build an AI product")
        results = store.retrieve("AI startup decision")
        assert isinstance(results, list)

    def test_empty_retrieve(self):
        from memory.vector_store import MemoryStore
        store = MemoryStore("test_empty")
        store.clear()
        results = store.retrieve("anything")
        assert results == []

    def test_clear(self):
        from memory.vector_store import MemoryStore
        store = MemoryStore("test_clear")
        store.store("some memory")
        store.clear()
        assert store.count() == 0


# ── Agent instantiation (no API call) ──
class TestAgentInit:
    def test_ceo_init(self):
        from agents.ceo_agent import CEOAgent
        agent = CEOAgent()
        assert agent.name == "CEO"
        assert agent.role == "Chief Executive Officer"
        assert agent.emoji == "🧑‍💼"

    def test_cto_init(self):
        from agents.cto_agent import CTOAgent
        agent = CTOAgent()
        assert agent.name == "CTO"

    def test_investor_init(self):
        from agents.investor_agent import InvestorAgent
        agent = InvestorAgent()
        assert agent.name == "Investor"

    def test_all_agents_have_memory(self):
        from agents import CEOAgent, CTOAgent, MarketingAgent, InvestorAgent, CustomerAgent
        for AgentClass in [CEOAgent, CTOAgent, MarketingAgent, InvestorAgent, CustomerAgent]:
            agent = AgentClass()
            assert hasattr(agent, "memory")
            assert hasattr(agent, "message_history")


# ── Code executor ──
class TestCodeExecutor:
    def test_simple_execution(self):
        from tools.code_executor import execute_python
        result = execute_python("print('hello world')")
        assert result["success"] is True
        assert "hello world" in result["stdout"]

    def test_error_handling(self):
        from tools.code_executor import execute_python
        result = execute_python("raise ValueError('test error')")
        assert result["success"] is False

    def test_timeout(self):
        from tools.code_executor import execute_python
        result = execute_python("import time; time.sleep(30)", timeout=1)
        assert result["success"] is False
        assert "timed out" in result["error"].lower()


# ── File storage ──
class TestFileStorage:
    def test_save_and_load(self):
        from tools.file_storage import save_text, OUTPUT_DIR
        import os
        path = save_text("test_output.txt", "test content")
        assert os.path.exists(path)
        with open(path) as f:
            assert f.read() == "test content"
        os.unlink(path)


# ── Pivot engine ──
class TestPivotEngine:
    @patch("agents.base_agent.client")
    def test_pivot_called(self, mock_client):
        mock_client.chat.completions.create.return_value = MagicMock(
            choices=[MagicMock(message=MagicMock(content="New pivoted idea"))]
        )
        from orchestrator.pivot_engine import PivotEngine
        from agents.ceo_agent import CEOAgent
        from agents.investor_agent import InvestorAgent
        ceo = CEOAgent()
        investor = InvestorAgent()
        engine = PivotEngine(ceo, investor)
        result = engine.pivot("Old failing idea", "No market fit")
        assert isinstance(result, str)
        assert len(result) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])