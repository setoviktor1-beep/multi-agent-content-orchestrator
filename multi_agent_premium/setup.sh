#!/bin/bash

# Multi-Agent Content Orchestrator - Premium Installer
# One-click setup for production use

set -e  # Exit on error

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
BOLD='\033[1m'
NC='\033[0m' # No Color

# Configuration
VERSION="1.0.0"
PRODUCT_NAME="Multi-Agent Content Orchestrator"
CONFIG_FILE=".env"

echo ""
echo -e "${BOLD}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${BOLD}║  ${BLUE}${PRODUCT_NAME}${NC}${BOLD}           ║${NC}"
echo -e "${BOLD}║  Premium Setup Wizard v${VERSION}                      ║${NC}"
echo -e "${BOLD}╚════════════════════════════════════════════════════════╝${NC}"
echo ""

# Step 1: System Check
echo -e "${BOLD}[1/6] System Check${NC}"
echo "─────────────────────────────────────────────────────────"

# Check Python
if command -v python3 &> /dev/null; then
    PY_VERSION=$(python3 --version | awk '{print $2}')
    PY_MAJOR=$(echo $PY_VERSION | cut -d. -f1)
    PY_MINOR=$(echo $PY_VERSION | cut -d. -f2)
    
    if [ "$PY_MAJOR" -ge 3 ] && [ "$PY_MINOR" -ge 8 ]; then
        echo -e "${GREEN}✓${NC} Python $PY_VERSION (OK)"
    else
        echo -e "${RED}✗${NC} Python 3.8+ required (found $PY_VERSION)"
        exit 1
    fi
else
    echo -e "${RED}✗${NC} Python 3 not found"
    echo "Install from: https://www.python.org/downloads/"
    exit 1
fi

# Check pip
if command -v pip3 &> /dev/null; then
    echo -e "${GREEN}✓${NC} pip3 installed"
else
    echo -e "${RED}✗${NC} pip3 not found"
    exit 1
fi

echo ""

# Step 2: Choose Provider
echo -e "${BOLD}[2/6] Choose AI Provider${NC}"
echo "─────────────────────────────────────────────────────────"
echo ""
echo "Select your AI provider:"
echo "  ${BOLD}1)${NC} Anthropic Claude (recommended for quality)"
echo "  ${BOLD}2)${NC} OpenAI GPT (recommended for speed)"
echo "  ${BOLD}3)${NC} Google Gemini (recommended for cost)"
echo "  ${BOLD}4)${NC} Install all (maximum flexibility)"
echo ""
read -p "Enter choice [1-4]: " PROVIDER_CHOICE

case $PROVIDER_CHOICE in
    1)
        PROVIDER="anthropic"
        PROVIDER_NAME="Anthropic Claude"
        PACKAGE="anthropic"
        ENV_KEY="ANTHROPIC_API_KEY"
        ;;
    2)
        PROVIDER="openai"
        PROVIDER_NAME="OpenAI GPT"
        PACKAGE="openai"
        ENV_KEY="OPENAI_API_KEY"
        ;;
    3)
        PROVIDER="gemini"
        PROVIDER_NAME="Google Gemini"
        PACKAGE="google-generativeai"
        ENV_KEY="GEMINI_API_KEY"
        ;;
    4)
        PROVIDER="all"
        PROVIDER_NAME="All Providers"
        PACKAGE="anthropic openai google-generativeai"
        ENV_KEY="ANTHROPIC_API_KEY"  # Default
        ;;
    *)
        echo -e "${RED}✗${NC} Invalid choice"
        exit 1
        ;;
esac

echo -e "${GREEN}✓${NC} Selected: $PROVIDER_NAME"
echo ""

# Step 3: Install Dependencies
echo -e "${BOLD}[3/6] Installing Dependencies${NC}"
echo "─────────────────────────────────────────────────────────"

pip3 install $PACKAGE --quiet

echo -e "${GREEN}✓${NC} Dependencies installed"
echo ""

# Step 4: API Configuration
echo -e "${BOLD}[4/6] API Configuration${NC}"
echo "─────────────────────────────────────────────────────────"
echo ""

if [ "$PROVIDER" == "all" ]; then
    echo "You chose all providers. Configure at least one API key:"
    echo ""
    
    # Anthropic
    echo -e "${BOLD}Anthropic Claude:${NC}"
    echo "Get key from: https://console.anthropic.com/"
    read -p "API Key (or press Enter to skip): " ANTHROPIC_KEY
    
    # OpenAI
    echo ""
    echo -e "${BOLD}OpenAI GPT:${NC}"
    echo "Get key from: https://platform.openai.com/"
    read -p "API Key (or press Enter to skip): " OPENAI_KEY
    
    # Gemini
    echo ""
    echo -e "${BOLD}Google Gemini:${NC}"
    echo "Get key from: https://ai.google.dev/"
    read -p "API Key (or press Enter to skip): " GEMINI_KEY
    
    # Create .env
    cat > $CONFIG_FILE << EOF
# Multi-Agent Content Orchestrator Configuration
# Generated: $(date)

# API Keys (at least one required)
ANTHROPIC_API_KEY=${ANTHROPIC_KEY}
OPENAI_API_KEY=${OPENAI_KEY}
GEMINI_API_KEY=${GEMINI_KEY}

# System Settings
VERSION=${VERSION}
DEBUG=false
EOF

else
    echo "Get your $PROVIDER_NAME API key:"
    case $PROVIDER in
        anthropic) echo "→ https://console.anthropic.com/" ;;
        openai)    echo "→ https://platform.openai.com/" ;;
        gemini)    echo "→ https://ai.google.dev/" ;;
    esac
    echo ""
    read -p "Enter API Key: " API_KEY
    
    if [ -z "$API_KEY" ]; then
        echo -e "${RED}✗${NC} API key required"
        exit 1
    fi
    
    # Create .env
    cat > $CONFIG_FILE << EOF
# Multi-Agent Content Orchestrator Configuration
# Generated: $(date)

# API Key
${ENV_KEY}=${API_KEY}

# System Settings
VERSION=${VERSION}
DEBUG=false
EOF
fi

echo -e "${GREEN}✓${NC} Configuration saved to .env"
echo ""

# Step 5: Verify Installation
echo -e "${BOLD}[5/6] Verifying Installation${NC}"
echo "─────────────────────────────────────────────────────────"

python3 config_check.py

echo ""

# Step 6: Complete
echo -e "${BOLD}[6/6] Setup Complete!${NC}"
echo "─────────────────────────────────────────────────────────"
echo ""
echo -e "${GREEN}✓${NC} Installation successful!"
echo ""
echo -e "${BOLD}Quick Start:${NC}"
echo "  ${BLUE}python3 run.py${NC}              # Interactive mode"
echo "  ${BLUE}python3 quick_test.py${NC}       # Quick test"
echo "  ${BLUE}docker-compose up${NC}           # Docker deployment"
echo ""
echo -e "${BOLD}Documentation:${NC}"
echo "  ./docs/USER_GUIDE.md      # User guide"
echo "  ./docs/TUTORIAL.md        # Step-by-step tutorial"
echo "  ./docs/EXAMPLES.md        # Example workflows"
echo ""
echo -e "${BOLD}Support:${NC}"
echo "  Email: support@example.com"
echo "  Docs:  https://docs.example.com"
echo ""
echo "─────────────────────────────────────────────────────────"
echo -e "${GREEN}Ready to create AI-powered content! 🚀${NC}"
echo ""
