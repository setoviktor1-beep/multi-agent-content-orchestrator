"""
OpenAI API Adapter
"""

from typing import List, Optional, Dict, Any
from .base_adapter import BaseAPIAdapter, Message, APIResponse

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class OpenAIAdapter(BaseAPIAdapter):
    """Adapter for OpenAI API"""
    
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        if not OPENAI_AVAILABLE:
            raise ImportError(
                "OpenAI package not installed. Install with: pip install openai"
            )
        super().__init__(api_key, model)
        self.client = OpenAI(api_key=api_key)
        
    def chat(
        self,
        messages: List[Message],
        system: Optional[str] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0,
        **kwargs
    ) -> APIResponse:
        """Send chat request to OpenAI API"""
        
        # Convert to OpenAI format
        openai_messages = []
        
        # Add system message if provided
        if system:
            openai_messages.append({"role": "system", "content": system})
        
        # Add conversation messages
        for msg in messages:
            openai_messages.append({"role": msg.role, "content": msg.content})
        
        # Make API call
        response = self.client.chat.completions.create(
            model=self.model,
            messages=openai_messages,
            max_tokens=max_tokens,
            temperature=temperature,
            **kwargs
        )
        
        # Convert to standard format
        return APIResponse(
            content=response.choices[0].message.content,
            model=response.model,
            usage={
                "input_tokens": response.usage.prompt_tokens,
                "output_tokens": response.usage.completion_tokens,
            },
            finish_reason=response.choices[0].finish_reason,
            raw_response=response
        )
    
    def stream_chat(
        self,
        messages: List[Message],
        system: Optional[str] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0,
        **kwargs
    ):
        """Stream chat responses from OpenAI API"""
        
        openai_messages = []
        if system:
            openai_messages.append({"role": "system", "content": system})
        
        for msg in messages:
            openai_messages.append({"role": msg.role, "content": msg.content})
        
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=openai_messages,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=True,
            **kwargs
        )
        
        for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    
    def get_model_name(self) -> str:
        """Return the model name"""
        return self.model
