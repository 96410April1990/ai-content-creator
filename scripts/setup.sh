#!/bin/bash

# AI Content Creator Setup Script
# This script sets up the development environment for the AI Content Creator

set -e

echo "🚀 Setting up AI Content Creator..."

# Check if Python 3.8+ is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python $PYTHON_VERSION detected"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p data
mkdir -p models
mkdir -p logs
mkdir -p config

# Copy environment file
if [ ! -f ".env" ]; then
    echo "⚙️ Creating environment configuration..."
    cp .env.example .env
    echo "📝 Please edit .env file with your API keys and configuration"
else
    echo "✅ .env file already exists"
fi

# Download required NLTK data
echo "📥 Downloading NLTK data..."
python3 -c "
import nltk
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('vader_lexicon', quiet=True)
print('NLTK data downloaded successfully')
"

# Download spaCy model
echo "🔤 Downloading spaCy language model..."
python3 -m spacy download en_core_web_sm

echo ""
echo "✨ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Edit .env file with your API keys and configuration"
echo "3. Run the application: python -m src.main"
echo ""
echo "🔧 Configuration required:"
echo "   - OpenAI API key"
echo "   - Website URL"
echo "   - Social media API credentials (optional for MVP)"
echo ""
echo "📖 See README.md for detailed setup instructions"