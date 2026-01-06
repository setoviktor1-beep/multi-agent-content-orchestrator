# 🤖 Multi-Agent Content Orchestrator

**Version:** 1.0.0 Premium  
**Professional multi-agent system for automated content creation**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-ready-green.svg)](https://www.docker.com/)

> 🎯 **Production-ready** | 🔌 **Multi-API** | 🐳 **Docker** | 📚 **Complete Docs**

---

## 🌟 What Makes This Premium?

✨ **One-Click Setup** - Automated installers for Mac, Windows, Linux  
🎯 **Ready to Use** - No configuration hassle, works out of the box  
🐳 **Docker Deploy** - Production-ready containerization  
📖 **Complete Docs** - User guide, tutorials, examples for non-technical users  
💳 **Sales Ready** - Stripe integration guide included  
🧪 **Tested** - Full test suite with quality assurance  
🔧 **Support Ready** - Troubleshooting guides and FAQs  

---

## ✨ Features

- 🔄 **Multi-Agent Workflow**: Coordinated Researcher → Writer → Editor pipeline
- 🔌 **Universal API Support**: Switch between Anthropic, OpenAI, Gemini in ONE line
- 🎯 **Production Ready**: Professional code with error handling and logging
- 📊 **Built-in Analytics**: Track token usage and performance
- 🚀 **Easy to Use**: Simple API, extensive examples
- 💰 **Commercial Ready**: Clean code, ready to sell

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│          Orchestrator (Coordinator)             │
└─────────────────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
  ┌──────────┐  ┌──────────┐  ┌──────────┐
  │Researcher│  │  Writer  │  │  Editor  │
  └──────────┘  └──────────┘  └──────────┘
        │             │             │
        └─────────────┼─────────────┘
                      ▼
        ┌─────────────────────────────┐
        │   Universal API Adapter      │
        ├─────────────────────────────┤
        │ • Anthropic Claude           │
        │ • OpenAI GPT                 │
        │ • Google Gemini              │
        └─────────────────────────────┘
```

## 🚀 Quick Start

### Option 1: Auto Setup (Recommended)

```bash
# 1. Extract ZIP
unzip multi_agent_system_PROFESSIONAL.zip
cd multi_agent_system

# 2. Run auto-install
./install.sh

# 3. Check configuration
python config_check.py

# 4. Run!
python run.py              # Interactive CLI
# or
python quick_test.py      # Quick test
# or
python examples/demo.py   # Full demo
```

### Option 2: Manual Setup

```bash
# 1. Install dependencies (choose one or more)
pip install anthropic                    # For Claude
pip install openai                       # For OpenAI
pip install google-generativeai          # For Gemini

# 2. Set API key
export ANTHROPIC_API_KEY='sk-ant-...'   # Or OPENAI_API_KEY or GEMINI_API_KEY

# 3. Verify setup
python config_check.py

# 4. Run
python run.py
```

### Quick Test (30 seconds)

```bash
# Generate content immediately
python quick_test.py "Your topic here"
```

### Basic Usage (In Code)

```python
from core.orchestrator import Orchestrator

# Create orchestrator
orchestrator = Orchestrator()

# Generate content
result = orchestrator.create_content(
    topic="The Future of AI",
    content_type="blog_post",
    tone="professional",
    word_count=500
)

# Get final content
print(result["final_content"])
```

### That's it! 🎉

## 🔧 Switching API Providers

### Method 1: Change Default (Recommended)

Open `api_adapters/factory.py` and change this line:

```python
DEFAULT_PROVIDER = APIProvider.ANTHROPIC  # 👈 CHANGE THIS
```

Options:
- `APIProvider.ANTHROPIC` - Claude
- `APIProvider.OPENAI` - GPT
- `APIProvider.GEMINI` - Gemini

### Method 2: Override at Runtime

```python
from api_adapters import APIFactory, APIProvider

# Create specific adapter
api = APIFactory.create(
    provider=APIProvider.OPENAI,  # or GEMINI
    api_key="your-key"
)

# Use with orchestrator
orchestrator = Orchestrator(api_adapter=api)
```

## 🖥️ Command-Line Usage

### Interactive CLI Mode

```bash
python run.py
```

This launches an interactive prompt where you can:
- Enter topic
- Choose content type (blog_post, article, social_media, email)
- Set tone (professional, casual, technical, friendly)
- Specify word count
- Select research depth (quick, standard, deep)
- Save output to file

### Quick Test Mode

```bash
# Generate content immediately
python quick_test.py "Your topic"

# Example
python quick_test.py "Benefits of Remote Work"
```

### Configuration Check

```bash
# Verify setup before running
python config_check.py
```

Checks:
- ✅ Python version
- ✅ API keys
- ✅ Dependencies installed
- ✅ Project structure

## 📚 Usage Examples

### Example 1: Full Workflow

```python
from core.orchestrator import Orchestrator

orchestrator = Orchestrator()

result = orchestrator.create_content(
    topic="Climate Change Solutions",
    content_type="article",
    tone="informative",
    word_count=1000,
    research_depth="deep"
)

# Export workflow
orchestrator.export_workflow(result, "workflow.json")

# Get statistics
stats = orchestrator.get_agent_stats()
print(f"Total tokens used: {stats['writer']['total_tokens_used']}")
```

### Example 2: Individual Agents

```python
from agents.researcher import ResearcherAgent
from agents.writer import WriterAgent
from agents.editor import EditorAgent

# Use agents separately
researcher = ResearcherAgent()
research = researcher.research_topic("Quantum Computing")

writer = WriterAgent()
content = writer.write_content(
    topic="Quantum Computing",
    research_data=research["findings"]
)

editor = EditorAgent()
review = editor.review_content(content["content"])
```

### Example 3: Streaming Output

```python
from agents.writer import WriterAgent

writer = WriterAgent()

for chunk in writer.stream_chat("Write about space exploration"):
    print(chunk, end="", flush=True)
```

### Example 4: Custom Configuration

```python
from core.orchestrator import Orchestrator
from api_adapters import APIFactory, APIProvider

# Use GPT-4 for writer, Claude for editor
writer_api = APIFactory.create(
    provider=APIProvider.OPENAI,
    model="gpt-4o"
)

editor_api = APIFactory.create(
    provider=APIProvider.ANTHROPIC,
    model="claude-sonnet-4-20250514"
)

# Create agents with different models
from agents.writer import WriterAgent
from agents.editor import EditorAgent

writer = WriterAgent(api_adapter=writer_api)
editor = EditorAgent(api_adapter=editor_api)
```

## 📁 Project Structure

```
multi_agent_system/
│
├── api_adapters/          # Universal API layer
│   ├── base_adapter.py    # Base interface
│   ├── anthropic_adapter.py
│   ├── openai_adapter.py
│   ├── gemini_adapter.py
│   └── factory.py         # 🔥 CHANGE API HERE 🔥
│
├── core/                  # Core system
│   ├── base_agent.py      # Base agent class
│   └── orchestrator.py    # Main coordinator
│
├── agents/                # Specialized agents
│   ├── researcher.py      # Research agent
│   ├── writer.py          # Writing agent
│   └── editor.py          # Editing agent
│
├── workflows/             # Workflow templates
├── config/                # Configuration
├── tests/                 # Tests
└── examples/              # Usage examples
    └── demo.py            # Demo script
```

## 🎯 Agent Capabilities

### Researcher Agent
- Topic research and analysis
- Fact-finding and verification
- Source credibility assessment
- Data organization

### Writer Agent
- Content creation (blogs, articles, social media, emails)
- Tone and style adaptation
- SEO-friendly writing
- Multiple content formats

### Editor Agent
- Grammar and style checking
- Fact verification
- Quality assurance
- Constructive feedback
- Approval workflow

## 💼 Commercial Use

This system is designed to be sold as a product. Key selling points:

✅ **Multi-Provider Support** - Not locked to one API  
✅ **Production Ready** - Error handling, logging, stats  
✅ **Easy Integration** - Simple API, good documentation  
✅ **Scalable** - Add new agents easily  
✅ **Workflow Automation** - End-to-end content creation  
✅ **Cost Tracking** - Built-in token usage monitoring  

## 🔑 API Key Setup

### Option 1: Environment Variables

```bash
export ANTHROPIC_API_KEY='sk-ant-...'
export OPENAI_API_KEY='sk-...'
export GEMINI_API_KEY='...'
```

### Option 2: In Code

```python
api = APIFactory.create(
    provider=APIProvider.ANTHROPIC,
    api_key="your-key-here"
)
```

### Option 3: .env File

Create `.env` file:
```
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
GEMINI_API_KEY=...
```

Then load it:
```python
from dotenv import load_dotenv
load_dotenv()
```

## 🧪 Running Examples

```bash
# Run interactive demo
python examples/demo.py

# Choose from:
# 1. Basic Usage (Full Workflow)
# 2. Different API Provider
# 3. Individual Agents
# 4. Streaming Output
# 5. Run All Demos
```

## 📊 Monitoring & Analytics

```python
orchestrator = Orchestrator()

# Create content...

# Get detailed statistics
stats = orchestrator.get_agent_stats()

for agent_name, data in stats.items():
    print(f"{agent_name}:")
    print(f"  Model: {data['model']}")
    print(f"  Requests: {data['total_requests']}")
    print(f"  Tokens: {data['total_tokens_used']}")
    print(f"  Messages: {data['conversation_length']}")
```

## 🛠️ Customization

### Add New Agent

```python
from core.base_agent import BaseAgent

class CustomAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(
            name="Custom",
            role="Custom Specialist",
            **kwargs
        )
    
    def get_system_prompt(self) -> str:
        return "Your system prompt here"
    
    def custom_method(self, input_data):
        return self.chat(f"Process: {input_data}")
```

### Add New API Provider

1. Create adapter in `api_adapters/`
2. Inherit from `BaseAPIAdapter`
3. Implement `chat()` and `stream_chat()`
4. Add to `factory.py`

## ❓ FAQ

**Q: Which API provider is best?**  
A: Depends on your needs:
- **Claude**: Best reasoning, long context
- **GPT-4**: Fastest, good general performance
- **Gemini**: Cost-effective, multimodal

**Q: Can I mix providers?**  
A: Yes! Each agent can use a different provider.

**Q: How much does it cost?**  
A: Depends on usage. Track with `get_agent_stats()`.

**Q: Can I add more agents?**  
A: Yes! Extend `BaseAgent` class.

## 📄 License

[Your License Here]

## 🤝 Support

For questions or issues:
- Email: [your-email]
- GitHub: [your-repo]

---

**Built with ❤️ for professional content automation**
