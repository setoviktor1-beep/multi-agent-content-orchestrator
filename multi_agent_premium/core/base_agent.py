"""
Base Agent Class
Foundation for all specialized agents using universal API
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime
import json

from api_adapters import APIFactory, Message, APIResponse, BaseAPIAdapter

class BaseAgent(ABC):
    """Abstract base class for all agents"""
    
    def __init__(
        self,
        name: str,
        role: str,
        api_adapter: Optional[BaseAPIAdapter] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0
    ):
        """
        Initialize agent
        
        Args:
            name: Agent name
            role: Agent role/specialization
            api_adapter: API adapter (uses factory default if None)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
        """
        self.name = name
        self.role = role
        self.max_tokens = max_tokens
        self.temperature = temperature
        
        # Create API adapter if not provided
        self.api_adapter = api_adapter or APIFactory.create()
        
        # Conversation history
        self.conversation_history: List[Message] = []
        
        # Metadata
        self.created_at = datetime.now()
        self.total_requests = 0
        self.total_tokens_used = 0
        
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent"""
        pass
    
    def chat(
        self,
        message: str,
        context: Optional[Dict[str, Any]] = None,
        save_to_history: bool = True
    ) -> str:
        """
        Send a message to the agent
        
        Args:
            message: User message
            context: Additional context dictionary
            save_to_history: Whether to save this exchange to history
            
        Returns:
            Agent's response
        """
        # Create user message
        user_msg = Message(role="user", content=message)
        
        # Build messages list
        messages = self.conversation_history.copy()
        messages.append(user_msg)
        
        # Get system prompt
        system_prompt = self.get_system_prompt()
        
        # Add context to system prompt if provided
        if context:
            context_str = "\n\nAdditional Context:\n" + json.dumps(context, indent=2)
            system_prompt += context_str
        
        # Make API call
        response = self.api_adapter.chat(
            messages=messages,
            system=system_prompt,
            max_tokens=self.max_tokens,
            temperature=self.temperature
        )
        
        # Update statistics
        self.total_requests += 1
        self.total_tokens_used += (
            response.usage.get("input_tokens", 0) +
            response.usage.get("output_tokens", 0)
        )
        
        # Save to history if requested
        if save_to_history:
            self.conversation_history.append(user_msg)
            self.conversation_history.append(
                Message(role="assistant", content=response.content)
            )
        
        return response.content
    
    def stream_chat(
        self,
        message: str,
        context: Optional[Dict[str, Any]] = None
    ):
        """
        Stream a response from the agent
        
        Args:
            message: User message
            context: Additional context dictionary
            
        Yields:
            Chunks of the response
        """
        user_msg = Message(role="user", content=message)
        messages = self.conversation_history.copy()
        messages.append(user_msg)
        
        system_prompt = self.get_system_prompt()
        if context:
            context_str = "\n\nAdditional Context:\n" + json.dumps(context, indent=2)
            system_prompt += context_str
        
        # Collect full response for history
        full_response = ""
        
        for chunk in self.api_adapter.stream_chat(
            messages=messages,
            system=system_prompt,
            max_tokens=self.max_tokens,
            temperature=self.temperature
        ):
            full_response += chunk
            yield chunk
        
        # Save to history
        self.conversation_history.append(user_msg)
        self.conversation_history.append(
            Message(role="assistant", content=full_response)
        )
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get agent statistics"""
        return {
            "name": self.name,
            "role": self.role,
            "model": self.api_adapter.get_model_name(),
            "total_requests": self.total_requests,
            "total_tokens_used": self.total_tokens_used,
            "conversation_length": len(self.conversation_history),
            "created_at": self.created_at.isoformat(),
        }
