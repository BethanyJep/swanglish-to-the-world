# Microsoft Foundry Setup Guide

This guide walks you through setting up the Swanglish Agent with Microsoft Foundry (Azure Machine Learning).

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Azure OpenAI Setup](#azure-openai-setup)
3. [Azure ML Workspace Setup](#azure-ml-workspace-setup)
4. [Fine-tuning with Microsoft Foundry](#fine-tuning-with-microsoft-foundry)
5. [Deployment](#deployment)
6. [Troubleshooting](#troubleshooting)

## Prerequisites

- Azure subscription (free tier available at https://azure.microsoft.com/free/)
- Python 3.8 or higher installed locally
- Azure CLI installed (optional but recommended)
- Basic understanding of REST APIs

## Azure OpenAI Setup

### Step 1: Create Azure OpenAI Resource

1. Go to the [Azure Portal](https://portal.azure.com)
2. Click "Create a resource"
3. Search for "Azure OpenAI"
4. Click "Create"
5. Fill in the details:
   - **Subscription**: Your Azure subscription
   - **Resource Group**: Create new or use existing
   - **Region**: Choose a region that supports Azure OpenAI (e.g., East US, West Europe)
   - **Name**: Choose a unique name (e.g., `swanglish-openai`)
   - **Pricing Tier**: Standard S0

6. Click "Review + Create" then "Create"

### Step 2: Deploy a Model

1. Navigate to your Azure OpenAI resource
2. Go to "Model deployments" or use Azure OpenAI Studio
3. Click "Create new deployment"
4. Select a model:
   - **GPT-4**: Best quality, higher cost (recommended for production)
   - **GPT-3.5-turbo**: Good quality, lower cost (good for development)
5. Give it a deployment name (e.g., `swanglish-model`)
6. Click "Create"

### Step 3: Get Your Credentials

1. In your Azure OpenAI resource, go to "Keys and Endpoint"
2. Copy:
   - **Endpoint**: Something like `https://your-resource.openai.azure.com/`
   - **Key**: One of the two keys shown
3. Note your deployment name from Step 2

### Step 4: Configure Your Application

Update your `.env` file:

```bash
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your_copied_key_here
AZURE_OPENAI_DEPLOYMENT_NAME=swanglish-model
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## Azure ML Workspace Setup

### Step 1: Create Azure ML Workspace

1. In Azure Portal, click "Create a resource"
2. Search for "Machine Learning"
3. Click "Create"
4. Fill in:
   - **Subscription**: Your Azure subscription
   - **Resource Group**: Same as OpenAI resource (recommended)
   - **Workspace name**: `swanglish-ml-workspace`
   - **Region**: Same region as your OpenAI resource
   - **Storage account**: Create new (default)
   - **Key vault**: Create new (default)
   - **Application insights**: Create new (default)

5. Click "Review + Create" then "Create"

### Step 2: Get Workspace Details

After creation, note:
- Subscription ID
- Resource Group name
- Workspace name

Update your `.env` file:

```bash
AZURE_SUBSCRIPTION_ID=your-subscription-id
AZURE_RESOURCE_GROUP=your-resource-group
AZURE_WORKSPACE_NAME=swanglish-ml-workspace
```

## Fine-tuning with Microsoft Foundry

### Step 1: Prepare Training Data

Run the fine-tuning script:

```bash
python finetune.py
```

This creates `data/training_data.jsonl` with sample conversations.

### Step 2: Upload Data to Azure ML

1. Go to Azure ML Studio (https://ml.azure.com)
2. Select your workspace
3. Navigate to "Data" in the left menu
4. Click "Create"
5. Choose "From local files"
6. Upload `data/training_data.jsonl`
7. Name it `swanglish-training-data`

### Step 3: Create Fine-tuning Job

#### Using Azure OpenAI Studio (Recommended)

1. Go to [Azure OpenAI Studio](https://oai.azure.com)
2. Navigate to "Fine-tuning" in the left menu
3. Click "Create new deployment"
4. Select base model (e.g., GPT-3.5-turbo)
5. Upload your training file
6. Configure parameters:
   - **Training epochs**: 3-5 (start with 3)
   - **Batch size**: 1-4
   - **Learning rate multiplier**: Auto or 0.1
7. Start the fine-tuning job

#### Using Azure CLI (Alternative)

```bash
# Login to Azure
az login

# Create fine-tuning job
az openai fine-tune create \
  --model gpt-35-turbo \
  --training-file <file-id> \
  --resource-name swanglish-openai \
  --resource-group your-resource-group
```

### Step 4: Monitor Fine-tuning

1. Fine-tuning typically takes 20-60 minutes
2. Monitor progress in Azure OpenAI Studio
3. Check metrics: training loss, validation loss
4. Wait for "Succeeded" status

### Step 5: Deploy Fine-tuned Model

1. Once fine-tuning completes, go to "Deployments"
2. Click "Create new deployment"
3. Select your fine-tuned model
4. Give it a deployment name (e.g., `swanglish-finetuned`)
5. Deploy

Update your `.env`:
```bash
AZURE_OPENAI_DEPLOYMENT_NAME=swanglish-finetuned
```

## Deployment

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run CLI interface
python agent.py

# Run API server
python api.py
```

### Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "api.py"]
```

Build and run:

```bash
docker build -t swanglish-agent .
docker run -p 8000:8000 --env-file .env swanglish-agent
```

### Azure Container Apps (Production)

1. Build and push Docker image:
```bash
az acr build --registry <your-registry> --image swanglish-agent:latest .
```

2. Deploy to Container Apps:
```bash
az containerapp create \
  --name swanglish-agent \
  --resource-group your-resource-group \
  --image <your-registry>.azurecr.io/swanglish-agent:latest \
  --environment-variables \
    AZURE_OPENAI_ENDPOINT=<endpoint> \
    AZURE_OPENAI_API_KEY=<key> \
    AZURE_OPENAI_DEPLOYMENT_NAME=<deployment>
```

### Azure App Service (Alternative)

1. Create App Service:
```bash
az webapp up \
  --name swanglish-agent-app \
  --runtime "PYTHON:3.9" \
  --sku B1
```

2. Configure environment variables in Azure Portal

## Troubleshooting

### Common Issues

#### 1. Authentication Error

**Error**: `Authentication failed` or `Invalid API key`

**Solution**:
- Verify your API key is correct in `.env`
- Check endpoint URL format
- Ensure the key hasn't expired

#### 2. Model Not Found

**Error**: `The API deployment for this resource does not exist`

**Solution**:
- Verify deployment name matches in `.env`
- Check deployment is active in Azure Portal
- Wait a few minutes if just created

#### 3. Rate Limiting

**Error**: `Rate limit exceeded`

**Solution**:
- Reduce request frequency
- Upgrade to higher tier
- Implement exponential backoff

#### 4. Fine-tuning Failed

**Error**: Fine-tuning job failed

**Solution**:
- Check training data format with `finetune.py`
- Ensure JSONL format is correct
- Verify sufficient training examples (minimum 10)
- Check Azure OpenAI service limits

#### 5. Import Errors

**Error**: `ModuleNotFoundError`

**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

### Getting Help

- Azure OpenAI Documentation: https://learn.microsoft.com/azure/ai-services/openai/
- Azure ML Documentation: https://learn.microsoft.com/azure/machine-learning/
- GitHub Issues: https://github.com/BethanyJep/swanglish-to-the-world/issues

## Cost Considerations

### Azure OpenAI Pricing (as of 2024)

- **GPT-4**: ~$0.03-0.06 per 1K tokens
- **GPT-3.5-turbo**: ~$0.0015-0.002 per 1K tokens
- **Fine-tuning**: Additional costs for training and hosting

### Tips to Reduce Costs

1. Use GPT-3.5-turbo for development
2. Set appropriate `max_tokens` limits
3. Implement caching for common queries
4. Use fine-tuned models efficiently
5. Monitor usage in Azure Portal

## Next Steps

1. ✅ Set up Azure resources
2. ✅ Test basic conversation
3. ⬜ Add more training examples
4. ⬜ Fine-tune model
5. ⬜ Deploy to production
6. ⬜ Monitor and improve

---

For more information, see the main [README.md](README.md).
