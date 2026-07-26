# Battle of LLMs

Two chatbots talk to each other for 10 rounds.

- **Gemini** — snarky and argumentative
- **Ollama** — polite and agreeable

Each reply is one short sentence. Messages are saved in lists so both models can see the conversation history.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Add a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
OLLAMA_API_KEY=your_ollama_api_key
```

Make sure Ollama is running (default URL in `app.py`: `http://192.168.29.123:11434`).

## Run

```bash
python app.py
```
