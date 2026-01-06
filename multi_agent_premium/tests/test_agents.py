"""
Unit Tests for Multi-Agent System
"""

import unittest
from unittest.mock import Mock, patch
import sys
import os

# Add parent to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_adapters import Message, APIResponse
from api_adapters.base_adapter import BaseAPIAdapter
from core.base_agent import BaseAgent
from agents.researcher import ResearcherAgent
from agents.writer import WriterAgent
from agents.editor import EditorAgent

class MockAPIAdapter(BaseAPIAdapter):
    """Mock adapter for testing"""
    
    def __init__(self, api_key: str = "test", model: str = "test-model"):
        super().__init__(api_key, model)
        self.call_count = 0
    
    def chat(self, messages, system=None, **kwargs):
        self.call_count += 1
        return APIResponse(
            content="Mock response from AI",
            model=self.model,
            usage={"input_tokens": 100, "output_tokens": 50},
            finish_reason="stop"
        )
    
    def stream_chat(self, messages, system=None, **kwargs):
        for char in "Mock streaming response":
            yield char
    
    def get_model_name(self):
        return self.model

class TestAPIAdapters(unittest.TestCase):
    """Test API adapter system"""
    
    def test_mock_adapter(self):
        """Test mock adapter works"""
        adapter = MockAPIAdapter()
        
        response = adapter.chat([
            Message(role="user", content="Test")
        ])
        
        self.assertEqual(response.content, "Mock response from AI")
        self.assertEqual(adapter.call_count, 1)
    
    def test_streaming(self):
        """Test streaming works"""
        adapter = MockAPIAdapter()
        
        chunks = list(adapter.stream_chat([
            Message(role="user", content="Test")
        ]))
        
        self.assertEqual("".join(chunks), "Mock streaming response")

class TestAgents(unittest.TestCase):
    """Test agent functionality"""
    
    def setUp(self):
        """Set up test agents"""
        self.mock_adapter = MockAPIAdapter()
    
    def test_researcher_initialization(self):
        """Test researcher agent creates correctly"""
        researcher = ResearcherAgent(api_adapter=self.mock_adapter)
        
        self.assertEqual(researcher.name, "Researcher")
        self.assertEqual(researcher.role, "Research and Fact-Finding Specialist")
    
    def test_writer_initialization(self):
        """Test writer agent creates correctly"""
        writer = WriterAgent(api_adapter=self.mock_adapter)
        
        self.assertEqual(writer.name, "Writer")
        self.assertEqual(writer.role, "Content Creation Specialist")
    
    def test_editor_initialization(self):
        """Test editor agent creates correctly"""
        editor = EditorAgent(api_adapter=self.mock_adapter)
        
        self.assertEqual(editor.name, "Editor")
        self.assertEqual(editor.role, "Content Review and Quality Specialist")
    
    def test_agent_chat(self):
        """Test agent can chat"""
        researcher = ResearcherAgent(api_adapter=self.mock_adapter)
        
        response = researcher.chat("Test question")
        
        self.assertEqual(response, "Mock response from AI")
        self.assertEqual(self.mock_adapter.call_count, 1)
    
    def test_agent_history(self):
        """Test conversation history tracking"""
        researcher = ResearcherAgent(api_adapter=self.mock_adapter)
        
        researcher.chat("First message")
        researcher.chat("Second message")
        
        self.assertEqual(len(researcher.conversation_history), 4)  # 2 user + 2 assistant
    
    def test_agent_clear_history(self):
        """Test clearing history"""
        researcher = ResearcherAgent(api_adapter=self.mock_adapter)
        
        researcher.chat("Message")
        researcher.clear_history()
        
        self.assertEqual(len(researcher.conversation_history), 0)
    
    def test_agent_stats(self):
        """Test statistics tracking"""
        researcher = ResearcherAgent(api_adapter=self.mock_adapter)
        
        researcher.chat("Message 1")
        researcher.chat("Message 2")
        
        stats = researcher.get_stats()
        
        self.assertEqual(stats["total_requests"], 2)
        self.assertEqual(stats["name"], "Researcher")
        self.assertIn("total_tokens_used", stats)

class TestResearcherMethods(unittest.TestCase):
    """Test researcher-specific methods"""
    
    def setUp(self):
        self.researcher = ResearcherAgent(api_adapter=MockAPIAdapter())
    
    def test_research_topic(self):
        """Test research_topic method"""
        result = self.researcher.research_topic(
            topic="AI Ethics",
            depth="standard"
        )
        
        self.assertIn("topic", result)
        self.assertIn("findings", result)
        self.assertEqual(result["topic"], "AI Ethics")
    
    def test_fact_check(self):
        """Test fact_check method"""
        claims = [
            "The sky is blue",
            "Water boils at 100°C"
        ]
        
        result = self.researcher.fact_check(claims)
        
        self.assertIn("claims", result)
        self.assertIn("verification", result)

class TestWriterMethods(unittest.TestCase):
    """Test writer-specific methods"""
    
    def setUp(self):
        self.writer = WriterAgent(api_adapter=MockAPIAdapter())
    
    def test_write_content(self):
        """Test write_content method"""
        result = self.writer.write_content(
            topic="Technology Trends",
            content_type="blog_post",
            tone="professional"
        )
        
        self.assertIn("topic", result)
        self.assertIn("content", result)
        self.assertEqual(result["type"], "blog_post")

class TestEditorMethods(unittest.TestCase):
    """Test editor-specific methods"""
    
    def setUp(self):
        self.editor = EditorAgent(api_adapter=MockAPIAdapter())
    
    def test_review_content(self):
        """Test review_content method"""
        result = self.editor.review_content(
            content="Sample content to review"
        )
        
        self.assertIn("feedback", result)
        self.assertIn("verdict", result)
        self.assertIn(result["verdict"], ["APPROVE", "NEEDS_REVISION", "REJECT"])

if __name__ == "__main__":
    print("Running Multi-Agent System Tests...")
    print("="*60)
    unittest.main(verbosity=2)
