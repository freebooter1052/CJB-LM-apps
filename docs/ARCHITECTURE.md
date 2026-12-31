# Architecture

Services, pipelines, database and API. The visual version is in `docs/design/architecture.html`.

```
Shell (Tauri + React)
        | localhost API + token
Backend (FastAPI)
  apps/   lecture_search | downloads_manager | next app
            | uses only
  core/   llm embed transcribe extract search jobs watcher storage settings
        |                         |
  LM Studio :1234/v1        SQLite + Chroma + notes folder
```

## Core services

| Service | Responsibility | Important detail |
|---|---|---|
| `llm` | Chat and structured JSON | OpenAI-compatible client pointed at LM Studio. Ask for a JSON schema, then validate the reply anyway |
| `embed` | Text to vectors | Adds `search_document: ` or `search_query: ` for `nomic-embed-text` |
| `transcribe` | Audio or video to timed segments | `faster-whisper` with `vad_filter=True`. It decodes media through PyAV, so a separate ffmpeg is not needed |
| `extract` | Documents to text with page numbers | PyMuPDF, python-docx, openpyxl. OCR is optional |
| `search` | Index, delete and find chunks | Combines vector and keyword results |
| `jobs` | Queue, progress, pause, resume, cancel | One heavy job at a time |
| `watcher` | Notices new, changed, moved and deleted files | Waits until a file is complete |
| `storage` | Database access and migrations | The only code that opens SQLite |
| `settings` | Models, folders, theme | Saved in the database |

Keep each service behind a small interface. Tests replace `llm`, `embed` and `transcribe` with fakes.

## What an app looks like

`manifest.json`:

```json
{
  "id": "lecture_search",
  "name": "Lecture Search",
  "description": "Transcribes, summarizes and answers",
  "icon": "waveform",
  "color": "orange",
  "file_types": [".mp3", ".mp4", ".wav"],
  "services": ["watcher", "transcribe", "llm", "search"]
}
```

`backend.py`:

```python
class LectureSearch(App):
    async def on_file(self, file: FileRef, ctx: Context) -> None: ...
    def routes(self) -> APIRouter: ...
    def status(self) -> str: ...   # short text on the Home tile
```

`ctx` gives the app its services, limited to its own data. The folder name must equal `id`.

### Finding apps

- The backend scans `apps/*/manifest.json` and loads each `backend.py`. A broken app is reported on Home and doesn't stop the others.
- The shell finds screens with Vite's `import.meta.glob` on `apps/*/ui/index.tsx`.
- In a packaged build, a build step lists every app so PyInstaller includes it.

## Lecture pipeline

1. **Watch.** The file size is unchanged for 5 seconds and the file can be opened.
2. **Hash.** Skip content already processed. If only the path changed, update the path.
3. **Transcribe.** Save each segment as it arrives, so a restart continues from the last saved time.
4. **Summarize.** Split long transcripts into sections, summarize each, then combine.
5. **Save note.** Write one block per recording in `YYYY-MM-DD.md`, between markers, so a retry replaces it instead of adding it twice.
6. **Index.** Group segments into chunks of about 30 to 60 seconds with a small overlap. Save start and end times.

## Downloads pipeline

1. **Watch.** Ignore `.crdownload`, `.part` and `.tmp`.
2. **Rules first.** Installers and archives get a category without the LLM.
3. **Extract text.** For images, version 1 uses the file name and OCR if available.
4. **Label.** The LLM returns a category from the user's list, tags, a summary, a suggested name and confidence.
5. **Check.** Unknown category or low confidence means "Needs review". A model's own confidence is unreliable, so adjust the limit using the test files.
6. **Index.** Nothing is moved until the user clicks Organize.

## Answering a question

1. Embed the question and get the best 20 results from vectors and 20 from keywords.
2. Combine the two lists by rank (reciprocal rank fusion) and keep the best 5 to 8.
3. If nothing is relevant enough, reply "not found" without calling the LLM.
4. Send numbered chunks. Ask for JSON: `{"found": true, "answer": "...", "chunks": [2, 5]}`.
5. Drop chunk numbers we didn't send. If none remain, reply "not found".
6. Code adds the file and page or start time.

## Job rules

- States: `waiting`, `running`, `paused`, `done`, `failed`, `cancelled`.
- A question from the user goes ahead of the next background job.
- On startup, `running` jobs return to `waiting`.
- If LM Studio is off, its jobs wait. Transcription can continue.
- Retry a failed job twice, then show the reason and a Retry button.

