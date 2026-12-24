# ContextCon Submission Checklist

Project: P.I. Challenge Memory
Public sample jobs only. No private family data.
Nothing may be committed, pushed, published, or submitted until Jerome gives exact approval.

## 1. Demo video

- [ ] Video is recorded and is under 5 minutes.
- [ ] Video follows `DEMO_SCRIPT.md`.
- [ ] Video shows Agent A result `NEEDS TEACHING`.
- [ ] Video shows Meko `memory_add` storing the decision trace.
- [ ] Video shows Meko `memory_search` reading the trace back.
- [ ] Video shows Agent B output `phone,mode` and result `PASS`.
- [ ] Video shows the `Time saved` field and the close.
- [ ] Video does not show any API key, `opencode.json`, `opencode.json.bak`, `.env`, email, calendar, or private files.
- [ ] Confirm the final video file name and duration: ______________________

## 2. Presentation

- [ ] `PRESENTATION.md` has 7 plain slides.
- [ ] Title is `P.I. Challenge Memory`.
- [ ] Slides cover the problem, the idea, Agent A, Meko storage, Agent B, proof, safety, and next steps.
- [ ] Presenter reads from `PRESENTATION.md` and keeps the talk clear and simple.

## 3. Live prototype

- [ ] `demo.py` runs with plain Python and no extra packages.
- [ ] `python3 demo.py` shows timed steps and the full decision trace.
- [ ] Agent A gets `NEEDS TEACHING because rule not known yet`.
- [ ] Agent B reads the lesson and returns `phone,mode` with `PASS`.
- [ ] `Time saved` is printed as one failed retry avoided and the measured Agent B pass time.
- [ ] Tests pass with `python3 test_demo.py` (12 tests, `OK`), or `python3 -m pytest test_demo.py` if pytest is installed.
- [ ] A dry run of `DEMO_SCRIPT.md` finishes under 5 minutes.

## 4. Public GitHub clean repo

- [ ] Folder contains only public demo files and docs needed for ContextCon.
- [ ] `.gitignore` covers `opencode.json`, `opencode.json.bak`, `.env`, and `__pycache__/`.
- [ ] No `.env`, API key, token, password, private family data, camera data, address, account number, or private code in tracked files or docs.
- [ ] No cache files, local editor settings, recordings, or personal files are added to git.
- [ ] Review `git status --short` before any commit.
- [ ] Do not commit, push, or create a remote until Jerome gives exact approval.
- [ ] After approval: commit only the intended public files, create the public GitHub repo, push, and verify the public page.

## 5. Setup instructions

- [ ] `README.md` explains the demo and setup in plain English.
- [ ] Python 3 is the only requirement for the local demo.
- [ ] Run instructions are included:

```bash
cd ~/pi-challenge-memory-demo
python3 demo.py
python3 test_demo.py
```

- [ ] Meko setup is explained: use OpenCode with Meko MCP tools in this folder, select datapack `pi-challenge-memory`, and use the prompts in `DEMO_SCRIPT.md`.
- [ ] Setup docs never ask anyone to paste, print, or commit an API key.
- [ ] A new person can read `README.md`, `PRESENTATION.md`, and `DEMO_SCRIPT.md` and understand how to run the demo.

## 6. Meko datapack

- [ ] Datapack name is exactly `pi-challenge-memory`.
- [ ] Datapack contains only public sample data.
- [ ] Decision trace memory is stored with `memory_add`.
- [ ] Search with `memory_search` returns the same memory ID and trace fields.
- [ ] Do not include private Meko data in the repo, slides, video, or submission.

## 7. No keys or private files

- [ ] `git check-ignore opencode.json opencode.json.bak .env` lists all three files.
- [ ] `git status --short` does not show `opencode.json`, `opencode.json.bak`, or `.env`.
- [ ] No API key is shown in Terminal, OpenCode, slides, video, logs, screenshots, or docs.
- [ ] Do not read either `opencode.json` or `opencode.json.bak` during the demo.
- [ ] No private family data is in the folder, Meko, slides, script, or video.

## 8. Jerome exact approval before push or submit

- [ ] Jerome reviews the files, repo status, presentation, and video.
- [ ] Jerome gives exact approval before commit, push, publish, or submit.
- [ ] Record Jerome's exact approval here: ______________________________
- [ ] Only after that approval: commit, push, publish the repo, and submit the ContextCon entry.

Do not treat "looks good" as approval. Wait for Jerome's exact words.
