# LangSmith Demo

This project is a simple Python demo for LangSmith.

## Setup
1. Create a virtual environment:
   python -m venv venv

2. Activate it:
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

## Environment Variables
Create a .env file and add:

OPENAI_API_KEY=your_openai_key_here
LANGSMITH_API_KEY=your_langsmith_key_here
LANGSMITH_PROJECT=your_project_name
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGCHAIN_TRACING_V2=true

## Run
python app.py

python demo.py