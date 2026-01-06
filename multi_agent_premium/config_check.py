#!/usr/bin/env python3
"""
Configuration checker - validates setup before running
"""

import sys
import os
from pathlib import Path

def check_config():
    """Check if system is properly configured"""
    
    print("\n" + "="*60)
    print("🔧 Configuration Check")
    print("="*60 + "\n")
    
    issues = []
    warnings = []
    
    # Check Python version
    py_version = sys.version_info
    print(f"Python version: {py_version.major}.{py_version.minor}.{py_version.micro}")
    if py_version < (3, 8):
        issues.append("Python 3.8+ required")
    else:
        print("  ✅ Python version OK\n")
    
    # Check API keys
    print("API Keys:")
    api_keys = {
        "ANTHROPIC_API_KEY": os.getenv("ANTHROPIC_API_KEY"),
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
        "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY"),
    }
    
    found_keys = []
    for key, value in api_keys.items():
        if value:
            print(f"  ✅ {key}: {'*' * 10}{value[-4:]}")
            found_keys.append(key.replace("_API_KEY", ""))
        else:
            print(f"  ❌ {key}: Not set")
    
    if not found_keys:
        issues.append("No API keys found. Set at least one.")
    else:
        print(f"\n  Available providers: {', '.join(found_keys)}\n")
    
    # Check dependencies
    print("Dependencies:")
    deps_status = {}
    
    try:
        import anthropic
        deps_status["anthropic"] = anthropic.__version__
        print(f"  ✅ anthropic: {anthropic.__version__}")
    except ImportError:
        deps_status["anthropic"] = None
        if "ANTHROPIC" in found_keys:
            issues.append("anthropic package not installed but API key is set")
        else:
            print("  ⚠️  anthropic: Not installed")
    
    try:
        import openai
        deps_status["openai"] = openai.__version__
        print(f"  ✅ openai: {openai.__version__}")
    except ImportError:
        deps_status["openai"] = None
        if "OPENAI" in found_keys:
            issues.append("openai package not installed but API key is set")
        else:
            print("  ⚠️  openai: Not installed")
    
    try:
        import google.generativeai
        deps_status["gemini"] = "installed"
        print(f"  ✅ google-generativeai: installed")
    except ImportError:
        deps_status["gemini"] = None
        if "GEMINI" in found_keys:
            issues.append("google-generativeai package not installed but API key is set")
        else:
            print("  ⚠️  google-generativeai: Not installed")
    
    print()
    
    # Check project structure
    print("Project Structure:")
    required_dirs = ["agents", "core", "api_adapters", "examples"]
    for dirname in required_dirs:
        path = Path(__file__).parent / dirname
        if path.exists():
            print(f"  ✅ {dirname}/")
        else:
            print(f"  ❌ {dirname}/ - Missing!")
            issues.append(f"Missing directory: {dirname}/")
    
    print()
    
    # Summary
    print("="*60)
    if issues:
        print("❌ CONFIGURATION ISSUES FOUND:")
        for issue in issues:
            print(f"  • {issue}")
        print("\nFix these issues before running the system.")
        return False
    elif warnings:
        print("⚠️  WARNINGS:")
        for warning in warnings:
            print(f"  • {warning}")
        print("\nSystem should work but check warnings.")
        return True
    else:
        print("✅ ALL CHECKS PASSED!")
        print("\nReady to run:")
        print("  python run.py              # Interactive mode")
        print("  python quick_test.py       # Quick test")
        print("  python examples/demo.py    # Full demo")
        return True
    
    print("="*60 + "\n")

if __name__ == "__main__":
    success = check_config()
    sys.exit(0 if success else 1)
