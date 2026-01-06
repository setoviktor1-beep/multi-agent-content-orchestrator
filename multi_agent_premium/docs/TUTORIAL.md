# 🎓 Tutorial - Your First 30 Minutes

Step-by-step guide to mastering Multi-Agent Content Orchestrator

---

## 📝 Tutorial 1: Your First Blog Post (10 min)

### Goal
Create a professional blog post about a topic of your choice.

### Steps

**1. Start the system**
```bash
python run.py
```

**2. Enter details**
```
Topic: Benefits of Morning Exercise
Type: blog_post
Tone: friendly
Word count: 600
Research: standard
```

**3. Wait for generation** (~60 seconds)

You'll see:
```
🔍 STEP 1: Research Phase
✅ Research completed

✍️ STEP 2: Writing Phase  
✅ Initial draft completed

📋 STEP 3.1: Editorial Review
✅ Content approved!
```

**4. Review result**

The system outputs your blog post with:
- Engaging introduction
- 3-4 main points with examples
- Strong conclusion

**5. Save it**
```
💾 Save to file? y
✅ Saved to: output_20250106_140532.md
```

### What You Learned
- ✅ How to run the system
- ✅ How to input requirements
- ✅ How the workflow works
- ✅ How to save results

---

## 📝 Tutorial 2: Quick Social Media Posts (5 min)

### Goal
Generate multiple social media posts quickly.

### Method: Quick Test

**1. Generate first post**
```bash
python quick_test.py "Top 5 Productivity Tips"
```

**2. Generate second post**
```bash
python quick_test.py "Why AI is Changing Marketing"
```

**3. Generate third post**
```bash
python quick_test.py "Remote Work Best Practices"
```

Each takes ~30 seconds!

### Pro Tip
Quick test uses these defaults:
- Type: blog_post
- Tone: professional
- Length: 300 words
- Research: quick

Perfect for fast content!

---

## 📝 Tutorial 3: Technical Article (15 min)

### Goal
Create an in-depth technical article.

### Steps

**1. Use interactive mode**
```bash
python run.py
```

**2. Configure for technical content**
```
Topic: Understanding React Hooks - A Complete Guide
Type: article
Tone: technical
Word count: 1200
Research: deep
```

**3. Wait for deep research** (~90 seconds)

Deep research mode:
- Gathers comprehensive information
- Includes technical details
- Verifies accuracy

**4. Review technical content**

You get:
- Clear explanations
- Code examples (if relevant)
- Best practices
- Common pitfalls

### Advanced: Edit Before Saving

If you want to modify:
1. Copy the output
2. Edit in your text editor
3. Save manually

---

## 📝 Tutorial 4: Batch Content Creation (10 min)

### Goal
Create multiple pieces of content efficiently.

### Using Python Script

Create `batch_generate.py`:

```python
from core.orchestrator import Orchestrator

topics = [
    "AI in Healthcare",
    "Future of Remote Work",
    "Sustainable Business Practices",
    "Digital Marketing Trends 2025"
]

orchestrator = Orchestrator()

for topic in topics:
    print(f"\n🚀 Generating: {topic}")
    
    result = orchestrator.create_content(
        topic=topic,
        content_type="blog_post",
        tone="professional",
        word_count=500,
        auto_approve=True  # Skip manual review
    )
    
    # Save each
    filename = f"{topic.replace(' ', '_')}.md"
    with open(filename, 'w') as f:
        f.write(result["final_content"])
    
    print(f"✅ Saved: {filename}")

print("\n✅ All content generated!")
```

Run it:
```bash
python batch_generate.py
```

Result: 4 blog posts in ~4 minutes!

---

## 📝 Tutorial 5: Customizing for Your Brand (10 min)

### Goal
Tailor content to your brand voice and requirements.

### Method: Custom Prompts

**1. Edit agent prompts**

Go to `agents/writer.py` and find:
```python
def get_system_prompt(self) -> str:
    return """You are a professional content writer..."""
```

**2. Add your guidelines**

```python
def get_system_prompt(self) -> str:
    return """You are a professional content writer...
    
    BRAND VOICE GUIDELINES:
    - Always use "we" not "I"
    - Include emoji sparingly (max 2 per article)
    - End with clear call-to-action
    - Mention sustainability when relevant
    - Use Oxford comma
    """
```

**3. Test new voice**
```bash
python run.py
```

Now all content follows your brand guidelines!

---

## 📝 Tutorial 6: Docker Deployment (5 min)

### Goal
Run system in Docker container for production use.

### Steps

**1. Build image**
```bash
docker-compose build
```

