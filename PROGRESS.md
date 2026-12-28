# Phase 1 - Project Progress

## Purpose and evidence

This log records the progress visible in the Phase-1 files as of 2026-12-08. The repository had no normal commit history and contained no dated activity log, so the earlier milestones below are reconstructed from the project files, not assigned invented dates. Future updates should be added as dated entries under the daily log.

## Reconstructed milestones

### Environment setup

- Created a Pipenv environment for Python 3.14, as declared in `Pipfile` and `Pipfile.lock`.
- Declared the `openai` and `dotenv` packages and generated a lock file for their resolved dependencies.
- Added a local `.env` setting named `GROQ_API_KEY` for the model provider credential. Its value is intentionally not recorded or committed.
- Configured local VS Code Code Runner/Pipenv settings. The settings point to a machine-specific virtual environment and are excluded from version control.

### Initial API and design notes

- Wrote notes about API wrappers and model interface standardization.
- Recorded an intention to use the OpenAI client wrapper and LangChain. The current bot uses the OpenAI-compatible client; LangChain is not currently used.

### Chatbot prototype

- Added `chat_bot.py`, which loads environment variables and creates an OpenAI client configured for Groq's OpenAI-compatible API endpoint.
- Implemented a terminal chat loop using the `openai/gpt-oss-20b` model.
- Kept user and assistant messages in an in-memory list so each request in the running process includes the preceding conversation.
- Added `q` as the terminal-loop exit command.

## Current state and safety notes

- The repository snapshot includes the chatbot source, Pipenv manifest and lock file, API/design notes, and local editor configuration.
- No test suite, test results, deployment configuration, or earlier project commits were present in the inspected snapshot.
- A provider credential had been saved in plaintext in the local environment file and API notes. The notes have been sanitized; `.env` is ignored and must remain local. Rotate/revoke that credential with its provider because it was stored in plaintext. Do not put credential values in this log or commit them.
- `.env.example` documents the required variable name using a placeholder only.

## Daily progress log

### 2026-12-08 - Initial repository documentation

- Inspected the available Phase-1 source, dependency files, editor settings, and Git state.
- Reconstructed the milestones above from the existing artifacts; prior dates and unrecorded actions could not be verified.
- Added this progress log and a safe environment-variable example.
- Added ignore rules for local credentials, machine-specific editor settings, and Python cache files; removed the credential from the API notes.
- Prepared the initial repository snapshot for publication without including local secrets.

### 2026-12-09 - Streaming and token tracking groundwork

- Updated `ChatBot` to initialize the Groq-compatible OpenAI client and keep conversation state and token-usage counters on the instance.
- Changed the completion request to stream response chunks and print their text as they arrive; added `tiktoken` and `transformers` to the Phase-1 dependencies and lock file for tokenizer exploration.
- Removed a hard-coded Hugging Face token and stopped printing the Groq API key. If the exposed Hugging Face token was real, revoke it with Hugging Face.
- Validation: reviewed the source and dependency diffs; did not run the chatbot or tests.
- Follow-up: the stream currently does not return or append the completed assistant reply, so multi-turn history is incomplete; token counters are initialized but not yet updated, and the tokenizer imports/counting remain unused/commented out.

### Daily entry template

For each future update, append a dated heading and record the work completed, files/features changed, validation performed and its result, and any follow-up items. Never include secret values.

```text
### YYYY-MM-DD - Short summary

- Completed:
- Changed:
- Validation:
- Next:
```

### 2026-12-24 - Embedding search and PDF ingestion setup

- Updated `embedding.py` to use `sentence-transformers` semantic search and return the top two matches for a query.
- Added the first PDF ingestion prototype in `rag.py`. It extracts text page by page with `pypdf` and stores the source path and one-based page number in LangChain document metadata.
- Added `langchain` and `pypdf` to the Pipenv manifest and refreshed `Pipfile.lock`. Added `requirements.txt` for the broader experiment dependencies, `.python-version` for Python 3.14, and an initial `uv` project scaffold under `pyproject.toml` and `src/ai_engineering/`.
- Updated the README with the current RAG behavior, setup details, and scaffold limitations.
- Validation: reviewed the changed source, manifests, and documentation. Could not run the PDF script because `pypdf` is not installed in the current environment; no tests were run.
- Follow-up: implement text chunking, embeddings, vector storage, and retrieval. Reconcile dependency lists and complete the package entry point before treating the scaffold as installable.

### 2026-12-28 - Tool-using agent and prompt template prototypes

- Added `agent.py`, a terminal agent prototype using Groq's `openai/gpt-oss-20b` model with LangChain's agent API, a sample weather tool, and Tavily search.
- Added `prompt_template.py`, a small `PromptTemplate` example that formats a customer-service response with a user name and brand name.
- Added `langchain-groq`, `langchain-tavily`, and `tavily` to the Pipenv manifest and refreshed `Pipfile.lock`.
- Validation: reviewed the source and dependency changes. Did not run the interactive agent or tests; both prototypes need provider credentials, and the weather tool currently returns fixed sample data.
- Follow-up: replace the sample weather result with a real data source if needed, and add configuration and usage notes for the agent prototypes.
