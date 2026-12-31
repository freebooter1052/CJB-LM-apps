# CLAUDE.md

@AGENTS.md

## How to work with me

- I approve designs before code. For any story of 5 points or more, show a short plan and wait for my OK.
- Build in small steps I can run. Don't start the next story without asking.
- Explain choices in plain language, with your recommendation first.
- When something needs my PC (LM Studio, GPU, Windows builds, real files), give me the exact command to run and tell me what result to expect. Don't claim it works until I report back.

## Session routine

1. Read `docs/scrum/BACKLOG.md` to see the current sprint and story.
2. Read that story in its sprint file, then the linked sections of the reference documents.
3. Plan, build, test, then update the backlog.
4. End with: what works now, how I can try it, and what is not verified.

## Reference documents

Read these when the work touches them, not all at once:

- `docs/PRD.md`: scope and product rules
- `docs/ARCHITECTURE.md`: services, contracts, database, API
- `docs/UX.md`: screens, states, themes, wording
- `docs/APP_GUIDE.md`: adding an app
- `docs/TESTING.md`: tests and answer-quality checks
- `docs/DECISIONS.md`: past decisions. Add an entry when we make a new one; don't reverse one without asking.

## Easy mistakes in this project

- We use **LM Studio**, not Ollama. Its server is at `http://localhost:1234/v1` by default.
- `nomic-embed-text` needs a prefix: `search_document: ` when indexing and `search_query: ` when searching.
- `faster-whisper` returns segments lazily. Transcription happens while you loop over them, so save progress inside the loop.
- A transcript can be longer than the model's context. Summarize in sections, then combine.
- New apps are found automatically in development. A packaged `.exe` must be rebuilt to include them.
