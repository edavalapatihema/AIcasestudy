# Support Chatbot - AI-Powered Knowledge Base Assistant
## 🚀 100% Local, No API Keys Required!

A fully self-contained CLI-based chatbot that helps support agents answer questions using knowledge base articles and **local open-source AI models**. Perfect for sharing with recruiters - no external dependencies or API costs!

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                     CLI Interface                        │
│              (Click + Rich for UI)                      │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
    ┌────▼────┐           ┌─────▼──────┐
    │   KB    │           │  Chatbot   │
    │ Manager │           │   Engine   │
    └────┬────┘           └─────┬──────┘
         │                      │
         │              ┌───────▼────────┐
         │              │ Vector Search  │
         │              │   (ChromaDB)   │
         │              └───────┬────────┘
         │                      │
         │      ┌───────────────┴────────────────┐
         │      │                                 │
         │  ┌───▼────────────┐      ┌───────────▼─────────┐
         └──► Ollama (Local  │      │ sentence-transformers│
            │ LLM: Llama/    │      │ (Local Embeddings)   │
            │ Mistral/Phi)   │      │                      │
            └────────────────┘      └──────────────────────┘

All models run locally on your machine!
No internet required after initial setup.
```

## ✨ Key Features

- **✅ 100% Local** - No API keys, no cloud services, no costs
- **✅ Privacy-First** - All data stays on your machine
- **✅ Recruiter-Ready** - Easy to demo and share
- **✅ Production-Quality** - Real RAG implementation
- **✅ Fast** - Optimized local models for quick responses

### Tech Stack
- **LLM**: Ollama (Llama 3.2, Mistral, Phi, etc.)
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Vector DB**: ChromaDB
- **CLI**: Click + Rich (beautiful terminal UI)

## 📋 Prerequisites

- **Python 3.8+**
- **Ollama** (free, local LLM runtime)
- **~4GB RAM** minimum
- **~5GB disk space** for models

## 🚀 Quick Start (5 Minutes)

### Step 1: Install Ollama

**macOS:**
```bash
brew install ollama
# OR download from https://ollama.ai
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download from https://ollama.ai/download

### Step 2: Start Ollama & Download Model

```bash
# Start Ollama server (in one terminal)
ollama serve

# In a new terminal, download a model (choose one):
ollama pull llama3.2        # Recommended: Fast & capable (2GB)
ollama pull mistral         # Alternative: Good performance (4GB)
ollama pull phi             # Lightweight: Fastest (1.5GB)
```

### Step 3: Setup Python Environment

```bash
cd /Users/raghavendhargarlapati/Documents/AIcasestudy

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Initialize the Application

```bash
# Initialize (downloads embedding model ~90MB)
python cli.py init

# Add sample KB articles (5 example articles)
python populate_sample_data.py
```

### Step 5: Start Chatting!

```bash
# Ask a question
python cli.py ask "How do I reset my password?"

# Interactive mode (recommended for demo)
python cli.py ask --interactive
```

## 📝 KB Article Metadata Fields

The system supports comprehensive metadata for KB articles:

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| `article_id` | String | Auto-generated unique ID (KB-XXXXXXXX) | ✓ |
| `title` | String | Article title | ✓ |
| `content` | String | Full article content (Markdown supported) | ✓ |
| `category` | String | Category (Technical, Billing, Account, etc.) | ✓ |
| `subcategory` | String | Subcategory for finer organization | |
| `tags` | List[String] | Searchable tags | |
| `author` | String | Article author | |
| `product` | String | Related product name | |
| `priority` | String | low, medium, high, critical | |
| `status` | String | active, draft, archived | Auto |
| `version` | String | Article version number | Auto |
| `created_at` | DateTime | Creation timestamp | Auto |
| `updated_at` | DateTime | Last update timestamp | Auto |
| `related_ticket_ids` | List[String] | Related support ticket IDs | |
| `views` | Integer | View count | Auto |
| `helpful_count` | Integer | Helpful rating count | Auto |

## 🔧 CLI Commands

### KB Management

```bash
# Add new article (interactive)
python cli.py kb add

# Add article with all fields
python cli.py kb add \
  --title "Password Reset Guide" \
  --content "To reset your password..." \
  --category "Account" \
  --tags "password,security,account" \
  --author "Support Team" \
  --priority "high"

# List all articles
python cli.py kb list

# Filter by category
python cli.py kb list --category Technical

# View specific article
python cli.py kb view KB-00000001

# Delete (archive) article
python cli.py kb delete KB-00000001

# Reindex all articles for search
python cli.py kb reindex
```

### Chatbot Commands

```bash
# Ask a single question
python cli.py ask "How do I reset my password?"

# Filter by category
python cli.py ask "payment issue" --category Billing

# Interactive chat mode (best for demos!)
python cli.py ask --interactive

# Search KB directly
python cli.py search "password reset" --limit 10
```

## 🔍 How It Works

### 1. **KB Article Ingestion**
```
Article → Split into chunks (1000 chars) → Embed with sentence-transformers 
→ Store in ChromaDB with metadata
```

### 2. **Question Answering (RAG Pipeline)**
```
User Question → Embed → ChromaDB similarity search → Retrieve top 5 articles
→ Build context → Send to Ollama → Generate answer with sources
```

### 3. **Vector Search**
- **Embedding Model**: all-MiniLM-L6-v2 (384 dimensions)
- **Vector DB**: ChromaDB with HNSW index
- **Similarity**: Cosine similarity
- **Search Time**: <100ms for 1000+ articles

## 📊 Demo Example

```bash
$ python cli.py ask --interactive

╭─────────────────────────────────────╮
│ Interactive Support Chat            │
│ Type 'exit' or 'quit' to end       │
╰─────────────────────────────────────╯

You: I forgot my password, how do I reset it?