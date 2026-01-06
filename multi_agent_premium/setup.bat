@echo off
REM Multi-Agent Content Orchestrator - Windows Installer
REM One-click setup for Windows users

setlocal enabledelayedexpansion

title Multi-Agent Content Orchestrator - Setup

echo.
echo ========================================================
echo   Multi-Agent Content Orchestrator
echo   Premium Setup Wizard v1.0.0
echo ========================================================
echo.

REM Step 1: System Check
echo [1/6] System Check
echo --------------------------------------------------------

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [X] Python not found
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYVER=%%i
echo [OK] Python !PYVER! installed
echo.

REM Step 2: Choose Provider
echo [2/6] Choose AI Provider
echo --------------------------------------------------------
echo.
echo Select your AI provider:
echo   1) Anthropic Claude (recommended for quality)
echo   2) OpenAI GPT (recommended for speed)
echo   3) Google Gemini (recommended for cost)
echo   4) Install all (maximum flexibility)
echo.
set /p PROVIDER_CHOICE="Enter choice [1-4]: "

if "%PROVIDER_CHOICE%"=="1" (
    set PROVIDER=anthropic
    set PACKAGE=anthropic
    set ENV_KEY=ANTHROPIC_API_KEY
) else if "%PROVIDER_CHOICE%"=="2" (
    set PROVIDER=openai
    set PACKAGE=openai
    set ENV_KEY=OPENAI_API_KEY
) else if "%PROVIDER_CHOICE%"=="3" (
    set PROVIDER=gemini
    set PACKAGE=google-generativeai
    set ENV_KEY=GEMINI_API_KEY
) else if "%PROVIDER_CHOICE%"=="4" (
    set PROVIDER=all
    set PACKAGE=anthropic openai google-generativeai
    set ENV_KEY=ANTHROPIC_API_KEY
) else (
    echo [X] Invalid choice
    pause
    exit /b 1
)

echo [OK] Provider selected
echo.

REM Step 3: Install Dependencies
echo [3/6] Installing Dependencies
echo --------------------------------------------------------

pip install !PACKAGE! --quiet
echo [OK] Dependencies installed
echo.

REM Step 4: API Configuration
echo [4/6] API Configuration
echo --------------------------------------------------------
echo.

if "%PROVIDER%"=="all" (
    echo You chose all providers. Configure at least one API key:
    echo.
    
    echo Anthropic Claude:
    echo Get key from: https://console.anthropic.com/
    set /p ANTHROPIC_KEY="API Key (or press Enter to skip): "
    
    echo.
    echo OpenAI GPT:
    echo Get key from: https://platform.openai.com/
    set /p OPENAI_KEY="API Key (or press Enter to skip): "
    
    echo.
    echo Google Gemini:
    echo Get key from: https://ai.google.dev/
    set /p GEMINI_KEY="API Key (or press Enter to skip): "
    
    REM Create .env
    (
        echo # Multi-Agent Content Orchestrator Configuration
        echo # Generated: %date% %time%
        echo.
        echo # API Keys
        echo ANTHROPIC_API_KEY=!ANTHROPIC_KEY!
        echo OPENAI_API_KEY=!OPENAI_KEY!
        echo GEMINI_API_KEY=!GEMINI_KEY!
        echo.
        echo # System Settings
        echo VERSION=1.0.0
        echo DEBUG=false
    ) > .env
    
) else (
    if "%PROVIDER%"=="anthropic" echo Get key from: https://console.anthropic.com/
    if "%PROVIDER%"=="openai" echo Get key from: https://platform.openai.com/
    if "%PROVIDER%"=="gemini" echo Get key from: https://ai.google.dev/
    echo.
    set /p API_KEY="Enter API Key: "
    
    if "!API_KEY!"=="" (
        echo [X] API key required
        pause
        exit /b 1
    )
    
    REM Create .env
    (
        echo # Multi-Agent Content Orchestrator Configuration
        echo # Generated: %date% %time%
        echo.
        echo # API Key
        echo !ENV_KEY!=!API_KEY!
        echo.
        echo # System Settings
        echo VERSION=1.0.0
        echo DEBUG=false
    ) > .env
)

echo [OK] Configuration saved to .env
echo.

REM Step 5: Verify
echo [5/6] Verifying Installation
echo --------------------------------------------------------

python config_check.py
echo.

REM Step 6: Complete
echo [6/6] Setup Complete!
echo --------------------------------------------------------
echo.
echo [OK] Installation successful!
echo.
echo Quick Start:
echo   python run.py              # Interactive mode
echo   python quick_test.py       # Quick test
echo.
echo Documentation:
echo   .\docs\USER_GUIDE.md
echo   .\docs\TUTORIAL.md
echo.
echo ========================================================
echo Ready to create AI-powered content!
echo ========================================================
echo.
pause
