"""
Google Gemini API Adapter
"""

from typing import List, Optional, Dict, Any
from .base_adapter import BaseAPIAdapter, Message, APIResponse

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

class GeminiAdapter(BaseAPIAdapter):
    """Adapter for Google Gemini API"""
    
    def __init__(self, api_key: str, model: str = "gemini-2.0-flash-exp"):
        if not GEMINI_AVAILABLE:
            raise ImportError(
                "Google Generative AI package not installed. "
                "Install with: pip install google-generativeai"
            )
        super().__init__(api_key, model)
        genai.configure(api_key=api_key)
        self.client = genai.GenerativeModel(model)
        
    def chat(
        self,
        messages: List[Message],
        system: Optional[str] = None,
        max_tokens: int = 4000,
        temperature: float = 1.0,
        **kwargs
    ) -> APIResponse:
        """Send chat request to Gemini API"""
        
        # Build conversation history for Gemini
        history = []
        for msg in messages[:-1]:  # All except last
            role = "user" if msg.role == "user" else "model"
            history.append({"role": role, "parts": [msg.content]})
        
        # Start chat with history
        chat = self.client.start_chat(history=history)
        
        # Configure generation
        generation_config = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }
        
        # Add system instruction if provided
        if system:
            generation_config["system_instruction"] = system
        
        # Send last message
        last_message = messages[-1].content if messages else ""
        response = chat.send_message(
            last_message,
            generation_config=generation_config,
            **kwargs
        )
        
        # Convert to standard format
        return APIResponse(
            content=response.text,
            model=self.model,
            usage={
                "input_tokens": response.usage_metadata.prompt_token_count if hasattr(response, 'usage_metadata') else 0,
                "output_tokens": response.usage_metadata.candidates_token_count if hasattr(response, 'usage_metadata') else 0,
            },
            finish_reason="stop",  # Gemini doesn't always provide this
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
        """Stream chat responses from Gemini API"""
        
        history = []
        for msg in messages[:-1]:
            role = "user" if msg.role == "user" else "model"
            history.append({"role": role, "parts": [msg.content]})
        
        chat = self.client.start_chat(history=history)
        
        generation_config = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }
        
        if system:
            generation_config["system_instruction"] = system
        
        last_message = messages[-1].content if messages else ""
        response = chat.send_message(
            last_message,
            generation_config=generation_config,
            stream=True,
            **kwargs
        )
        
        for chunk in response:
            if chunk.text:
                yield chunk.text
    
    def get_model_name(self) -> str:
        """Return the model name"""
        return self.model
