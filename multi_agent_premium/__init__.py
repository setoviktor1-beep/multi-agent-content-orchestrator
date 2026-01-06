"""
Multi-Agent Content Orchestrator
Version 1.0.0
"""

__version__ = "1.0.0"
__author__ = "Your Name"

# Import main components for easy access
from .core.orchestrator import Orchestrator
from .api_adapters import APIFactory, APIProvider
from .agents.researcher import ResearcherAgent
from .agents.writer import WriterAgent
from .agents.editor import EditorAgent

__all__ = [
    'Orchestrator',
    'APIFactory',
    'APIProvider',
    'ResearcherAgent',
    'WriterAgent',
    'EditorAgent',
]