## Database

SQLite in WAL mode with foreign keys on. The first migration:

```sql
CREATE TABLE settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE files (
  id INTEGER PRIMARY KEY, app_id TEXT NOT NULL, path TEXT NOT NULL,
  sha256 TEXT NOT NULL, size INTEGER NOT NULL, modified_at TEXT NOT NULL,
  missing INTEGER NOT NULL DEFAULT 0, UNIQUE (app_id, path)
);
CREATE INDEX files_hash ON files (app_id, sha256);
CREATE TABLE jobs (
  id INTEGER PRIMARY KEY, app_id TEXT NOT NULL,
  file_id INTEGER REFERENCES files (id) ON DELETE CASCADE,
  stage TEXT NOT NULL, state TEXT NOT NULL, progress REAL NOT NULL DEFAULT 0,
  attempts INTEGER NOT NULL DEFAULT 0, error TEXT, created_at TEXT NOT NULL
);
CREATE TABLE chunks (
  id INTEGER PRIMARY KEY, app_id TEXT NOT NULL,
  file_id INTEGER NOT NULL REFERENCES files (id) ON DELETE CASCADE,
  text TEXT NOT NULL, page INTEGER, start_time REAL, end_time REAL,
  embed_model TEXT NOT NULL
);
CREATE VIRTUAL TABLE chunks_fts USING fts5 (text, content='chunks', content_rowid='id');
CREATE TABLE segments (
  id INTEGER PRIMARY KEY, file_id INTEGER NOT NULL REFERENCES files (id) ON DELETE CASCADE,
  start_time REAL NOT NULL, end_time REAL NOT NULL, text TEXT NOT NULL
);
CREATE TABLE summaries (
  file_id INTEGER PRIMARY KEY REFERENCES files (id) ON DELETE CASCADE,
  body TEXT NOT NULL, model TEXT NOT NULL
);
CREATE TABLE categories (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE COLLATE NOCASE);
CREATE TABLE labels (
  file_id INTEGER PRIMARY KEY REFERENCES files (id) ON DELETE CASCADE,
  category_id INTEGER NOT NULL REFERENCES categories (id),
  tags TEXT NOT NULL, summary TEXT NOT NULL, suggested_name TEXT NOT NULL,
  confidence REAL NOT NULL, needs_review INTEGER NOT NULL, corrected INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE moves (
  id INTEGER PRIMARY KEY, batch_id TEXT NOT NULL, file_id INTEGER NOT NULL REFERENCES files (id),
  from_path TEXT NOT NULL, to_path TEXT NOT NULL, state TEXT NOT NULL, created_at TEXT NOT NULL
);
```

- `chunks_fts` doesn't update by itself. Add triggers, or update it in the same transaction as `chunks`.
- Chroma has one collection per app and embedding model, with cosine distance. Its IDs are `chunks.id`. Turn its telemetry off.
- SQLite is the source of truth. Chroma can always be rebuilt from `chunks`.

## API

All routes need the token. Send it as `Authorization: Bearer <token>`.

| Route | Purpose |
|---|---|
| `GET /api/health` | Backend, LM Studio and model status |
| `GET /api/apps` | Manifests and tile status |
| `GET /api/jobs`, `POST /api/jobs/{id}/{pause,resume,cancel,retry}` | Queue |
| `GET /api/events` | Live progress (server-sent events, read with `fetch`) |
| `GET/PUT /api/settings` | Settings |
| `POST /api/media-ticket`, `GET /api/media/{ticket}` | Short-lived media link, because a player can't send the token header. Must support range requests so seeking works |
| `/api/apps/{app_id}/...` | Routes owned by each app |

## Security

- Listen on `127.0.0.1` only, on a free port. The shell creates a new random token at each start.
- Allow requests only from the shell's own origins.
- Clients send file IDs, never paths.
- Clean suggested names: remove `\ / : * ? " < > |`, reserved Windows names, trailing dots and spaces. Check that the target stays inside the chosen folder. Never overwrite a file; add ` (2)`.
- Log file IDs and errors, not document text.

## Packaging

- PyInstaller makes the backend, and Tauri starts it as a sidecar.
- Use PyInstaller's folder mode or an explicit shutdown call. In one-file mode, ending the parent process can leave the real backend running.
- The backend also exits by itself when the shell is gone.
- User data goes in `%LOCALAPPDATA%\CJB LM Apps`, never beside the `.exe`.
- AI models are not included in the installer.
