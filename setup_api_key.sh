#!/bin/bash
# Helper script to set up OPENAI_API_KEY

echo "Setting up OPENAI_API_KEY for ResumeCrewAI"
echo "=========================================="
echo ""

# Check if .env exists and has the key
if [ -f .env ] && grep -q "OPENAI_API_KEY=" .env && ! grep -q "your_openai_api_key_here" .env; then
    echo "✓ .env file already has OPENAI_API_KEY configured"
    exit 0
fi

# Check if it's in environment
if [ -n "$OPENAI_API_KEY" ]; then
    echo "Found OPENAI_API_KEY in your environment!"
    read -p "Do you want to save it to .env file? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        if [ -f .env ]; then
            # Update existing .env
            if grep -q "OPENAI_API_KEY=" .env; then
                sed -i '' "s/OPENAI_API_KEY=.*/OPENAI_API_KEY=$OPENAI_API_KEY/" .env
            else
                echo "OPENAI_API_KEY=$OPENAI_API_KEY" >> .env
            fi
        else
            # Create new .env
            echo "OPENAI_API_KEY=$OPENAI_API_KEY" > .env
        fi
        echo "✓ Saved OPENAI_API_KEY to .env file"
        exit 0
    fi
fi

# Prompt for API key
echo "Please enter your OpenAI API key:"
echo "(You can get it from https://platform.openai.com/api-keys)"
echo ""
read -p "OPENAI_API_KEY: " api_key

if [ -z "$api_key" ]; then
    echo "Error: No API key provided"
    exit 1
fi

# Save to .env
if [ -f .env ]; then
    if grep -q "OPENAI_API_KEY=" .env; then
        sed -i '' "s/OPENAI_API_KEY=.*/OPENAI_API_KEY=$api_key/" .env
    else
        echo "OPENAI_API_KEY=$api_key" >> .env
    fi
else
    echo "OPENAI_API_KEY=$api_key" > .env
fi

echo "✓ API key saved to .env file"
echo ""
echo "You can now run: ./run.sh"

