# Privaro + LangChain

![python](https://img.shields.io/badge/python-3.10+-blue)
![langchain](https://img.shields.io/badge/langchain-compatible-purple)
![license](https://img.shields.io/badge/license-MIT-green)

**Run LangChain with real data — without exposing PII to LLMs.**

---

## 🚀 What this is

This example shows how to integrate **Privaro** as a **privacy layer** in a LangChain pipeline.

👉 Before any data reaches the model, it is:

- detected (PII)
- tokenized
- controlled
- auditable

---

## 🧩 Architecture

```
User Input
   ↓
Privaro (detect + tokenize)
   ↓
LangChain
   ↓
OpenAI / Claude
   ↓
Privaro (optional reveal)
```

---

## 🔥 Why Privaro

### ❌ Without Privaro

- Raw personal data sent to LLMs
- No control over data exposure
- No audit trail

### ✅ With Privaro

- PII never reaches the model
- Data minimization by design
- Full traceability per interaction

---

## ⚡ Quickstart

```bash
git clone https://github.com/Maperez1972/privaro-langchain-example
cd privaro-langchain-example

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Run:

```bash
python app.py
```

---

## 🔍 Example

### Input

```
My name is John Doe and my IBAN is ES76...
```

### Protected

```
My name is [NM-0001] and my IBAN is [BK-0001]
```

---

## 🤖 Use with Agents

- LangChain Agents
- Tools
- RAG pipelines
- Multi-step workflows

---

## 🧠 Who is this for

- AI engineers building production pipelines
- Teams working with sensitive data
- Enterprises needing GDPR alignment

---

## 🔗 Related

- Proxy → https://github.com/Maperez1972/privaro-proxy
- JS SDK → https://github.com/Maperez1972/privaro-sdk-js
- Python SDK → https://github.com/Maperez1972/privaro-sdk-python

---

## 🧭 Final Thought

LangChain gives you orchestration.

Privaro gives you **control**.
