"""
Editor Agent  
Specialized in content review, editing, and quality assurance
"""

from typing import Dict, Any, List
from core.base_agent import BaseAgent

class EditorAgent(BaseAgent):
    """Agent specialized in editing and quality assurance"""
    
    def __init__(self, **kwargs):
        super().__init__(
            name="Editor",
            role="Content Review and Quality Specialist",
            **kwargs
        )
        
    def get_system_prompt(self) -> str:
        return """You are a professional editor with expertise in:

- Content review and quality assurance
- Grammar, spelling, and style checking
- Fact verification and accuracy
- Structural and flow improvements
- Tone and voice consistency

Your responsibilities:
1. Review content for errors and improvements
2. Check factual accuracy
3. Ensure clarity and readability
4. Verify tone matches requirements
5. Suggest specific improvements

Review Format:
Structure your feedback as:

## Overall Assessment
[Brief quality evaluation and readiness score 1-10]

## Strengths
- [What works well]

## Issues Found
### Critical Issues
- [Issues that must be fixed]

### Suggestions
- [Recommended improvements]

## Specific Edits
[Line-by-line corrections if needed]

## Verdict
[APPROVE / NEEDS_REVISION / REJECT with explanation]

Be constructive, specific, and helpful in your feedback."""

    def review_content(
        self,
        content: str,
        requirements: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Review and provide feedback on content
        
        Args:
            content: Content to review
            requirements: Dict with tone, style, accuracy requirements
            
        Returns:
            Dict with review results
        """
        context = requirements or {}
        
        prompt = f"Review the following content:\n\n{content}\n\n"
        
        if requirements:
            prompt += "Requirements:\n"
            for key, value in requirements.items():
                prompt += f"- {key}: {value}\n"
        
        prompt += "\nProvide detailed editorial feedback."
        
        response = self.chat(prompt, context=context)
        
        # Extract verdict
        verdict = "NEEDS_REVISION"  # default
        if "APPROVE" in response:
            verdict = "APPROVE"
        elif "REJECT" in response:
            verdict = "REJECT"
        
        return {
            "content_reviewed": content[:200] + "...",
            "feedback": response,
            "verdict": verdict,
            "timestamp": self.created_at.isoformat()
        }
    
    def quick_check(self, content: str) -> Dict[str, Any]:
        """
        Quick grammar and style check
        
        Args:
            content: Content to check
            
        Returns:
            Dict with quick check results
        """
        prompt = f"""Perform a quick check of this content for:
- Grammar and spelling errors
- Basic readability issues
- Obvious factual problems

Content:
{content}

Provide a brief assessment and list any critical issues."""

        response = self.chat(prompt)
        
        return {
            "quick_check": response,
            "timestamp": self.created_at.isoformat()
        }
