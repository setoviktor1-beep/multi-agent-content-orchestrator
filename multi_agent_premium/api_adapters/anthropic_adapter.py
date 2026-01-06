"""
Anthropic Claude API Adapter
"""

from typing import List, Optional, Dict, Any
import anthropic
from .base_adapter import BaseAPIAdapter, Message, APIResponse

class AnthropicAdapter(BaseAPIAdapter):
    """Adapter for Anthropic Claude API"""
    
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-20250514"):
        super().__init__(api_key, model)
        self.client = anthropic.Anthropic(api_key=api_key)
        
    def chat(
        self,
        messages: List[Message],
        system: Optional[str] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0,
        **kwargs
    ) -> APIResponse:
        """Send chat request to Anthropic API"""
        
        # Convert to Anthropic format
        anthropic_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]
        
        # Make API call
        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system if system else [],
            messages=anthropic_messages,
            **kwargs
        )
        
        # Convert to standard format
        return APIResponse(
            content=response.content[0].text,
            model=response.model,
            usage={
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens,
            },
            finish_reason=response.stop_reason,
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
        """Stream chat responses from Anthropic API"""
        
        anthropic_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]
        
        with self.client.messages.stream(
            model=self.model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system if system else [],
            messages=anthropic_messages,
            **kwargs
        ) as stream:
            for text in stream.text_stream:
                yield text
    
    def get_model_name(self) -> str:
        """Return the model name"""
        return self.model
