#!/bin/bash
echo "🚀 Starting Log Analyzer Web Application..."
echo "📁 Working directory: $(pwd)"
echo "🌐 Server will be available at: http://localhost:5001"
echo ""
echo "To stop the server, press Ctrl+C"
echo ""

# Activate virtual environment and start Flask app
source venv/bin/activate
python app.py
