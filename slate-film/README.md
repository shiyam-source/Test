# Slate: "The Job Description"

This is a hybrid mockumentary brand film of about 1:53, made from your "The Job Description" concept.

- `slate-the-job-description.mp4`: the full film (1080p, 24 fps, stereo).
- `cutdowns/`: three social cutdowns, each ending on a short "Hire Slate" tag:
  - the job description (about 15s)
  - "He doesn't drink coffee" (about 10s)
  - the 3:12 AM message (about 20s)
- `slate-test-cold-open-and-birth.mp4`: the first code-only test (18.5s).

## How it's made

| Part | Made with |
|---|---|
| Dana (CMO), Priya and Tom: the interview and party shots | Canva H3 Max AI video. The clips are in `ai/`. |
| Slate in every shot, the office desk scenes, the 47 tabs and the end card | Code: three.js fur-shell shader (`src/slate.js`, `src/desk.html`, `src/shotA.html`) |
| Job description, CV, team chat, the 3:12 AM message, graph, calendar, lock screen, quote | Code: HTML/CSS motion graphics (`src/shotB.html`, `src/ui.html`) |
| Subtitles, name captions and on-screen times | Code (`src/ov.html`), laid over the AI clips |
| Music and sound design | Procedural (`src/score2.py`). Dialogue comes from the AI clips. |

The blurred office backgrounds behind Slate's desk scenes (`src/plates/`) are cut from the empty parts of the AI interview clips. That's why Slate's office matches the live-action office.

The CEO and Maya beats are told through screens (team chat, calendar, lock screen, quote card). That's because Canva's monthly AI limit ran out after three clips; it resets January 1. To use live-action versions later:

1. Generate the clips in Canva.
2. Drop them into `ai/`.
3. Swap their rows in the `EDL` list at the top of `src/edit.py`.
4. Re-run the steps below.

## Rebuild

```bash
cd slate-film/src && npm install && python3 -m http.server 8765 &
```

```bash
cd slate-film/src && ./runq.sh coffee night hearts saturday tabs endcard && ./runui.sh
```

```bash
cd slate-film/src && node render.mjs shotA.html framesA 24 1920 1080 1.5
```

```bash
cd slate-film/src && ./finalize.sh
```

Rendering uses headless Chromium with software WebGL. The fur shots take about 5–9 seconds per frame.
