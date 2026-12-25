# State

STATUS: WAITING
PHASE: 2
LAST_UPDATE_SENT: none
REPO: https://github.com/Hadar01/sar-vam
LIVE: (none yet)

STATUS is READY (another phase can run now), WAITING (today's phase is finished, or I'm blocked) or DONE.

## Phases
One a day, so there is real work to commit on all five days. If a phase finishes early, spend the time making its gate stricter.

- [x] **1. Fri 25 Dec, before midnight.** RULES: Stages. SPEC: Stack.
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
- Fill LOCAL.md, then send the update form at stage Started using outbox/update-1.md.
- Read outbox/post-1.md and publish it if you like it; add the URL under Posts.
- Confirm my Luma email shows on the leaderboard.
- Watch Discord for the team form and the final submission form.

## Posts
(n | URL | submitted?)

## Log
(date | one line)
25 Dec | `python sarvam_check.py` passes live: Bulbul v4-flash, Saaras v4, Prism, Mayura, 105B-conversations. first_call.py saves a 5.5 s Hindi greeting. scripts/gate.py added.
25 Dec | Seen in the check: mayura:v1 turned "आज घुटने में दर्द" into "aajkal ghutan mein", wrong on both words. Try sarvam-translate:v1 for the call card in phase 2 and compare.
25 Dec | Phase 1 gate passes: public repo pushed, all five Sarvam calls live. Update form not sent yet (needs LOCAL.md). Next: phase 2 on Sat 26 Dec.
25 Dec | Helper scripts moved to scripts/. Check a gate with `python scripts/gate.py <phase>`.
