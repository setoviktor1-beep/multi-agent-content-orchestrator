#!/bin/bash

echo "================================================"
echo "Multi-Agent Content Orchestrator - Setup"
echo "================================================"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python
echo -n "Checking Python installation... "
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo -e "${GREEN}✓${NC} Python $PYTHON_VERSION found"
else
    echo -e "${RED}✗${NC} Python 3 not found!"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

# Check pip
echo -n "Checking pip... "
if command -v pip3 &> /dev/null; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC} pip not found!"
    exit 1
fi

echo ""
echo "Choose your AI provider:"
echo "1. Anthropic Claude (recommended)"
echo "2. OpenAI GPT"
echo "3. Google Gemini"
echo "4. Install all (recommended for flexibility)"
echo ""
read -p "Enter choice (1-4): " CHOICE

case $CHOICE in
    1)
        echo ""
        echo "Installing Anthropic Claude support..."
        pip3 install anthropic
        PROVIDER="ANTHROPIC"
        ;;
    2)
        echo ""
        echo "Installing OpenAI support..."
        pip3 install openai
        PROVIDER="OPENAI"
        ;;
    3)
        echo ""
        echo "Installing Google Gemini support..."
        pip3 install google-generativeai
        PROVIDER="GEMINI"
        ;;
    4)
        echo ""
        echo "Installing all providers..."
        pip3 install anthropic openai google-generativeai
        PROVIDER="ANTHROPIC"
        ;;
    *)
        echo "Invalid choice"
        exit 1
        ;;
esac

echo ""
echo -e "${GREEN}✓${NC} Dependencies installed!"
echo ""

# API Key setup
echo "================================================"
echo "API Key Setup"
echo "================================================"
echo ""

case $PROVIDER in
    ANTHROPIC)
        echo "Get your Anthropic API key from: https://console.anthropic.com/"
        echo ""
        read -p "Enter your Anthropic API key (or press Enter to skip): " API_KEY
        if [ ! -z "$API_KEY" ]; then
            echo "export ANTHROPIC_API_KEY='$API_KEY'" >> ~/.bashrc
            echo "export ANTHROPIC_API_KEY='$API_KEY'" >> ~/.zshrc 2>/dev/null
            export ANTHROPIC_API_KEY="$API_KEY"
            echo -e "${GREEN}✓${NC} API key configured!"
        fi
        ;;
    OPENAI)
        echo "Get your OpenAI API key from: https://platform.openai.com/"
        echo ""
        read -p "Enter your OpenAI API key (or press Enter to skip): " API_KEY
        if [ ! -z "$API_KEY" ]; then
            echo "export OPENAI_API_KEY='$API_KEY'" >> ~/.bashrc
            echo "export OPENAI_API_KEY='$API_KEY'" >> ~/.zshrc 2>/dev/null
            export OPENAI_API_KEY="$API_KEY"
            echo -e "${GREEN}✓${NC} API key configured!"
        fi
        ;;
    GEMINI)
        echo "Get your Gemini API key from: https://ai.google.dev/"
        echo ""
        read -p "Enter your Gemini API key (or press Enter to skip): " API_KEY
        if [ ! -z "$API_KEY" ]; then
            echo "export GEMINI_API_KEY='$API_KEY'" >> ~/.bashrc
            echo "export GEMINI_API_KEY='$API_KEY'" >> ~/.zshrc 2>/dev/null
            export GEMINI_API_KEY="$API_KEY"
            echo -e "${GREEN}✓${NC} API key configured!"
        fi
        ;;
esac

echo ""
echo "================================================"
echo "Setup Complete!"
echo "================================================"
echo ""
echo "Next steps:"
echo ""
echo "1. Restart your terminal (or run: source ~/.bashrc)"
echo "2. Run the demo:"
echo "   cd $(pwd)"
echo "   python3 examples/demo.py"
echo ""
echo "3. Read the documentation:"
echo "   - QUICK_START.md for 5-minute guide"
echo "   - README.md for full documentation"
echo ""
echo -e "${GREEN}Happy content creating! 🚀${NC}"
echo ""
