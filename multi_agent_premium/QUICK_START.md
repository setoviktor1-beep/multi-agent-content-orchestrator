# 🚀 Quick Start Guide - Multi-Agent Content Orchestrator

## For Buyers / New Users

This guide gets you up and running in 5 minutes.

---

## Step 1: Get an API Key (2 minutes)

You need ONE of these:

### Option A: Anthropic Claude (Recommended)
1. Go to https://console.anthropic.com/
2. Sign up and get API key
3. Copy your key (starts with `sk-ant-`)

### Option B: OpenAI GPT
1. Go to https://platform.openai.com/
2. Sign up and get API key  
3. Copy your key (starts with `sk-`)

### Option C: Google Gemini
1. Go to https://ai.google.dev/
2. Get API key
3. Copy your key

---

## Step 2: Install (1 minute)

```bash
# Install Python dependencies
pip install anthropic
# or
pip install openai
# or
pip install google-generativeai

# Download the multi_agent_system folder
cd multi_agent_system
```

---

## Step 3: Configure API (30 seconds)

### Easy Way - Environment Variable:

```bash
# Mac/Linux:
export ANTHROPIC_API_KEY='your-key-here'

# Windows:
set ANTHROPIC_API_KEY=your-key-here
```

### Or - Set in Code:

Open `api_adapters/factory.py` and scroll to line ~25:

```python
DEFAULT_PROVIDER = APIProvider.ANTHROPIC  # 👈 Change if needed
```

---

## Step 4: Run Your First Agent (1 minute)

Create a file `test.py`:

```python
from core.orchestrator import Orchestrator

# Create orchestrator
orchestrator = Orchestrator()

# Generate content
result = orchestrator.create_content(
    topic="Benefits of AI in Healthcare",
    content_type="blog_post",
    tone="professional",
    word_count=500
)

# Print result
print(result["final_content"])
```

Run it:

```bash
python test.py
```

**Done! You just created AI-generated content with multi-agent workflow.** 🎉

---

## Step 5: Switch APIs (Optional)

Want to use OpenAI instead? Just change one line:

Open `api_adapters/factory.py`:

```python
# Change this line:
DEFAULT_PROVIDER = APIProvider.ANTHROPIC

# To this:
DEFAULT_PROVIDER = APIProvider.OPENAI
```

And set your OpenAI key:

```bash
export OPENAI_API_KEY='sk-...'
```

---

## Common Use Cases

### Use Case 1: Blog Post Generator

```python
from core.orchestrator import Orchestrator

orc = Orchestrator()

result = orc.create_content(
    topic="Top 10 Python Tips for Beginners",
    content_type="blog_post",
    tone="friendly",
    word_count=800,
    research_depth="standard"
)

print(result["final_content"])
```

### Use Case 2: Social Media Content

```python
result = orc.create_content(
    topic="Launch of our new product",
    content_type="social_media",
    tone="excited",
    word_count=150
)
```

### Use Case 3: Technical Article

```python
result = orc.create_content(
    topic="Understanding Kubernetes Architecture",
    content_type="article",
    tone="technical",
    word_count=1200,
    research_depth="deep"
)
```

---

## Monitoring Costs

Track your usage:

```python
# After creating content
stats = orchestrator.get_agent_stats()

for agent, data in stats.items():
    print(f"{agent}: {data['total_tokens_used']} tokens")
```

---

## Next Steps

- **Read Full README**: See `README.md` for all features
- **Run Examples**: Check `examples/demo.py`
- **Customize Agents**: Edit agent prompts in `agents/` folder
- **Add New Workflows**: Create custom workflows in `workflows/`

---

## Troubleshooting

### "API key not found"
→ Set environment variable: `export ANTHROPIC_API_KEY='your-key'`

### "Module not found: anthropic"
→ Install: `pip install anthropic`

### "ImportError: openai"
→ Either install OpenAI or switch to Anthropic in `factory.py`

### Content quality not good
→ Try different models or adjust prompts in `agents/` folder

---

## Support

Questions? Issues?
- Check `README.md` for detailed docs
- Run tests: `python tests/test_agents.py`
- Email: [your-support-email]

---

**You're all set! Start creating content with AI agents.** 🚀
