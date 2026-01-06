"""
Multi-Agent Content Orchestrator - Main Demo
Quick start guide for content creation
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.orchestrator import Orchestrator
from api_adapters import APIFactory, APIProvider

def demo_basic_usage():
    """Basic usage example - uses default API provider"""
    print("\n" + "="*60)
    print("DEMO 1: Basic Usage (Default Provider)")
    print("="*60)
    
    # Create orchestrator (uses default API from factory.py)
    orchestrator = Orchestrator()
    
    # Create content
    result = orchestrator.create_content(
        topic="The Future of Artificial Intelligence",
        content_type="blog_post",
        tone="professional",
        word_count=500,
        research_depth="standard"
    )
    
    # Print final content
    print("\n📄 FINAL CONTENT:")
    print("="*60)
    print(result["final_content"])
    print("="*60)
    
    # Show stats
    print("\n📊 AGENT STATISTICS:")
    stats = orchestrator.get_agent_stats()
    for agent_name, agent_stats in stats.items():
        print(f"\n{agent_name.upper()}:")
        print(f"  Model: {agent_stats['model']}")
        print(f"  Requests: {agent_stats['total_requests']}")
        print(f"  Tokens: {agent_stats['total_tokens_used']}")

def demo_different_provider():
    """Example using different API provider"""
    print("\n" + "="*60)
    print("DEMO 2: Using Different Provider")
    print("="*60)
    
    # Option 1: Change in factory.py (recommended)
    # Open api_adapters/factory.py and change DEFAULT_PROVIDER
    
    # Option 2: Override at runtime
    api_adapter = APIFactory.create(
        provider=APIProvider.OPENAI,  # or APIProvider.GEMINI
        # api_key will be read from OPENAI_API_KEY env var
    )
    
    orchestrator = Orchestrator(api_adapter=api_adapter)
    
    result = orchestrator.create_content(
        topic="Benefits of Exercise",
        content_type="social_media",
        tone="casual",
        word_count=200
    )
    
    print("\n📄 FINAL CONTENT:")
    print(result["final_content"])

def demo_individual_agents():
    """Example using agents individually"""
    print("\n" + "="*60)
    print("DEMO 3: Using Individual Agents")
    print("="*60)
    
    from agents.researcher import ResearcherAgent
    from agents.writer import WriterAgent
    from agents.editor import EditorAgent
    
    # Create agents
    researcher = ResearcherAgent()
    writer = WriterAgent()
    editor = EditorAgent()
    
    # Use researcher
    print("\n🔍 Researching...")
    research = researcher.research_topic(
        topic="Machine Learning Basics",
        depth="quick"
    )
    print(research["findings"])
    
    # Use writer
    print("\n✍️  Writing...")
    content = writer.write_content(
        topic="Machine Learning Basics",
        content_type="article",
        research_data=research["findings"],
        word_count=300
    )
    print(content["content"])
    
    # Use editor
    print("\n📋 Reviewing...")
    review = editor.review_content(
        content=content["content"],
        requirements={"tone": "educational"}
    )
    print(review["feedback"])

def demo_streaming():
    """Example with streaming output"""
    print("\n" + "="*60)
    print("DEMO 4: Streaming Output")
    print("="*60)
    
    from agents.writer import WriterAgent
    
    writer = WriterAgent()
    
    print("\n✍️  Writing (streaming)...\n")
    for chunk in writer.stream_chat(
        "Write a short poem about technology",
    ):
        print(chunk, end="", flush=True)
    
    print("\n")

if __name__ == "__main__":
    # Check if API key is set
    if not os.getenv("ANTHROPIC_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("⚠️  WARNING: No API keys found in environment!")
        print("Set ANTHROPIC_API_KEY or OPENAI_API_KEY")
        print("\nExample:")
        print("  export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)
    
    # Run demos
    print("\n🎯 Multi-Agent Content Orchestrator Demo")
    print("Choose a demo to run:\n")
    print("1. Basic Usage (Full Workflow)")
    print("2. Different API Provider")
    print("3. Individual Agents")
    print("4. Streaming Output")
    print("5. Run All Demos")
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    if choice == "1":
        demo_basic_usage()
    elif choice == "2":
        demo_different_provider()
    elif choice == "3":
        demo_individual_agents()
    elif choice == "4":
        demo_streaming()
    elif choice == "5":
        demo_basic_usage()
        demo_different_provider()
        demo_individual_agents()
        demo_streaming()
    else:
        print("Invalid choice")
