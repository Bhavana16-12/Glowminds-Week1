# Glowminds AI Internship — Week 1

This repository contains the practical exercises and learning notes completed during Week 1 of the Glowminds AI internship. The work progresses from LLM fundamentals and Gemini API usage to retrieval, agents, evaluation, and AI security.

## Learning roadmap

| Order | Topic | Practical implementation |
|---:|---|---|
| 1 | LLM basics and Gemini API integration | `exercises/gemini_test.py` |
| 2 | LLM temperature | `exercises/temperature_test.py` |
| 3 | Prompt engineering | `exercises/prompt_engineering.py` |
| 4 | Text embeddings | `exercises/embeddings_test.py` |
| 5 | Semantic similarity | `exercises/similarity_test.py` |
| 6 | Retrieval-Augmented Generation (RAG) | `exercises/rag_demo.py` |
| 7 | Structured JSON extraction | `exercises/json_extraction.py` |
| 8 | ReAct-style AI agent | `exercises/react_agent.py` |
| 9 | Model Context Protocol (MCP) | `exercises/mcp_demo.py` |
| 10 | Multi-agent workflow | `exercises/multi_agent.py` |
| 11 | AI evaluation | `exercises/evaluation_demo.py` |
| 12 | AI security testing | `exercises/ai_security.py` |

## Repository structure

- `docs/` — topic notes and experiment documentation.
- `exercises/` — 12 runnable Python practical scripts.
- `requirements.txt` — Python dependencies.
- `.env.example` — environment-variable template (no real credentials).
- `.gitignore` — excludes local environments, caches, and `.env`.

## Requirements

- Python 3.10 or newer.
- A Gemini API key for exercises that call Gemini.
- Internet access for Gemini API exercises.

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your own Gemini API key:

```dotenv
GEMINI_API_KEY=your_api_key_here
```

Keep the real `.env` file private. It is excluded by `.gitignore`. Never commit API keys.

## Run the practicals

Run a script from the repository root, for example:

```powershell
python .\exercises\gemini_test.py
python .\exercises\temperature_test.py
python .\exercises\prompt_engineering.py
python .\exercises\embeddings_test.py
python .\exercises\similarity_test.py
python .\exercises\rag_demo.py
python .\exercises\json_extraction.py
python .\exercises\react_agent.py
python .\exercises\mcp_demo.py
python .\exercises\multi_agent.py
python .\exercises\evaluation_demo.py
python .\exercises\ai_security.py
```

Gemini-powered scripts require a valid API key and may incur API usage. The RAG and ReAct demos request interactive input. The MCP demo starts a local stdio MCP server and is intended to be launched by an MCP-compatible client.

## Documentation

- [Temperature experiment](docs/temperature_experiment.md)
- [Prompt engineering](docs/prompt_engineering.md)
- [Text embeddings and semantic similarity](docs/embeddings_and_similarity.md)

## Notes on verification

The scripts and documentation represent the Week 1 practical work. Execution depends on the local Python environment, installed dependencies, a valid Gemini API key, and network availability. Run the relevant script to reproduce its output; do not treat a previous local run as a guarantee that an external API is currently available.

## Security

- Do not share or commit `.env`.
- Rotate the Gemini API key immediately if it is ever exposed.
- The AI security exercise is an educational input-validation demonstration, not a production security boundary.
