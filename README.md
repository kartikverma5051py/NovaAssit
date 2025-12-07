# LangGraph Customer Support — Streamlit Demo

Files:
- streamlit_app.py       : Streamlit front-end (chat UI)
- langgraph_workflow.py  : Workflow graph builder and node implementations
- requirements.txt       : Python dependencies
- .env.example           : Example env file

## Setup

1. Create a venv and install dependencies:
   python -m venv .venv
   source .venv/bin/activate   # or .venv\Scripts\activate on Windows
   pip install -r requirements.txt

2. Add your OpenAI API key:
   - Copy `.env.example` to `.env` and set OPENAI_API_KEY, or
   - Enter your key in the Streamlit sidebar.

3. Run the app:
   streamlit run streamlit_app.py

## Notes & customization
- Adjust prompts in `langgraph_workflow.py` to better match your tone or company policy.
- Add ticketing / escalation hooks inside `escalate()` to open tickets in Zendesk/Intercom, etc.
- The app caches the compiled graph. If you change `langgraph_workflow.py`, restart Streamlit to rebuild.
# NovaAssit
