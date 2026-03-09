#!/bin/bash
# Voice AI Evaluation Pipeline - Setup Script
# Run this script to set up the environment (Linux/Mac)

echo "============================================================"
echo "   Voice AI Evaluation Pipeline - Setup Script"
echo "============================================================"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "  Virtual environment already exists"
else
    python3 -m venv venv
    echo "  Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""

# Verify installation
echo "Verifying installation..."
python -c "import whisper; import torch; import jiwer; import sentence_transformers; print('  All packages installed successfully!')"
echo ""

echo "============================================================"
echo "   Setup Complete!"
echo "============================================================"
echo ""
echo "Next steps:"
echo "  1. Install Ollama from https://ollama.ai"
echo "  2. Run: ollama pull llama3"
echo "  3. Start Ollama: ollama serve"
echo "  4. Add audio files to data/audio/"
echo "  5. Update data/references.json"
echo "  6. Run: python main.py"
echo ""
echo "For more details, see README.md or QUICKSTART.md"
echo ""
