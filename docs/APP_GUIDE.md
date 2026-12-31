# App guide

How to add your next app. This works from the end of Sprint 4. Until then it describes the target.

## Steps

1. Write down the idea in three lines: what goes in, what the AI does, what the user gets.
2. Run the template: `uv run python -m core.new_app receipt_reader "Receipt Reader"`.
3. Edit `apps/receipt_reader/manifest.json`: description, icon, color, file types and services.
4. Write the logic in `backend.py`, using `ctx` for every shared service.
5. Build the screen in `ui/index.tsx`, following [UX.md](UX.md).
6. Add tests in `tests/`, using the fake services.
7. Start the development app. The tile appears on Home.
8. To use it in the installed app, rebuild the installer.

```
apps/receipt_reader/
├── manifest.json
├── backend.py
├── ui/index.tsx
└── tests/test_receipt_reader.py
```

## Checklist

- [ ] The folder name equals the manifest `id`
- [ ] It imports `core` only, never another app
- [ ] Slow work runs as a job and shows progress
- [ ] It behaves sensibly when LM Studio is off
- [ ] AI answers show their source
- [ ] It asks before changing user files

If you need to change `core` for one app, ask whether a second app would use that change. If not, keep it in the app.

## Prompt for Claude

> Read AGENTS.md and docs/APP_GUIDE.md. I want an app that [INPUT] → [AI WORK] → [RESULT]. First list which core services it needs and any gaps, then propose the screens. Don't write code until I approve.
