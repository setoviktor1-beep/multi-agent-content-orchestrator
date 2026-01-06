#!/usr/bin/env python3
"""
Multi-Agent Content Orchestrator - CLI Runner
Direct runnable entry point
"""

import sys
import os
from pathlib import Path

# Add current dir to path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    """Main CLI entry point"""
    
    print("\n" + "="*60)
    print("🤖 Multi-Agent Content Orchestrator")
    print("="*60 + "\n")
    
    # Check API keys
    api_keys = {
        "Anthropic": os.getenv("ANTHROPIC_API_KEY"),
        "OpenAI": os.getenv("OPENAI_API_KEY"),
        "Gemini": os.getenv("GEMINI_API_KEY"),
    }
    
    available = [k for k, v in api_keys.items() if v]
    
    if not available:
        print("❌ ERROR: No API keys found!")
        print("\nSet at least one:")
        print("  export ANTHROPIC_API_KEY='sk-ant-...'")
        print("  export OPENAI_API_KEY='sk-...'")
        print("  export GEMINI_API_KEY='...'")
        sys.exit(1)
    
    print(f"✅ Available APIs: {', '.join(available)}\n")
    
    # Import after path setup
    from core.orchestrator import Orchestrator
    from api_adapters import APIFactory
    
    # Interactive mode
    print("Enter content details (or Ctrl+C to quit):\n")
    
    try:
        topic = input("📝 Topic: ").strip()
        if not topic:
            print("Topic required!")
            sys.exit(1)
        
        print("\nContent types: blog_post, article, social_media, email")
        content_type = input("📄 Type [blog_post]: ").strip() or "blog_post"
        
        print("\nTones: professional, casual, technical, friendly")
        tone = input("🎭 Tone [professional]: ").strip() or "professional"
        
        word_count = input("📏 Word count [500]: ").strip()
        word_count = int(word_count) if word_count else 500
        
        print("\nResearch depth: quick, standard, deep")
        depth = input("🔍 Research [standard]: ").strip() or "standard"
        
        print("\n" + "="*60)
        print("🚀 Starting content generation...")
        print("="*60 + "\n")
        
        # Create and run
        orchestrator = Orchestrator()
        
        result = orchestrator.create_content(
            topic=topic,
            content_type=content_type,
            tone=tone,
            word_count=word_count,
            research_depth=depth
        )
        
        # Output
        print("\n" + "="*60)
        print("✅ FINAL CONTENT")
        print("="*60 + "\n")
        print(result["final_content"])
        print("\n" + "="*60)
        
        # Stats
        stats = orchestrator.get_agent_stats()
        print("\n📊 STATISTICS:")
        total_tokens = sum(s["total_tokens_used"] for s in stats.values())
        print(f"  Total tokens: {total_tokens}")
        print(f"  Model: {stats['writer']['model']}")
        
        # Save option
        save = input("\n💾 Save to file? (y/n): ").strip().lower()
        if save == 'y':
            filename = f"output_{result['id']}.md"
            with open(filename, 'w') as f:
                f.write(f"# {topic}\n\n")
                f.write(result["final_content"])
            print(f"✅ Saved to: {filename}")
        
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
