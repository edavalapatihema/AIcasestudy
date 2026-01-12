#!/bin/bash

# Support Chatbot - Automated Setup Script
# This script sets up everything you need to run the chatbot

set -e  # Exit on error

echo "==============================================="
echo "  Support Chatbot - Automated Setup"
echo "  100% Local, No API Keys Required!"
echo "==============================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $python_version found"
echo ""

# Check if Ollama is installed
echo "Checking Ollama installation..."
if command -v ollama &> /dev/null; then
    echo "✓ Ollama is installed"
else
    echo "${YELLOW}⚠ Ollama not found${NC}"
    echo ""
    echo "Please install Ollama:"
    echo "  macOS:   brew install ollama"
    echo "  Linux:   curl -fsSL https://ollama.ai/install.sh | sh"
    echo "  Windows: https://ollama.ai/download"
    echo ""
    exit 1
fi
echo ""

# Create virtual environment
echo "Creating Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install Python dependencies
echo "Installing Python dependencies..."
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Check if Ollama is running
echo "Checking Ollama service..."
if curl -s http://localhost:11434/api/version > /dev/null 2>&1; then
    echo "✓ Ollama service is running"
else
    echo "${YELLOW}⚠ Ollama service not running${NC}"
    echo ""
    echo "Starting Ollama in background..."
    nohup ollama serve > /dev/null 2>&1 &
    sleep 3
    if curl -s http://localhost:11434/api/version > /dev/null 2>&1; then
        echo "✓ Ollama service started"
    else
        echo "${RED}✗ Could not start Ollama${NC}"
        echo "Please run 'ollama serve' in a separate terminal"
    fi
fi
echo ""

# Check for recommended model
echo "Checking for LLM model..."
if ollama list | grep -q "llama3.2"; then
    echo "✓ llama3.2 model found"
elif ollama list | grep -q "mistral"; then
    echo "✓ mistral model found"
else
    echo "${YELLOW}⚠ No recommended model found${NC}"
    echo ""
    echo "Downloading llama3.2 model (~2GB)..."
    echo "This may take a few minutes..."
    ollama pull llama3.2
    echo "✓ Model downloaded"
fi
echo ""

# Initialize the application
echo "Initializing application..."
python cli.py init
echo ""

# Populate sample data
echo "Loading sample KB articles..."
python populate_sample_data.py
echo ""

# Final instructions
echo ""
echo "${GREEN}==============================================="
echo "  ✓ Setup Complete!"
echo "===============================================${NC}"
echo ""
echo "You can now use the chatbot:"
echo ""
echo "  ${GREEN}python cli.py ask --interactive${NC}   # Interactive chat"
echo "  ${GREEN}python cli.py ask 'your question'${NC}  # Single question"
echo "  ${GREEN}python cli.py kb list${NC}              # List KB articles"
echo "  ${GREEN}python cli.py search 'query'${NC}       # Search KB"
echo ""
echo "Example questions to try:"
echo "  - How do I reset my password?"
echo "  - I'm having payment issues"
echo "  - My mobile app won't start"
echo ""
echo "To deactivate virtualenv later:"
echo "  ${GREEN}deactivate${NC}"
echo ""
