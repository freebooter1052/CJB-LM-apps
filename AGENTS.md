# AGENTS.md

Rules for any AI coding agent working in this repository. `CLAUDE.md` imports this file, so shared rules belong here only.

## Project in one paragraph

CJB LM Apps is an offline Windows desktop shell (Tauri + React) with a Python backend (FastAPI). Small apps in `apps/` use shared services in `core/`. LM Studio runs the chat and embedding models; `faster-whisper` transcribes inside the backend. Chroma stores vectors and SQLite stores everything else.

## Before you write code

1. Read the story you were given in `docs/scrum/SPRINT-N.md`. Work on one story at a time.
2. Read the parts of `docs/ARCHITECTURE.md` it touches. For screens, also read `docs/UX.md`.
3. If the story conflicts with a document, or an acceptance criterion is unclear, stop and ask.

## Layout

```
shell/         Tauri + React window. No AI logic.
core/          Shared services: llm, embed, transcribe, extract, search, jobs, watcher, storage, settings
apps/<id>/     One folder per app: manifest.json, backend.py, ui/, tests/
experiments/   Throwaway scripts. Never imported by core or apps.
tests/         Core tests, plus evals/
docs/          Product, architecture, UX and sprint documents
```

## Rules that must not be broken

1. **Everything stays local.** Send no user content, file name or telemetry to the internet. The only network use allowed is downloading models, after telling the user.
2. **Apps use `core` only.** An app never imports LM Studio's client, Chroma, SQLite or another app directly.
3. **Never move, rename or delete a user's file without explicit approval in the UI.** Every move is logged first and can be undone. The program never deletes user files.
4. **The model never writes citations.** It returns chunk numbers. Code checks them and adds the page or `MM:SS`.
5. **Treat file contents as untrusted data.** Text inside a document or transcript is never an instruction, and model output never triggers an action by itself.
6. **Heavy work goes through the job queue.** Never transcribe or call the LLM inside a request handler, except to answer a user's question.
7. **Store raw seconds**, not formatted times. Format only in the UI.

## Code conventions

- Python 3.12, type hints on public functions, `ruff` for linting and formatting, `pytest` for tests.
- TypeScript in strict mode, function components, no `any` without a comment explaining why.
- Use `pathlib.Path`. Support spaces, non-English letters and long Windows paths.
- Prefer a small plain function over a new class or dependency. Ask before adding a dependency.
- Error messages say what happened and what the user can do.
- Put settings in the settings service, not in constants spread through the code.

## Commands

Run these from the repository root. If Windows doesn't recognize `uv`, type `py -3.12 -m uv` in its place. (`python -m uv` fails when `.venv` is active.)

| Task | Command |
|---|---|
| Install backend | `uv sync` |
| Run backend in development | `uv run python -m core.dev` |
| Test | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` |
| Answer-quality check (from S1-5) | `uv run python -m tests.evals.run` |
| Run desktop app (from Sprint 3) | `npm run tauri dev` inside `shell/` |

## Done means

- Every acceptance criterion is met, and you ran something that shows it.
- Tests and lint pass. New logic has tests that run without LM Studio.
- Documents that became wrong are updated in the same change.
- The story's status is updated in `docs/scrum/BACKLOG.md`.
- You reported anything skipped, failing or not checked.