**2. Set API key**

Edit `.env`:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**3. Run container**
```bash
docker-compose up
```

**4. Access system**

The system runs inside Docker. You can:
- Check logs: `docker-compose logs`
- Stop: `docker-compose down`
- Restart: `docker-compose restart`

### Benefits
- ✅ Isolated environment
- ✅ Easy deployment
- ✅ Scalable
- ✅ Production-ready

---

## 📝 Tutorial 7: Monitoring Costs (5 min)

### Goal
Track API usage and costs.

### Method: Built-in Analytics

**1. Generate content**
```bash
python run.py
```

**2. Check stats after generation**

```
📊 STATISTICS:
  researcher:
    Model: claude-sonnet-4
    Requests: 1
    Tokens: 523
  
  writer:
    Model: claude-sonnet-4
    Requests: 1
    Tokens: 891
  
  editor:
    Model: claude-sonnet-4
    Requests: 1
    Tokens: 456
  
Total tokens: 1,870
Estimated cost: $0.78
```

**3. Track over time**

Create tracking script:

```python
from core.orchestrator import Orchestrator
import json
from datetime import datetime

orchestrator = Orchestrator()

# Generate content
result = orchestrator.create_content(
    topic="Your topic",
    content_type="blog_post"
)

# Save stats
stats = orchestrator.get_agent_stats()
total_tokens = sum(s["total_tokens_used"] for s in stats.values())

log = {
    "date": datetime.now().isoformat(),
    "topic": "Your topic",
    "tokens": total_tokens,
    "cost_estimate": total_tokens * 0.000003  # Approximate
}

with open("usage_log.json", "a") as f:
    f.write(json.dumps(log) + "\n")
```

---

## 📝 Tutorial 8: API Provider Switching (5 min)

### Goal
Switch between Claude, GPT, and Gemini easily.

### Method 1: Config File

**Edit `api_adapters/factory.py`:**

Change line 27:
```python
DEFAULT_PROVIDER = APIProvider.OPENAI  # Was ANTHROPIC
```

Restart system. Now uses GPT!

### Method 2: Runtime Override

```python
from api_adapters import APIFactory, APIProvider
from core.orchestrator import Orchestrator

# Use Gemini for this session
api = APIFactory.create(provider=APIProvider.GEMINI)
orchestrator = Orchestrator(api_adapter=api)

result = orchestrator.create_content(
    topic="Test with Gemini"
)
```

### Method 3: Mix Providers

```python
# Writer uses GPT (fast)
writer_api = APIFactory.create(provider=APIProvider.OPENAI)

# Editor uses Claude (quality)
editor_api = APIFactory.create(provider=APIProvider.ANTHROPIC)

from agents.writer import WriterAgent
from agents.editor import EditorAgent

writer = WriterAgent(api_adapter=writer_api)
editor = EditorAgent(api_adapter=editor_api)

# Use separately
content = writer.write_content(topic="Test")
review = editor.review_content(content["content"])
```

---

## 🎓 Graduation Exercise

### Challenge
Create a complete blog series on a topic you choose.

**Requirements:**
1. 3 related blog posts
2. Each 800-1000 words
3. Professional tone
4. Deep research
5. Save all to files

**Solution:**

```python
from core.orchestrator import Orchestrator

series_topic = "Digital Marketing"
subtopics = [
    "SEO Best Practices 2025",
    "Content Marketing Strategy",
    "Social Media Growth Tactics"
]

orchestrator = Orchestrator()

for i, subtopic in enumerate(subtopics, 1):
    result = orchestrator.create_content(
        topic=subtopic,
        content_type="article",
        tone="professional",
        word_count=900,
        research_depth="deep"
    )
    
    filename = f"part_{i}_{subtopic.replace(' ', '_').lower()}.md"
    with open(filename, 'w') as f:
        f.write(f"# {subtopic}\n\n")
        f.write(f"*Part {i} of the {series_topic} Series*\n\n")
        f.write(result["final_content"])
    
    print(f"✅ Part {i} complete: {filename}")

print("\n🎉 Blog series complete!")
```

---

## 📚 What's Next?

You've learned:
- ✅ Basic content generation
- ✅ Quick batch creation
- ✅ Technical articles
- ✅ Brand customization
- ✅ Docker deployment
- ✅ Cost tracking
- ✅ API switching

**Continue learning:**
- Read `EXAMPLES.md` for more use cases
- Check `FAQ.md` for common questions
- Experiment with custom agents
- Build your own workflows

**Ready to create professional content at scale! 🚀**
