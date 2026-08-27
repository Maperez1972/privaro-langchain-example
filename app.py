import json
import os
import uuid
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PRIVARO_API_KEY = os.getenv("PRIVARO_API_KEY")
PRIVARO_PIPELINE_ID = os.getenv("PRIVARO_PIPELINE_ID")
PRIVARO_BASE_URL = os.getenv("PRIVARO_BASE_URL", "https://api.privaro.ai").rstrip("/")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

HEADERS = {"Content-Type": "application/json", "X-Privaro-Key": PRIVARO_API_KEY}


def privaro_post(path: str, payload: dict) -> dict:
    resp = requests.post(f"{PRIVARO_BASE_URL}{path}", headers=HEADERS, json=payload, timeout=60)
    data = resp.json()
    resp.raise_for_status()
    return data


def protect(prompt: str, conversation_id: str) -> dict:
    payload = {"prompt": prompt, "pipeline_id": PRIVARO_PIPELINE_ID, "conversation_id": conversation_id}
    return privaro_post("/v1/proxy/protect", payload)


def detokenize(text: str, conversation_id: str) -> dict:
    # NOTE: this is the "reveal tokens" endpoint. It is called
    # /v1/proxy/detokenize, NOT /v1/proxy/reveal -- an earlier version of
    # this example called a path that never existed, and silently
    # swallowed the resulting error as if it were expected. conversation_id
    # here MUST be the exact same one used in protect() above: Privaro's
    # tokens (e.g. [NM-0001]) are only unique within one conversation_id,
    # not globally, so detokenize needs to know which conversation's
    # token vault to look the values up in.
    payload = {"text": text, "pipeline_id": PRIVARO_PIPELINE_ID, "conversation_id": conversation_id}
    return privaro_post("/v1/proxy/detokenize", payload)


def extract_protected_prompt(data: dict) -> str:
    return data.get("protected_prompt") or data.get("content") or json.dumps(data, ensure_ascii=False)


def main():
    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0.2)

    # One UUID per logical interaction -- reused across protect() and
    # detokenize() below. A plain string like "langchain-demo-001" is
    # rejected by the API (conversation_id must be a real UUID).
    conversation_id = str(uuid.uuid4())

    raw_input = (
        "Hola, soy Juan Pérez, abogado de LegalCorp. "
        "Mi DNI es 12345678A y mi IBAN es ES7620770024003102575766. "
        "Necesito un borrador de respuesta sobre el contrato 45892."
    )

    print("\n1) Protecting input with Privaro...")
    protected = protect(raw_input, conversation_id)
    print(json.dumps(protected, indent=2, ensure_ascii=False))

    protected_prompt = extract_protected_prompt(protected)

    print("\n2) Sending sanitized input to LangChain/OpenAI...")
    messages = [
        SystemMessage(content="You are a helpful legal assistant. Work only with sanitized placeholders."),
        HumanMessage(content=protected_prompt),
    ]
    response = llm.invoke(messages)
    print("\nSanitized model output:")
    print(response.content)

    print("\n3) Detokenizing the model's response via Privaro...")
    revealed = detokenize(response.content, conversation_id)
    print(json.dumps(revealed, indent=2, ensure_ascii=False))
    print("\nFinal, human-readable output:")
    print(revealed.get("detokenized_text", response.content))


if __name__ == "__main__":
    main()
