Scribe Analyst (actuals): markdown structure extraction and OpenAI QA over provided context.

Quickstart: python3 -m venv .venv && source .venv/bin/activate && pip install -U pip && pip install -e .[all]
Run the API: uvicorn scribe_analyst.service:app --reload
Run CLI: scribeanalyst run --help
Create a .env based on .env.example before first run.
