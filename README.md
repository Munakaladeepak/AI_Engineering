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

## RAG prototype and current setup

- `rag.py` is an initial PDF ingestion experiment. It extracts text from each page with `pypdf` and wraps each page in a LangChain `Document` with the source path and one-based page number in its metadata.
- Running `python rag.py` currently reads `symptoms.pdf` from the repository root and prints the first page document. The script does not yet chunk, embed, index, retrieve, or generate answers.
- `requirements.txt` lists the packages for the current experiments, including ChromaDB and LangChain text splitters for planned retrieval work. `Pipfile` and `Pipfile.lock` were also updated with `langchain` and `pypdf`.
- `.python-version` selects Python 3.14. `pyproject.toml` and `src/ai_engineering/` are the initial `uv` package scaffold; the package entry point is still a placeholder and its project dependency list is not yet populated.
- To install the listed experiment dependencies with pip, run `python -m pip install -r requirements.txt`. The PDF used by `rag.py` must be present at the expected path.
