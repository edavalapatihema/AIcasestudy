# 🎯 Quick Installation Guide for Recruiters

This chatbot runs **100% locally** with no API keys or cloud dependencies!

## One-Line Setup (Recommended)

```bash
cd /Users/raghavendhargarlapati/Documents/AIcasestudy && ./setup.sh
```

This automated script will:
- ✓ Check Python installation
- ✓ Install Ollama (if needed)
- ✓ Create virtual environment
- ✓ Install all dependencies
- ✓ Download AI models
- ✓ Load sample KB articles

## Manual Setup (Alternative)

### 1. Install Ollama

```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh
```

### 2. Start Ollama & Download Model

```bash
# Terminal 1: Start Ollama server
ollama serve

# Terminal 2: Download model (choose one)
ollama pull llama3.2    # Recommended (2GB)
ollama pull mistral     # Alternative (4GB)
ollama pull phi         # Lightweight (1.5GB)
```

### 3. Install Python Dependencies

```bash
cd /Users/raghavendhargarlapati/Documents/AIcasestudy

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 4. Initialize Application

```bash
# Initialize (downloads embedding model ~90MB)
python cli.py init

# Load sample KB articles
python populate_sample_data.py
```

## Test the Chatbot

```bash
# Interactive mode (best for demo)
python cli.py ask --interactive

# Single question mode
python cli.py ask "How do I reset my password?"
```

## Example Demo Session

```
You: How do I reset my password?
Assistant: To reset your password, follow these steps:
1. Navigate to the login page
2. Click 'Forgot Password'
3. Enter your registered email
4. Check your email for reset link
5. Create a new strong password

Sources (confidence: high):
  • How to Reset Your Password (KB-00000001) - 95.2%

You: What if I don't receive the email?
Assistant: If you don't receive the password reset email:
- Check your spam/junk folder
- Verify the email address is correct
- Wait 10 minutes before requesting again
- Contact support if still not received

Sources (confidence: high):
  • How to Reset Your Password (KB-00000001) - 92.8%
```

## System Requirements

- **OS**: macOS, Linux, or Windows
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: ~5GB for models
- **Internet**: Only for initial setup

## Troubleshooting

### "Ollama not found"
```bash
# Install Ollama first
brew install ollama  # macOS
# OR visit https://ollama.ai
```

### "Model not found"
```bash
# Download the model
ollama pull llama3.2
```

### "Connection refused"
```bash
# Start Ollama server
ollama serve
```

### "Import error: sentence-transformers"
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

## Project Structure

```
AIcasestudy/
├── cli.py                 # Main CLI interface
├── config.py              # Configuration  
├── kb_manager.py          # KB article management
├── vector_search.py       # Semantic search engine
├── chatbot.py             # RAG chatbot logic
├── populate_sample_data.py # Sample articles
├── setup.sh               # Automated setup script
├── requirements.txt       # Python dependencies
├── README.md              # Full documentation
└── data/                  # Auto-created
    ├── kb_articles/       # KB storage (JSON)
    ├── chroma_db/         # Vector database
    └── models/            # Cached AI models
```

## Features to Demo

1. **KB Article Management**
   ```bash
   python cli.py kb add
   python cli.py kb list
   python cli.py kb view KB-00000001
   ```

2. **Semantic Search**
   ```bash
   python cli.py search "password issues"
   python cli.py search "billing" --category Billing
   ```

3. **Interactive Chat** (Best Feature!)
   ```bash
   python cli.py ask --interactive
   ```

4. **Single Questions**
   ```bash
   python cli.py ask "How do I contact support?"
   ```

## Why This is Impressive

✅ **Real RAG Implementation** - Not just string matching
✅ **Vector Embeddings** - Semantic similarity search
✅ **Local LLM** - Privacy-first, no API costs
✅ **Production Quality** - Modular, extensible architecture
✅ **Complete CLI** - Professional terminal UI
✅ **Metadata Rich** - Comprehensive KB article tracking

## Next Steps for Production

- Add historical ticket ingestion
- Connect to ticketing systems (Zendesk, Jira)
- Build web UI (Flask/FastAPI)
- Add analytics dashboard
- Multi-language support
- Fine-tune models on company data

---

**Total Setup Time**: ~5-10 minutes  
**No API Keys Required**: ✓  
**No Cloud Services**: ✓  
**Fully Open Source**: ✓
