#!/bin/bash
echo "🚀 Setting up OpenAI-Powered Resume Analyzer"
echo "=============================================="
echo ""
echo "Step 1: Install Python packages..."
pip3 install openai PyPDF2 python-docx

echo ""
echo "Step 2: Set your OpenAI API key..."
echo "Get your API key from: https://platform.openai.com/api-keys"
echo ""
read -p "Enter your OpenAI API key: " api_key

echo ""
echo "export OPENAI_API_KEY='$api_key'" >> ~/.zshrc
echo "export OPENAI_API_KEY='$api_key'" >> ~/.bashrc
export OPENAI_API_KEY="$api_key"

echo ""
echo "✅ Setup complete!"
echo ""
echo "Now run: python3 resume_analyzer_backend.py"