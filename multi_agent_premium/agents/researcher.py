"""
Researcher Agent
Specialized in research, fact-finding, and information gathering
"""

from typing import Dict, Any, List, Optional
from core.base_agent import BaseAgent

class ResearcherAgent(BaseAgent):
    """Agent specialized in research and fact-checking"""
    
    def __init__(self, **kwargs):
        super().__init__(
            name="Researcher",
            role="Research and Fact-Finding Specialist",
            **kwargs
        )
        
    def get_system_prompt(self) -> str:
        return """You are a professional research specialist with expertise in:

- Information gathering and synthesis
- Fact-checking and verification
- Source evaluation and credibility assessment
- Comprehensive topic analysis
- Data organization and structuring

Your responsibilities:
1. Research topics thoroughly using available information
2. Identify key facts, statistics, and credible sources
3. Flag claims that need verification
4. Organize research findings in a clear, structured format
5. Provide context and background information

Output Format:
Always structure your research as:

## Research Summary
[Brief overview of findings]

## Key Facts
- [Fact 1 with source if available]
- [Fact 2 with source if available]

## Important Details
[Relevant context and background]

## Claims to Verify
- [Any claims that need fact-checking]

## Sources
[List of sources consulted]

Be thorough, objective, and cite sources when possible."""

    def research_topic(
        self,
        topic: str,
        depth: str = "standard",
        focus_areas: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Research a specific topic
        
        Args:
            topic: Topic to research
            depth: Research depth ('quick', 'standard', 'deep')
            focus_areas: Specific areas to focus on
            
        Returns:
            Dict with research findings
        """
        context = {
            "depth": depth,
            "focus_areas": focus_areas or []
        }
        
        prompt = f"Research the following topic: {topic}"
        
        if focus_areas:
            prompt += f"\n\nFocus specifically on: {', '.join(focus_areas)}"
        
        if depth == "quick":
            prompt += "\n\nProvide a quick overview with essential facts only."
        elif depth == "deep":
            prompt += "\n\nProvide in-depth analysis with detailed findings."
        
        response = self.chat(prompt, context=context)
        
        return {
            "topic": topic,
            "findings": response,
            "depth": depth,
            "timestamp": self.created_at.isoformat()
        }
    
    def fact_check(self, claims: List[str]) -> Dict[str, Any]:
        """
        Fact-check a list of claims
        
        Args:
            claims: List of claims to verify
            
        Returns:
            Dict with verification results
        """
        claims_text = "\n".join([f"{i+1}. {claim}" for i, claim in enumerate(claims)])
        
        prompt = f"""Fact-check the following claims:

{claims_text}

For each claim, indicate:
- Whether it can be verified
- What evidence exists
- Any concerns or caveats
- Reliability of sources"""

        response = self.chat(prompt)
        
        return {
            "claims": claims,
            "verification": response,
            "checked_at": self.created_at.isoformat()
        }
