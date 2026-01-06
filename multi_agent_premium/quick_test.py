#!/usr/bin/env python3
"""
Quick test - generates content with one command
Usage: python quick_test.py "Your topic here"
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

def quick_test(topic=None):
    """Quick content generation test"""
    
    if not topic and len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    
    if not topic:
        topic = "The Benefits of AI in Healthcare"
    
    print(f"\n🚀 Quick Test: Generating content about '{topic}'...\n")
    
    from core.orchestrator import Orchestrator
    
    orchestrator = Orchestrator(max_iterations=1)
    
    result = orchestrator.create_content(
        topic=topic,
        content_type="blog_post",
        tone="professional",
        word_count=300,
        research_depth="quick",
        auto_approve=True  # Skip revision loop for speed
    )
    
    print("\n" + "="*60)
    print("RESULT:")
    print("="*60)
    print(result["final_content"])
    print("="*60 + "\n")
    
    stats = orchestrator.get_agent_stats()
    total = sum(s["total_tokens_used"] for s in stats.values())
    print(f"✅ Done! Used {total} tokens\n")

if __name__ == "__main__":
    import os
    if not any(os.getenv(k) for k in ["ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GEMINI_API_KEY"]):
        print("❌ Set API key first: export ANTHROPIC_API_KEY='...'")
        sys.exit(1)
    
    quick_test()
