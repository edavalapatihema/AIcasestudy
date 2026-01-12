# Dockerfile for Support Chatbot CLI
FROM python:3.10-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

# Set working directory
WORKDIR /app

# Copy application files
COPY requirements.txt .
COPY *.py .
COPY *.sh .
COPY *.md .
COPY .env.example .env
COPY data/ ./data/

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create necessary directories
RUN mkdir -p data/kb_articles data/chroma_db data/models

# Expose Ollama port
EXPOSE 11434

# Start Ollama and run initialization
CMD ["bash", "-c", "ollama serve & sleep 5 && ollama pull llama3.2 && python cli.py init && python populate_sample_data.py && python cli.py ask --interactive"]
