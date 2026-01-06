"""
API Adapters Package
Universal interface for multiple LLM providers
"""

from .base_adapter import BaseAPIAdapter, Message, APIResponse
from .factory import APIFactory, APIProvider
from .anthropic_adapter import AnthropicAdapter
from .openai_adapter import OpenAIAdapter
from .gemini_adapter import GeminiAdapter

__all__ = [
    'BaseAPIAdapter',
    'Message',
    'APIResponse',
    'APIFactory',
    'APIProvider',
    'AnthropicAdapter',
    'OpenAIAdapter',
    'GeminiAdapter',
]
