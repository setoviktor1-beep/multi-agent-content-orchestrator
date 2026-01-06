# 📖 User Guide - Multi-Agent Content Orchestrator

**Version:** 1.0.0  
**For:** Non-Technical Users

---

## 🎯 What Is This?

Multi-Agent Content Orchestrator is an AI-powered system that automatically creates high-quality content for you. Think of it as having a **research team, writer, and editor** - all working together automatically.

### What It Does:
- ✅ Researches your topic thoroughly
- ✅ Writes professional content
- ✅ Reviews and improves the quality
- ✅ Delivers polished final content

### What You Get:
- Blog posts
- Articles
- Social media content
- Email campaigns
- Marketing copy
- And more!

---

## 🚀 Getting Started (5 Minutes)

### Step 1: Install

**Mac/Linux:**
```bash
./setup.sh
```

**Windows:**
```batch
setup.bat
```

Just follow the prompts! The installer will:
1. Check your system
2. Ask which AI provider you want (Claude/GPT/Gemini)
3. Install required software
4. Configure your API key
5. Verify everything works

### Step 2: Run

After installation, create content:

```bash
python run.py
```

### Step 3: Follow Prompts

The system will ask you:
- **Topic**: What do you want to write about?
- **Type**: Blog post? Article? Social media?
- **Tone**: Professional? Casual? Technical?
- **Length**: How many words?

### Step 4: Get Your Content!

The system will:
1. 🔍 Research the topic
2. ✍️ Write the content
3. 📋 Review and improve
4. ✅ Deliver final result

You can save it to a file or copy-paste directly.

---

## 💡 How to Use - Detailed

### Interactive Mode (Recommended for Beginners)

```bash
python run.py
```

**What Happens:**
1. You're asked for topic: e.g., "Benefits of Remote Work"
2. Choose type: blog_post, article, social_media, email
3. Set tone: professional, casual, friendly, technical
4. Set length: 300, 500, 1000 words
5. Choose research depth: quick, standard, deep
6. Wait 30-60 seconds
7. Get your content!

**Example Session:**
```
📝 Topic: Benefits of Remote Work
📄 Type [blog_post]: 
🎭 Tone [professional]: casual
📏 Word count [500]: 800
🔍 Research [standard]: 

🚀 Starting content generation...
[Research phase...]
[Writing phase...]
[Editing phase...]

✅ FINAL CONTENT
[Your polished article here]

💾 Save to file? (y/n): y
✅ Saved to: output_20250106_143022.md
```

### Quick Test (For Fast Results)

```bash
python quick_test.py "Your topic here"
```

**Example:**
```bash
python quick_test.py "Top 10 Python Tips"
```

This generates content immediately with default settings.

---

## ⚙️ Configuration

### API Keys

You need an API key from one of these providers:

**Anthropic Claude** (Recommended)
- Best quality, great for long content
- Get key: https://console.anthropic.com/
- Cost: ~$0.50 per article

**OpenAI GPT** (Fast)
- Fastest generation, good quality
- Get key: https://platform.openai.com/
- Cost: ~$0.30 per article

**Google Gemini** (Cheap)
- Most cost-effective
- Get key: https://ai.google.dev/
- Cost: ~$0.10 per article

### Changing API Provider

Edit `.env` file or change in `api_adapters/factory.py`:

```python
DEFAULT_PROVIDER = APIProvider.ANTHROPIC  # Change this
```

Options:
- `APIProvider.ANTHROPIC`
- `APIProvider.OPENAI`
- `APIProvider.GEMINI`

---

## 📊 Understanding Results

### Content Types

**Blog Post** (500-1500 words)
- Engaging introduction
- Main content with examples
- Conclusion
- Best for: Company blogs, personal blogs

**Article** (800-2000 words)
- In-depth coverage
- Research-backed
- Professional tone
- Best for: Publications, thought leadership

**Social Media** (100-300 words)
- Short and catchy
- Engaging hooks
- Call to action
- Best for: LinkedIn, Twitter, Facebook

**Email** (200-500 words)
- Clear subject line suggestions
- Conversational tone
- Strong CTA
- Best for: Newsletters, campaigns

### Quality Indicators

The system shows:
- ✅ **Research completed** - Found relevant information
- ✅ **Draft completed** - First version written
- ✅ **Content approved** - Passed quality review

If you see:
- 🔄 **Revising** - Improving based on feedback
- ⚠️ **Max iterations** - Used best available version

---

## 🎨 Customization

### Tone Options

- **Professional**: Formal, business-appropriate
- **Casual**: Friendly, conversational
- **Technical**: Detailed, expert-level
- **Friendly**: Warm, approachable

### Word Count Guidelines

- **300 words**: Quick posts, social media
- **500 words**: Standard blog posts
- **800 words**: In-depth articles
- **1000+**: Comprehensive guides

### Research Depth

- **Quick** (30 sec): Basic facts, fast results
- **Standard** (60 sec): Thorough research, balanced
- **Deep** (90+ sec): Comprehensive, detailed

---

## 💰 Cost Tracking

After generating content:

```bash
📊 STATISTICS:
  Total tokens: 1,245
  Model: claude-sonnet-4
  Estimated cost: $0.52
```

**Cost Estimates:**
- 500-word article: $0.30-0.50
- 1000-word article: $0.50-0.80
- Quick social post: $0.10-0.20

---

## 🐛 Troubleshooting

### "API key not found"

**Solution:**
```bash
export ANTHROPIC_API_KEY='your-key-here'
# or
set ANTHROPIC_API_KEY=your-key-here  # Windows
```

Or re-run setup:
```bash
./setup.sh
```

### "Module not found"

**Solution:**
```bash
pip install anthropic
# or
pip install openai
# or
pip install google-generativeai
```

### "Permission denied"

**Mac/Linux:**
```bash
chmod +x setup.sh
chmod +x run.py
```

### Content Quality Issues

**If content is too generic:**
- Use "deep" research mode
- Provide more specific topic
- Add context in your prompt

**If content is too short:**
- Increase word count
- Choose "article" instead of "social_media"

**If content misses the point:**
- Be more specific in topic
- Add examples: "Write about X, focusing on Y and Z"

---

## 💡 Tips for Best Results

### 1. Be Specific

❌ Bad: "Write about marketing"  
✅ Good: "Write about email marketing strategies for small businesses"

### 2. Choose Right Type

- Blog post → informative, engaging
- Article → authoritative, in-depth
- Social → short, punchy
- Email → persuasive, action-oriented

### 3. Match Tone to Audience

- B2B content → Professional
- Consumer content → Casual/Friendly
- Developer content → Technical

### 4. Use Appropriate Length

- Don't request 2000 words on simple topics
- Don't request 200 words for complex topics

### 5. Save Good Results

```bash
python run.py
# When prompted: Save to file? → y
```

Keep a library of good outputs!

---

## 📞 Support

### Quick Help

1. Run diagnostic:
```bash
python config_check.py
```

2. Check logs (if enabled)
3. Restart system

### Getting Help

- **Documentation**: `./docs/TUTORIAL.md`
- **Examples**: `./docs/EXAMPLES.md`
- **Email**: support@example.com
- **FAQ**: `./docs/FAQ.md`

---

## 🎓 Next Steps

1. ✅ Complete setup
2. ✅ Run first test
3. ✅ Try different content types
4. ✅ Experiment with tones
5. ✅ Read TUTORIAL.md
6. ✅ Check EXAMPLES.md

---

**You're ready to create AI-powered content! 🚀**

For step-by-step tutorials, see `TUTORIAL.md`.
