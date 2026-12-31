# Decisions

What we chose and why. Add new entries at the bottom. If a decision changes, add a new entry and mark the old one "Replaced by".

| # | Decision | Why | Cost we accept |
|---|---|---|---|
| 1 | One shell with many apps | You want to try many local AI ideas | A shared core must stay stable |
| 2 | LM Studio, not Ollama | You already use it, and it makes comparing models easy | Its server must be running |
| 3 | Tauri, not Electron | Usually uses less memory, which the models need | Needs Rust and Windows build tools |
| 4 | Python backend | `faster-whisper` and the document tools are Python | Packaging is harder |
| 5 | SQLite as the source of truth, Chroma for vectors | Vectors can always be rebuilt | Two stores to keep in sync |
| 6 | Vector and keyword search together | Names and numbers are often missed by vectors alone | A little more code |
| 7 | Lecture Search first | It's the harder app, so it tests the core properly | Downloads Manager comes later |
| 8 | Apps are added by folder, by a developer | You asked for this instead of a form | The `.exe` must be rebuilt |
| 9 | Label first, move only after approval | A wrong move destroys trust | One extra click |
| 10 | Categories can be edited; the AI picks only from them | Prevents near-duplicates such as "Bills" and "Billing" | The AI can't suggest new ones yet |
| 11 | Home grid without a sidebar, System/Light/Dark themes | Chosen in the UI review | One click to change apps |

## To record in Sprint 1

- [ ] PC: RAM, GPU and video memory
- [ ] Chat model, its context length, and the Whisper model size
- [ ] Result of the packaging test
