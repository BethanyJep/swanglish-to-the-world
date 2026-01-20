# Swanglish to the World 🌍

A conversational AI agent powered by Microsoft Foundry that helps you communicate fluently in both Swahili (Kiswahili) and English. The agent can understand prompts in either language, respond naturally, translate between languages, and even handle mixed-language conversations (Swanglish).

## Features

- 🗣️ **Bilingual Conversation**: Chat naturally in English, Swahili, or both
- 🔄 **Translation**: Translate between English and Swahili with cultural context
- 💬 **Conversational Memory**: Maintains context across the conversation
- 🎯 **Microsoft Foundry Integration**: Built on Azure OpenAI and Microsoft Foundry
- 🚀 **REST API**: Easy integration via FastAPI web service
- 📚 **Fine-tuning Support**: Utilities to prepare and manage fine-tuning datasets

## Architecture

The project is built on Microsoft Foundry (Azure Machine Learning) and consists of:

- **Agent Core** (`agent.py`): Main conversational agent using Azure OpenAI
- **Fine-tuning Tools** (`finetune.py`): Dataset preparation and management
- **REST API** (`api.py`): FastAPI service for web integration
- **Configuration**: YAML-based configuration and environment variables

## Prerequisites

- Python 3.8 or higher
- Azure subscription with access to:
  - Azure OpenAI Service
  - Azure Machine Learning (Microsoft Foundry)
- Azure credentials configured

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/BethanyJep/swanglish-to-the-world.git
   cd swanglish-to-the-world
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your Azure credentials
   ```

4. **Required environment variables in `.env`:**
   ```
   # Azure OpenAI Configuration
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name_here
   AZURE_OPENAI_API_VERSION=2024-02-15-preview

   # Azure ML Configuration (for fine-tuning)
   AZURE_SUBSCRIPTION_ID=your_subscription_id_here
   AZURE_RESOURCE_GROUP=your_resource_group_here
   AZURE_WORKSPACE_NAME=your_workspace_name_here
   ```

## Usage

### Command Line Interface

Run the interactive chat interface:

```bash
python agent.py
```

Example conversation:
```
You: Habari yako?
Agent: Nzuri sana! Habari yako? Ninaweza kukusaidia vipi leo?

You: Can you translate "I love programming" to Swahili?
Agent: The translation is: "Ninapenda kuandika programu" or "Ninapenda programu"

You: Asante sana!
Agent: Karibu sana! (You're very welcome!) Feel free to ask anything else.
```

### REST API

Start the FastAPI server:

```bash
python api.py
```

Or using uvicorn directly:
```bash
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000` with interactive documentation at `http://localhost:8000/docs`.

#### API Endpoints

- **POST /chat**: Send a message to the agent
  ```bash
  curl -X POST "http://localhost:8000/chat" \
    -H "Content-Type: application/json" \
    -d '{"message": "Habari yako?"}'
  ```

- **GET /history**: Get conversation history
  ```bash
  curl "http://localhost:8000/history"
  ```

- **POST /clear**: Clear conversation history
  ```bash
  curl -X POST "http://localhost:8000/clear"
  ```

- **GET /health**: Health check
  ```bash
  curl "http://localhost:8000/health"
  ```

### Fine-tuning

Prepare training data for fine-tuning:

```bash
python finetune.py
```

This will:
1. Generate sample training data
2. Save it in JSONL format
3. Validate the data format

To add your own training data, create conversations in this format:

```json
{
  "messages": [
    {"role": "system", "content": "You are a helpful multilingual assistant..."},
    {"role": "user", "content": "Habari yako?"},
    {"role": "assistant", "content": "Nzuri sana! Ninaweza kukusaidia vipi?"}
  ]
}
```

## Configuration

Edit `config.yaml` to customize:

- System prompts
- Model parameters (temperature, max_tokens, etc.)
- Conversation settings
- Supported languages

Example configuration:
```yaml
model:
  temperature: 0.7
  max_tokens: 800
  top_p: 0.95

conversation:
  max_history: 10
  context_window: 4096
```

## Microsoft Foundry Setup

### Setting up Azure OpenAI

1. Create an Azure OpenAI resource in the Azure Portal
2. Deploy a model (e.g., GPT-4 or GPT-3.5-turbo)
3. Get your endpoint and API key
4. Update your `.env` file

### Setting up Fine-tuning (Optional)

1. Create an Azure Machine Learning workspace
2. Navigate to the Microsoft Foundry portal
3. Upload your training data
4. Create a fine-tuning job
5. Deploy the fine-tuned model
6. Update your deployment name in `.env`

## Example Use Cases

### 1. Language Learning
```
You: How do I say "good morning" in Swahili?
Agent: In Swahili, "good morning" is "Habari za asubuhi"...
```

### 2. Translation
```
You: Translate "The weather is nice today" to Swahili
Agent: "Hali ya hewa ni nzuri leo"
```

### 3. Mixed Language (Swanglish)
```
You: Niko confused, unaweza kunisaidia?
Agent: Of course! (Bila shaka!) What do you need help with?
```

### 4. Cultural Context
```
You: What's the difference between "asante" and "ahsante"?
Agent: Both mean "thank you"... [detailed explanation]
```

## Project Structure

```
swanglish-to-the-world/
├── agent.py              # Main agent implementation
├── api.py                # FastAPI REST API
├── finetune.py          # Fine-tuning utilities
├── config.yaml          # Configuration file
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore rules
├── README.md           # This file
└── data/               # Training data (created on first run)
    └── training_data.jsonl
```

## Development

### Adding New Features

1. Modify `agent.py` for core functionality
2. Update `config.yaml` for new settings
3. Extend `api.py` for new endpoints
4. Add training examples in `finetune.py`

### Testing

Test the agent programmatically:

```python
from agent import SwanglishAgent

agent = SwanglishAgent()
response = agent.chat("Habari yako?")
print(response)
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

See LICENSE file for details.

## Support

For issues and questions:
- Open an issue on GitHub
- Check Azure OpenAI documentation
- Review Microsoft Foundry documentation

## Acknowledgments

- Built on Azure OpenAI and Microsoft Foundry
- Supports Swahili language and culture
- Inspired by multilingual communication needs

---

**Karibu! Welcome!** 🌍 Let's communicate across languages together!
