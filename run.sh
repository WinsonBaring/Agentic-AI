#!/bin/bash
# Activate virtual environment and run the script
source venv/bin/activate

# Check if OPENAI_API_KEY is set, if not try to load from .env
if [ -z "$OPENAI_API_KEY" ] && [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

python main.py
