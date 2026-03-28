# Privaro + LangChain Example

A runnable example showing how to use **Privaro** as a privacy layer before sending data from a LangChain workflow to OpenAI.

## What this demo shows

1. A user input containing PII is sent to Privaro
2. Privaro returns a sanitized version with tokens
3. LangChain sends the sanitized content to OpenAI
4. The model responds using placeholders
5. The final answer is optionally revealed through Privaro

## Files

- `app.py` — runnable example
- `.env.example` — environment variables
- `requirements.txt` — Python dependencies

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

## Run

```bash
python app.py
```

## Required env vars

```env
OPENAI_API_KEY=
PRIVARO_API_KEY=
PRIVARO_PIPELINE_ID=
PRIVARO_BASE_URL=https://privaro-proxy-production.up.railway.app
OPENAI_MODEL=gpt-4o-mini
```

## Architecture

```text
User Input -> Privaro Protect -> LangChain -> OpenAI -> Privaro Reveal
```

## Notes

- This example uses direct HTTP calls to Privaro so it works even if the exact SDK API evolves.
- You can replace the simple chain with an agent, retriever, or tool-calling flow.
