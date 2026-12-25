# State

STATUS: WAITING
PHASE: 1
LAST_UPDATE_SENT: none
REPO: (fill in)
LIVE: (none yet)

STATUS is READY (another phase can run now), WAITING (today's phase is finished, or I'm blocked) or DONE.

## Phases
One a day, so there is real work to commit on all five days. If a phase finishes early, spend the time making its gate stricter.

- [ ] **1. Fri 25 Dec, before midnight.** RULES: Stages. SPEC: Stack.
  Gate: `python sarvam_check.py` passes; public repo pushed today; README says what this is in three lines. Update form at stage Started.
- [ ] **2. Sat 26 Dec.** SPEC: Flow, Dialog, Stack.
  Gate: in Hindi, on a phone browser, the parent link holds a full conversation and the child sees a call card. Deployed on a public HTTPS link. Reply starts within 2 seconds at the median over 10 turns; log the number.
- [ ] **3. Sun 27 Dec.** SPEC: Decisions, Languages, Judge mode.
  Gate: Prism makes all three decisions with thresholds and an "unsure" path; 10 languages each pass the scripted conversation; a stranger can finish judge mode in 60 seconds with no login.
- [ ] **4. Mon 28 Dec.** SPEC: Evaluation, Polish. RULES: Points.
  Gate: evaluation table in the README from real runs; README setup works from a clean clone; empty, error and mic-denied states handled; demo script written. NEEDS_ME: record the demo, send the feedback form.
- [ ] **5. Tue 29 Dec.** RULES: Final day.
  Gate: feature freeze at 2 PM, fixes only; live link tested on two phones; last update sent by 8 PM; final submission fields ready by 8 PM and sent by me by 10 PM.

## NEEDS_ME
- **Before midnight tonight (25 Dec):** create an empty public GitHub repo, then run `git remote add origin <url>` and `git push -u origin main`. There is no `gh` CLI or remote on this machine, so I could not. Then `python gate.py 1` should pass.
- After the push: fill LOCAL.md, complete outbox/update-1.md (repo URL, email) and send the update form at stage Started. No browser tool was available here.
- Read outbox/post-1.md and publish it if you like it; add the URL under Posts.
- run.py's default `--model fable` failed (runs/1225-2108.txt: no access). Pass a model you have, e.g. `--model opus`.
- Confirm my Luma email shows on the leaderboard.
- Fill LOCAL.md and .env.
- Watch Discord for the team form and the final submission form.

## Posts
(n | URL | submitted?)

## Log
(date | one line)
25 Dec | `python sarvam_check.py` passes live: Bulbul v4-flash, Saaras v4, Prism, Mayura, 105B-conversations. first_call.py saves a 5.5 s Hindi greeting. gate.py added; phase 1 fails only on "public repo pushed" (needs me). .env created, .venv used for installs.
25 Dec | Seen in the check: mayura:v1 turned "आज घुटने में दर्द" into "aajkal ghutan mein", wrong on both words. Try sarvam-translate:v1 for the call card in phase 2 and compare.
25 Dec | Next: finish phase 1 (push + update form), then phase 2 on Sat 26 Dec.
