# AI Engineering Learning Repo

A personal learning repository documenting my hands-on practice with AI engineering fundamentals. The code here consists of small, standalone Python scripts and study notes written while exploring LLM APIs, embeddings, and local/hosted NLP models.

> **Note:** This is an early-stage learning repo, not a production project. Scripts are experimental, and some files contain commented-out code or rough edges as I test different ideas.

## What's Inside

### Scripts

- **[`chat_bot.py`](chat_bot.py)** — A terminal chatbot (`ChatBot`) built with the `openai` Python SDK pointed at Groq's OpenAI-compatible endpoint (`openai/gpt-oss-20b`). Experiments with:
  - Streaming responses chunk-by-chunk to the terminal
  - Maintaining conversation history in memory
  - Context management via message trimming (`trim_message`) and periodic LLM-based summarization (`summarize_messages`)
  - Token usage tracking (`input_tokens`, `output_tokens`, `total_tokens`) and a `report()` helper for basic cost estimation
  - Loading a Hugging Face tokenizer (`meta-llama/Llama-3.1-8B`) to explore token counting
- **[`embedding.py`](embedding.py)** — Semantic similarity demo using `sentence-transformers` (`all-MiniLM-L6-v2`) to encode sentences and find the closest match to a query via cosine similarity.
- **[`sentiment_analysis.py`](sentiment_analysis.py)** — Zero-shot sentiment classification (`positive`, `negative`, `neutral`) using Hugging Face `transformers.pipeline` with `typeform/distilbert-base-uncased-mnli` (also includes an unused few-shot message template from earlier prompt experimentation).

### Notes & Logs

- **[`PROGRESS.md`](PROGRESS.md)** — Dated progress log tracking Phase 1 milestones and environment setup.
- **[`APi.txt`](APi.txt)** & **[`context.txt`](context.txt)** — Short personal notes on API wrappers, model standardization, and token tracking.

## Tech Stack

Managed via `Pipfile` (Python `3.14`):

- `openai` — OpenAI Python SDK (used with Groq's OpenAI-compatible API)
- `dotenv` — Loading API keys from `.env`
- `transformers` & `torch` — Hugging Face pipelines and tokenizers
- `sentence-transformers` — Text embeddings and cosine similarity utilities
- `tiktoken` — Installed for tokenizer exploration

## Setup & Usage

1. **Install dependencies** using Pipenv:
   ```bash
   pipenv install
   ```

2. **Configure environment variables** by copying `.env.example` to `.env` and adding your Groq API key:
   ```bash
   cp .env.example .env
   ```
   ```env
   GROQ_API_KEY=your_actual_api_key
   ```

3. **Run any script** inside the Pipenv environment:
   ```bash
   pipenv run python chat_bot.py
   pipenv run python embedding.py
   pipenv run python sentiment_analysis.py
   ```
   *(Note: `chat_bot.py` loads `meta-llama/Llama-3.1-8B` via `AutoTokenizer`, which may require Hugging Face access/authentication depending on your environment.)*

## Current State & Limitations

- Standalone learning scripts only; no automated test suite or packaging setup.
- Some features in `chat_bot.py` (such as `bot.report()` and local tokenizer counting) are commented out while experimenting.
- `embedding.py` and `sentiment_analysis.py` use hardcoded sample inputs for quick testing.

## PDF question answering prototype

`rag.py` implements a local retrieval-augmented generation (RAG) workflow over `symptoms.pdf`:

1. Extracts page text with `pypdf`, retaining the source path and one-based page number as metadata.
2. Splits each page into overlapping text chunks with LangChain's recursive character splitter.
3. Embeds chunks with `sentence-transformers/all-MiniLM-L6-v2` and stores them in a persistent Chroma collection at `./chroma` using cosine distance.
4. Retrieves the three closest chunks for each terminal query and sends them as context to Groq's OpenAI-compatible API (`openai/gpt-oss-20b`). The prompt asks for source-grounded answers with source citations and a fixed response when the documents do not contain enough information.

Run it from the repository root:

```bash
pipenv install
pipenv run python rag.py
```

Set `GROQ_API_KEY` in a local `.env` file before asking questions. Enter `q` to quit. On the first run, the embedding model is downloaded and the PDF chunks are added to the persistent Chroma store. The store is local generated data and can be removed to rebuild the index. The script expects `symptoms.pdf` in the repository root.

`requirements.txt` also supports a pip install with `python -m pip install -r requirements.txt`. `.python-version` selects Python 3.14. `pyproject.toml` and `src/ai_engineering/` remain an initial `uv` package scaffold; its project dependency list and package entry point are not yet implemented.
