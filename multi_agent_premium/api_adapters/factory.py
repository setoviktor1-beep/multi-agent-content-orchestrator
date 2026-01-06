"""
API Factory - SINGLE PLACE TO CONFIGURE API PROVIDER
Change API provider here and it changes everywhere in the system
"""

from typing import Optional, Dict, Any
from enum import Enum
from .base_adapter import BaseAPIAdapter
from .anthropic_adapter import AnthropicAdapter
from .openai_adapter import OpenAIAdapter
from .gemini_adapter import GeminiAdapter

class APIProvider(Enum):
    """Available API providers"""
    ANTHROPIC = "anthropic"
    OPENAI = "openai"
    GEMINI = "gemini"

class APIFactory:
    """
    Factory for creating API adapters
    
    🔥 CHANGE API PROVIDER HERE 🔥
    This is the ONLY place you need to modify to switch providers
    """
    
    # ============================================
    # 🔧 CONFIGURATION - CHANGE ONLY THIS SECTION
    # ============================================
    
    DEFAULT_PROVIDER = APIProvider.ANTHROPIC  # 👈 CHANGE THIS
    
    # Default models for each provider
    DEFAULT_MODELS = {
        APIProvider.ANTHROPIC: "claude-sonnet-4-20250514",
        APIProvider.OPENAI: "gpt-4o",
        APIProvider.GEMINI: "gemini-2.0-flash-exp",
    }
    
    # API Key environment variable names
    API_KEY_ENV_VARS = {
        APIProvider.ANTHROPIC: "ANTHROPIC_API_KEY",
        APIProvider.OPENAI: "OPENAI_API_KEY",
        APIProvider.GEMINI: "GEMINI_API_KEY",
    }
    
    # ============================================
    # END OF CONFIGURATION
    # ============================================
    
    @classmethod
    def create(
        cls,
        provider: Optional[APIProvider] = None,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        **kwargs
    ) -> BaseAPIAdapter:
        """
        Create an API adapter
        
        Args:
            provider: API provider (uses DEFAULT_PROVIDER if None)
            api_key: API key (reads from env if None)
            model: Model name (uses default for provider if None)
            **kwargs: Additional provider-specific arguments
            
        Returns:
            Configured API adapter
            
        Example:
            # Use default provider (configured above)
            adapter = APIFactory.create(api_key="your-key")
            
            # Override provider
            adapter = APIFactory.create(
                provider=APIProvider.OPENAI,
                api_key="your-openai-key"
            )
        """
        # Use default provider if not specified
        if provider is None:
            provider = cls.DEFAULT_PROVIDER
        
        # Get default model for this provider
        if model is None:
            model = cls.DEFAULT_MODELS.get(provider)
        
        # Get API key from environment if not provided
        if api_key is None:
            import os
            env_var = cls.API_KEY_ENV_VARS.get(provider)
            api_key = os.getenv(env_var)
            if not api_key:
                raise ValueError(
                    f"API key not provided and {env_var} not found in environment"
                )
        
        # Create appropriate adapter
        if provider == APIProvider.ANTHROPIC:
            return AnthropicAdapter(api_key=api_key, model=model)
        
        elif provider == APIProvider.OPENAI:
            return OpenAIAdapter(api_key=api_key, model=model)
        
        elif provider == APIProvider.GEMINI:
            return GeminiAdapter(api_key=api_key, model=model)
        
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    @classmethod
    def get_default_provider(cls) -> APIProvider:
        """Get the currently configured default provider"""
        return cls.DEFAULT_PROVIDER
    
    @classmethod
    def get_available_providers(cls) -> list:
        """Get list of available API providers"""
        return list(APIProvider)
