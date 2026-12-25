# Ghar Sarthi

**Track:** Call Family More (Resolution 06).
**One line:** Sarthi used to win back lapsed subscribers by phone. Ghar Sarthi wins back the calls you stopped making home.

## Problem
You mean to call your parents. You're busy, you don't know what to say beyond "khana khaya?", and a week goes by. A reminder app only adds guilt. What helps is a reason to call and something to talk about.

**The product succeeds only when a real call happens.** Sarthi never stands in for the child. Every flow ends in "call now".

## What carries over from Sarthi
Lessons only, no code or data. I built a voice agent at Times Internet that made 160,000+ calls. What I learned:
- Silence kills a call. Fixed lines are pre-rendered and play instantly.
- A fixed dialog flow beats a free-running LLM on a live call. The LLM fills slots and phrases one follow-up; it doesn't steer.
- Short questions, one at a time. Accents and noise are normal, so every step has a "didn't catch that" path.
- Measure pick-up, completion and outcome, not demos.

## Flow
1. **Child sets up (30 seconds).** Name, who it's for, the parent's language, own language, up to two topics. Gets a private link to send on WhatsApp.
2. **Parent taps one big button.** No app, no login. Sarthi says it is an AI helping their child call more often, then chats for under two minutes.
3. **Parent decides what is shared.** Sarthi reads back the summary and asks. A "no" deletes it.
4. **Child gets a call card** in their own language: one line on how the parent is, three specific things to ask about, one quote in the parent's words with the translation, the best time to call, and a Call now button (`tel:`).
5. **After the call** the child taps "we talked". The home screen shows weeks with a real call. Nothing else is gamified.

## Dialog
States: greet_and_disclose -> how_are_you -> one_story -> topic_followup -> best_time -> read_back -> consent -> bye. Any state can go to repeat (twice at most) or bye.
- Fixed lines: `bulbul:v4-flash`, rendered once per language and cached.
- Speech in: `saaras:v4`, transcribe mode.
- One warm follow-up a call, 15 words or fewer: `sarvam-105b-conversations`.
- Call card: `sarvam-105b` returning strict JSON, validated, one retry, then a plain template. Everything on the card must trace to something the parent said.

## Decisions
`sarvam-prism`, all three asked in one request:
- `share_ok` (noul): did the parent agree to share? Share only at 0.85 or above. Otherwise ask once more, then don't share.
- `call_today` (noul): did they mention something the child should call about today? Show "Call today" at 0.70 or above. From 0.40 to 0.70 show "You may want to ask about this". Never give medical advice.
- `best_time` (choice): morning, afternoon, evening, any, not_said.
Show the probability in judge mode. Start with these thresholds, then set them from the evaluation set.

## Languages
Parent side, the 10 Indian languages Bulbul covers: hi, bn, gu, kn, ml, mr, od, pa, ta, te. English on the child side. Translate with `mayura:v1` or `sarvam-translate:v1`. A language counts only when the scripted conversation passes on the live app. Odia: `language_code` is `od-IN`, but speaker IDs use `or`.

## Judge mode
/demo, no login. Play both sides: speak as the parent, or tap a sample reply in any of the 10 languages (synthetic audio, labelled as such). The card builds next to the conversation, with a small strip showing which Sarvam model did each step and how long it took.

## Evaluation
40 short parent replies across the 10 languages, written by hand or synthetic and labelled so. Report transcription error (grapheme-level, using my open-source IndicEval if it installs in 15 minutes), accuracy and calibration of the three decisions, and median reply latency. Include what fails. This is what most hackathon entries won't have.

## Polish
Built for a 65-year-old on a cheap Android phone: large type, one action on each screen, works on a slow connection. Parent audio is deleted after transcription unless they agreed to share the quote.

## Stack
FastAPI, SQLite, plain HTML/JS, browser mic (needs HTTPS). Docker, on a Hugging Face Space or Render, whichever works first. Files: app/main.py, app/dialog.py, app/sarvam.py, app/static/, tests/.

## Only after phase 4's gate passes
A real phone call through Sarvam Voice Agents, to my own number or a family member who agreed. It adds a sixth product, but a broken phone demo costs more than it earns.
