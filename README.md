# RAG Chatbot Project

Lightweight Retrieval-Augmented Generation (RAG) chatbot prototype.

## Contents
- `app.py`, `main.py` — entry points
- `data_loader.py`, `vector_store.py`, `embeddings.py` — data & embeddings
- `rag_pipeline.py` — orchestrates retrieval + generation
- `templates/` — HTML templates

## Prerequisites
- Python 3.10+ recommended
- Create a virtual environment and activate it

## Setup
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # PowerShell
pip install -r requirements.txt
```

Create a `.env` file for any API keys (e.g. OpenAI) and keep it out of git.

## Run
Start the app (replace `main.py` with the correct entrypoint if needed):
```bash
python main.py
```

## Git / GitHub
Repository already has a `.gitignore`. To add a remote and push:
```bash
git remote add origin git@github.com:USERNAME/REPO_NAME.git
git push -u origin main
```

## Notes
- `uploads/` is excluded from git by `.gitignore` — do not commit large user data.
- Update `config.py` with your credentials or use environment variables.
