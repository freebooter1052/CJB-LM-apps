# UX

Screens, states, colors and wording.

The approved prototype is the reference for looks: `docs/design/prototype/`. It opens in the Claude design canvas "CJB LM Apps UI", not directly in a browser. If this document and the prototype disagree, ask.

## Frame

- Top bar: app name (returns Home), work queue button, Settings.
- Home is a grid of large app tiles with "Find an app". There is no sidebar. Each app opens full width.
- An "Add an app" note explains that a folder in `apps/` appears by itself. There is no form for creating apps.
- Themes: System (default), Light, Dark.

## Screens

**First launch:** connect LM Studio, choose models, choose folders, then choose whether to process existing files. The default is new files only.

**Downloads Manager:** search, category buttons with counts, Edit categories, file list, and details beside it. The Organize button shows a before-and-after list, then offers Undo.

**Edit categories:** add, rename, remove. "Other" always stays. Files from a removed category go to Other. Names must be unique.

**Lecture Search:** recording picker, player, Summary and Transcript tabs, and an Ask panel beside the player. Clicking a citation or a transcript line plays from that moment. The current line is highlighted.

**Work queue:** opens from the top bar. Shows progress, Pause or Resume, and Cancel.

## States every screen needs

| State | What the user sees |
|---|---|
| Empty | What will appear here and how to start |
| Working | Progress, and what already works meanwhile |
| LM Studio off | "LM Studio isn't running. New files will wait." Browsing and playback still work |
| Not found | "I couldn't find this in your recordings." |
| Unreadable file | "Couldn't read this file", the reason, and Retry |
| No speech | "No speech found", with no made-up summary |
| Missing file | "File missing", with saved text still readable |

## Theme colors

| Use | Light | Dark |
|---|---|---|
| Background | `#ffffff` | `#15161a` |
| Panel | `#f1f2f4` | `#1f2127` |
| Text | `#17181c` | `#f0f1f4` |
| Secondary text | `#555b66` | `#a9afbb` |
| Lines | `#d5d8de` | `#363a44` |
| Field borders | `#858b97` | `#767d8b` |
| Needs attention | `#9a3b00` | `#ffb07a` |
| Downloads accent | `#1f5fd6` | `#8db4ff` |
| Lectures accent | `#b4460f` | `#ffab7a` |

Headings use Space Grotesk 600 and text uses Inter. Bundle both fonts, because the app must work offline.

## Accessibility

- Everything works by keyboard, with visible focus.
- Click targets are at least 44 px high.
- Text contrast is at least 4.5:1 in both themes.
- Never use color alone to show a state.

## Wording

Use plain, short sentences. Name buttons by their result: "Move and rename", not "OK".
