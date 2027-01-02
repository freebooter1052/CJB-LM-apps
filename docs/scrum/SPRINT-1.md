# Sprint 1: Prove it works on your PC

**Goal:** We measure speed and quality with real files before building more, and we test the riskiest part of packaging early.

**Total:** 21 points. Status is kept in [BACKLOG.md](BACKLOG.md).

## Stories

### S1-1: Project setup (2 points)

As a developer, I want a working project so that every later story starts from the same base.

**Acceptance criteria**

- [x] `uv sync`, the test command and the lint command work on Windows
- [x] The folders from `AGENTS.md` exist, and `.gitignore` covers user data and private test files
- [x] The commands in `AGENTS.md` are correct

### S1-2: Connect to LM Studio (3 points)

As a user, I want the app to find my local models so that I know what it will use.

**Needs:** S1-1

**Acceptance criteria**

- [ ] Lists the models that LM Studio reports
- [ ] Chat returns JSON that matches a schema, and one invalid reply is retried
- [ ] Embeddings add the correct document or query prefix
- [ ] With the server off, the message explains how to start it
- [ ] Tests use a fake server

### S1-3: Transcribe one recording (3 points)

As a user, I want text with times from a recording so that I can find moments later.

**Needs:** S1-1

**Acceptance criteria**

- [ ] Accepts `.mp3`, `.mp4` and `.wav`
- [ ] Each segment has start and end times in seconds
- [ ] Silent audio returns no text
- [ ] Prints how long it took compared with the recording's length
- [ ] The Whisper model is downloaded once, with a message to the user

### S1-4: Try the whole idea in one script (5 points)

As the product owner, I want to see one recording go from file to cited answers so that I can judge the idea.

**Needs:** S1-2, S1-3

**Acceptance criteria**

- [ ] `experiments/phase0.py <recording>` prints the transcript, summary and answers to 5 questions
- [ ] Every answer shows `MM:SS` taken from a chunk, not written by the model
- [ ] A question without an answer returns "not found"
- [ ] It reports RAM, GPU, models used and the time of each stage

### S1-5: Measure answer quality (3 points)

As the product owner, I want a score so that I can compare models fairly.

**Needs:** S1-4

**Acceptance criteria**

- [ ] 10 questions with answers and 5 without, written before running
- [ ] The check prints a score, as described in `docs/TESTING.md`
- [ ] At least two chat models or settings are compared
- [ ] The chosen models are recorded in `docs/DECISIONS.md`

### S1-6: Test packaging early (5 points)

As a developer, I want to know now whether the backend can be packaged so that Sprint 3 has no surprise.

**Needs:** S1-2, S1-3

**Acceptance criteria**

- [ ] A small backend that loads Chroma, `faster-whisper` and PyMuPDF starts from a PyInstaller build
- [ ] It runs on a Windows PC or clean virtual machine without Python
- [ ] Closing it leaves no process running
- [ ] Its size, start time and fixes are recorded in `docs/DECISIONS.md`

## Demo

1. Run `experiments/phase0.py` on a 5 to 10 minute recording.
2. Play the recording at each cited time and check that it matches.
3. Ask a question the recording doesn't answer.
4. Start the packaged test backend.

## Continue to Sprint 2 only if

- At least 8 of 10 questions cite the right moment.
- You find the speed acceptable for your real recordings.
- The packaged backend starts, or we have a clear plan to fix it.
- If one fails: try another model, chunk size or packaging mode before starting Sprint 2.

## Retrospective

- Went well:
- Was hard:
- Change next time:
