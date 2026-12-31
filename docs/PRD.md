# Product requirements

Scope, product rules and targets.

## Vision

One desktop app where you can try many local AI ideas without rebuilding the basics each time. Everything runs on your own PC.

## Who it is for

- **You as the user:** a student with messy downloads and long recordings.
- **You as the developer:** adding a new local AI experiment should mean writing only what is new about it.

## What version 1 includes

| Area | Included |
|---|---|
| Shell | Home grid of apps, search for an app, settings, first launch, work queue, System/Light/Dark themes |
| Lecture Search | Folder watching, transcription with timestamps, summary, daily note, questions with `MM:SS` citations |
| Downloads Manager | Folder watching, category, tags, summary, search by meaning, editable categories, review, organize with undo |
| Developer | Apps found from their folder, shared services, an app template |

## Not in version 1

- Recording audio inside the app. It processes recordings you already have.
- Adding apps to an already installed `.exe` without rebuilding it.
- Cloud sync, accounts, mobile, macOS or Linux.
- Telling speakers apart, live transcription, one search across all apps.
- Asking questions about documents in Downloads. Version 1 finds them; answering comes later.

## Product rules

1. Ask before changing files, and always offer undo.
2. Show the source of every AI answer.
3. Say "not found" instead of guessing.
4. Show progress for anything longer than a few seconds.
5. Let the user correct the AI in one step.
6. Work without the internet after models are downloaded.

## How we know it works

| Measure | Target |
|---|---|
| Lecture questions citing the right moment | At least 8 of 10 |
| Questions with no answer in the recordings | At least 4 of 5 reply "not found" |
| Files given the right category | At least 24 of 30 sample files |
| Files lost or changed without approval | 0 |
| Installed app runs on a PC without Python | Yes |

"Right moment" means the correct recording, within 30 seconds of the expected time. These targets are our starting guess; review them after Sprint 1.

## Main risks

| Risk | How we reduce it |
|---|---|
| Your PC is too slow | Measure in Sprint 1 before building further |
| Python backend is hard to package | Try a small packaged backend in Sprint 1, not at the end |
| Small model gives weak answers | Compare models with the same test questions |
| Whisper and the LLM fill the memory | One heavy job at a time |
| Scope grows with every new idea | New ideas go to the backlog, not the current sprint |

## Still to decide

Your RAM, GPU and exact chat model. Record them in [DECISIONS.md](DECISIONS.md) during Sprint 1.
