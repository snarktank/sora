# Sora Video Generator - Agent Instructions

## Commands
- **Install dependencies**: `python3 -m pip install -r requirements.txt`
- **Run server**: `python3 server.py` (starts Flask on port 8000)
- **Open UI**: `open index.html` (or drag to browser)
- **No tests**: This is a simple prototype without tests

## Architecture
- **Backend**: Flask server (server.py) with 2 endpoints: `/generate` (POST), `/status/<job_id>` (GET)
- **Frontend**: Single HTML file (index.html) with vanilla JavaScript
- **API**: OpenAI Sora API via `openai` Python SDK
- **No database**: Stateless, relies on OpenAI job tracking

## Code Style
- **Python**: Simple Flask routes, use `jsonify()` for responses, try/except with 500 errors
- **Environment**: API key via `.env` file with `OPENAI_API_KEY` (note: no underscore between OPEN and AI)
- **Frontend**: Vanilla JS, polls status every 5s, displays status and video when ready
- **Error handling**: Return JSON errors with appropriate status codes
- **Secrets**: NEVER read or modify `.env` file - ask user to update it manually

## Important Notes
- The `.env` file path is hardcoded: `/Users/ryancarson/projects/sora/.env`
- Use `python3` (not `python`) and `pip3` (or `python3 -m pip`) on this macOS system
- Frontend must be opened as a file (file://) not served through Flask
