"""
Base API Adapter Interface
All API providers must implement this interface
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from dataclasses import dataclass

@dataclass
class Message:
    """Universal message format"""
    role: str  # 'user' or 'assistant'
    content: str

@dataclass
class APIResponse:
    """Standardized API response"""
    content: str
    model: str
    usage: Dict[str, int]
    finish_reason: str
    raw_response: Any = None

class BaseAPIAdapter(ABC):
    """Abstract base class for all API adapters"""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        
    @abstractmethod
    def chat(
        self,
        messages: List[Message],
        system: Optional[str] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0,
        **kwargs
    ) -> APIResponse:
        """
        Send chat request to API
        
        Args:
            messages: List of Message objects
            system: System prompt (optional)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            **kwargs: Additional provider-specific parameters
            
        Returns:
            APIResponse object
        """
        pass
    
    @abstractmethod
    def stream_chat(
        self,
        messages: List[Message],
        system: Optional[str] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0,
        **kwargs
    ):
        """Stream chat responses (generator)"""
        pass
    
    @abstractmethod
    def get_model_name(self) -> str:
        """Return the actual model being used"""
        pass
