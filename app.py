import json
import os
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PRIVARO_API_KEY = os.getenv("PRIVARO_API_KEY")
PRIVARO_PIPELINE_ID = os.getenv("PRIVARO_PIPELINE_ID")
PRIVARO_BASE_URL = os.getenv("PRIVARO_BASE_URL", "https://privaro-proxy-production.up.railway.app").rstrip("/")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

HEADERS = {"Content-Type": "application/json", "X-Privaro-Key": PRIVARO_API_KEY}

def privaro_post(path: str, payload: dict) -> dict:
    resp = requests.post(f"{PRIVARO_BASE_URL}{path}", headers=HEADERS, json=payload, timeout=60)
    data = resp.json()
    resp.raise_for_status()
    return data

def protect(prompt: str) -> dict:
    payload = {"prompt": prompt, "pipeline_id": PRIVARO_PIPELINE_ID, "conversation_id": "langchain-demo-001"}
    return privaro_post("/v1/proxy/protect", payload)

def reveal(content: str, conversation_id: str = "langchain-demo-001") -> dict:
    payload = {"conversation_id": conversation_id, "content": content}
    return privaro_post("/v1/proxy/reveal", payload)

def extract_protected_prompt(data: dict) -> str:
    return data.get("protected_prompt") or data.get("content") or json.dumps(data, ensure_ascii=False)

def main():
    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0.2)

    raw_input = (
        "Hola, soy Juan Pérez, abogado de LegalCorp. "
        "Mi DNI es 12345678A y mi IBAN es ES7620770024003102575766. "
        "Necesito un borrador de respuesta sobre el contrato 45892."
    )

    print("\\n1) Protecting input with Privaro...")
    protected = protect(raw_input)
    print(json.dumps(protected, indent=2, ensure_ascii=False))

    protected_prompt = extract_protected_prompt(protected)

    print("\\n2) Sending sanitized input to LangChain/OpenAI...")
    messages = [
        SystemMessage(content="You are a helpful legal assistant. Work only with sanitized placeholders."),
        HumanMessage(content=protected_prompt),
    ]
    response = llm.invoke(messages)
    print("\\nSanitized model output:")
    print(response.content)

    print("\\n3) Attempting reveal via Privaro...")
    try:
        revealed = reveal(response.content)
        print(json.dumps(revealed, indent=2, ensure_ascii=False))
    except Exception as e:
        print("Reveal endpoint not available or returned an error. This is OK for demo purposes.")
        print(str(e))

if __name__ == "__main__":
    main()
