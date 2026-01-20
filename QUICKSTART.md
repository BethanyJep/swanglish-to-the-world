# Quick Start Guide

Get up and running with the Swanglish Agent in 5 minutes!

## 🚀 Quick Start

### 1. Prerequisites Check

```bash
# Check Python version (needs 3.8+)
python --version

# Check if pip is installed
pip --version
```

### 2. Clone and Install

```bash
# Clone the repository
git clone https://github.com/BethanyJep/swanglish-to-the-world.git
cd swanglish-to-the-world

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Azure Credentials

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your Azure credentials
# Use your favorite editor (nano, vim, vscode, etc.)
nano .env
```

Required values in `.env`:
```bash
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name_here
```

> **Don't have Azure OpenAI yet?** See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup instructions.

### 4. Test Your Setup

```bash
# Run the test suite
python test_agent.py
```

Expected output:
```
Ran 10 tests in X.XXXs
OK
```

### 5. Start Chatting!

#### Option A: Command Line Interface

```bash
python agent.py
```

Try these commands:
```
You: Habari yako?
Agent: Nzuri sana! Habari yako? Ninaweza kukusaidia vipi leo?

You: Translate "hello world" to Swahili
Agent: "Hello world" in Swahili is "Habari dunia" or "Hujambo dunia"

You: What does "Asante sana" mean?
Agent: "Asante sana" means "Thank you very much" in English...
```

#### Option B: Web API

```bash
# Start the API server
python api.py
```

Then visit:
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

Test with curl:
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Habari yako?"}'
```

## 📚 Common Use Cases

### 1. Language Learning

```python
from agent import SwanglishAgent

agent = SwanglishAgent()

# Learn Swahili phrases
response = agent.chat("How do you say 'good morning' in Swahili?")
print(response)

# Practice conversation
response = agent.chat("Habari yako?")
print(response)
```

### 2. Translation

```python
# English to Swahili
response = agent.chat("Translate 'I love learning languages' to Swahili")
print(response)

# Swahili to English
response = agent.chat("What does 'Ninapenda kusoma' mean?")
print(response)
```

### 3. Web Integration

```javascript
// Example: JavaScript/React frontend
async function chat(message) {
  const response = await fetch('http://localhost:8000/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message })
  });
  
  const data = await response.json();
  return data.response;
}

// Usage
const reply = await chat("Habari yako?");
console.log(reply);
```

## 🎯 Pro Tips

### Tip 1: Adjust Model Behavior

Edit `config.yaml` to customize:

```yaml
model:
  temperature: 0.7  # Lower = more focused, Higher = more creative
  max_tokens: 800   # Response length limit
```

### Tip 2: Conversation Memory

The agent remembers context within a session:

```python
agent = SwanglishAgent()

agent.chat("I'm planning a trip to Tanzania")
# Context is remembered...
agent.chat("What Swahili phrases should I learn?")
# Agent knows you're going to Tanzania!

# Clear history when starting new topic
agent.clear_history()
```

### Tip 3: API Integration

For production, configure CORS in `api.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Tip 4: Error Handling

Always handle potential errors:

```python
from agent import SwanglishAgent

try:
    agent = SwanglishAgent()
    response = agent.chat("Habari?")
    print(response)
except Exception as e:
    print(f"Error: {e}")
    print("Check your .env configuration")
```

## 🔧 Troubleshooting

### Issue: Import Errors

```bash
ModuleNotFoundError: No module named 'X'
```

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Authentication Failed

```bash
Error: Authentication failed
```

**Solution:**
1. Check `.env` file exists
2. Verify API key is correct
3. Ensure endpoint URL is correct
4. Check deployment name matches

### Issue: Slow Responses

**Possible causes:**
- Network latency to Azure
- Model processing time (GPT-4 is slower than GPT-3.5)
- High token usage

**Solutions:**
- Use GPT-3.5-turbo for faster responses
- Reduce `max_tokens` in config
- Check Azure region latency

## 📖 Next Steps

1. **Try Examples**: Run `python examples.py` for more usage examples
2. **Read Full Docs**: Check [README.md](README.md) for complete documentation
3. **Setup Azure**: Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) for Microsoft Foundry setup
4. **Fine-tune Model**: Use `finetune.py` to create custom training data
5. **Deploy**: See deployment options in [SETUP_GUIDE.md](SETUP_GUIDE.md)

## 🤝 Getting Help

- **Issues**: Open an issue on GitHub
- **Azure OpenAI**: https://learn.microsoft.com/azure/ai-services/openai/
- **Microsoft Foundry**: https://learn.microsoft.com/azure/machine-learning/

## ✨ Example Session

Here's what a typical conversation looks like:

```
$ python agent.py
============================================================
Swanglish Multilingual Agent
Communicate freely in English and Swahili!
============================================================

You: Habari yako?

Agent: Nzuri sana! Habari yako? Ninaweza kukusaidia vipi leo?
(Very good! How are you? How can I help you today?)

You: I'm learning Swahili. Can you help me?

Agent: Of course! I'd be happy to help you learn Swahili. 
What would you like to learn about? Greetings, common phrases,
or something specific?

You: Teach me how to introduce myself

Agent: Great! Here's how to introduce yourself in Swahili:

- "Jina langu ni [name]" = My name is [name]
- "Ninakuja [place]" = I come from [place]
- "Ninaishi [city]" = I live in [city]
- "Ninapenda [hobby]" = I like [hobby]

Example: "Jina langu ni John. Ninakuja Amerika. Ninapenda kucheza mpira."
(My name is John. I come from America. I like playing soccer.)

Would you like to practice?

You: Jina langu ni Sarah. Ninakuja Kenya.

Agent: Vizuri sana! (Very good!) You said "My name is Sarah. 
I come from Kenya." Your Swahili is great! Keep practicing!

You: Asante sana!

Agent: Karibu sana! (You're very welcome!) Feel free to keep
practicing or ask any questions about Swahili.

You: quit
Kwaheri! Goodbye!
```

---

**Karibu! Welcome!** 🌍 Happy learning and communicating!
