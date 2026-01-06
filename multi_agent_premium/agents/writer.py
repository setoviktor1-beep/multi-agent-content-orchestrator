"""
Writer Agent
Specialized in content creation, writing, and storytelling
"""

from typing import Dict, Any, Optional
from core.base_agent import BaseAgent

class WriterAgent(BaseAgent):
    """Agent specialized in content creation"""
    
    def __init__(self, **kwargs):
        super().__init__(
            name="Writer",
            role="Content Creation Specialist",
            **kwargs
        )
        
    def get_system_prompt(self) -> str:
        return """You are a professional content writer with expertise in:

- Engaging and clear writing
- Adapting tone and style to audience
- Structuring content effectively
- Storytelling and narrative flow
- SEO-friendly content creation

Your responsibilities:
1. Create high-quality, engaging content
2. Match the requested tone and style
3. Ensure clarity and readability
4. Incorporate research findings naturally
5. Follow content structure guidelines

Writing Guidelines:
- Use clear, concise language
- Engage readers from the first sentence
- Break content into digestible sections
- Use examples and metaphors when helpful
- Maintain consistent voice throughout
- Ensure logical flow between ideas

Be creative, engaging, and professional in all your writing."""

    def write_content(
        self,
        topic: str,
        content_type: str = "blog_post",
        tone: str = "professional",
        research_data: Optional[str] = None,
        word_count: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Write content based on specifications
        
        Args:
            topic: Content topic
            content_type: Type (blog_post, article, social, email, etc.)
            tone: Writing tone (professional, casual, technical, etc.)
            research_data: Research findings to incorporate
            word_count: Target word count
            
        Returns:
            Dict with written content
        """
        context = {
            "content_type": content_type,
            "tone": tone,
            "word_count": word_count
        }
        
        prompt = f"Write a {content_type} about: {topic}\n\n"
        prompt += f"Tone: {tone}\n"
        
        if word_count:
            prompt += f"Target length: ~{word_count} words\n"
        
        if research_data:
            prompt += f"\nResearch Data to Incorporate:\n{research_data}\n"
        
        prompt += "\nCreate engaging, well-structured content."
        
        response = self.chat(prompt, context=context)
        
        return {
            "topic": topic,
            "content": response,
            "type": content_type,
            "tone": tone,
            "timestamp": self.created_at.isoformat()
        }
    
    def rewrite_section(
        self,
        original: str,
        instructions: str
    ) -> str:
        """
        Rewrite a section based on instructions
        
        Args:
            original: Original text
            instructions: Rewriting instructions
            
        Returns:
            Rewritten content
        """
        prompt = f"""Rewrite the following section according to these instructions:

Instructions: {instructions}

Original Text:
{original}

Provide only the rewritten version."""

        return self.chat(prompt)
