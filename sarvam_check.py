"""One small live call to each Sarvam model Ghar Sarthi uses. Costs a few credits."""
import base64
import io
import os
import sys

from dotenv import load_dotenv
from sarvamai import SarvamAI

LINE = "बेटा, आज घुटने में थोड़ा दर्द है। शाम को फोन करना।"


def main() -> int:
    load_dotenv()
    key = os.getenv("SARVAM_API_KEY")
    if not key:
        print("SARVAM_API_KEY is missing. Copy .env.example to .env and add it.")
        return 1
    client = SarvamAI(api_subscription_key=key, timeout=60)
    heard = {"text": LINE}
    audio = {}

    def bulbul():
        r = client.text_to_speech.convert(
            text=LINE, language_code="hi-IN", model="bulbul:v4-flash", speaker="kavya_hi_conversational"
        )
        audio["wav"] = base64.b64decode(r.audios[0])
        return f"{len(audio['wav'])} bytes of audio"

    def saaras():
        if "wav" not in audio:
            raise RuntimeError("skipped, no audio from Bulbul")
        r = client.speech_to_text.transcribe(
            file=("line.wav", io.BytesIO(audio["wav"]), "audio/wav"), model="saaras:v4", mode="transcribe"
        )
        heard["text"] = r.transcript
        return r.transcript

    def prism():
        r = client.decisions.create(
            model="sarvam-prism",
            state=heard["text"],
            questions={
                "call_today": {
                    "type": "noul",
                    "instructions": "Did the parent mention something their child should call about today?",
                },
                "best_time": {
                    "type": "choice",
                    "instructions": "When does the parent want the call?",
                    "criteria": {
                        "morning": "Morning", "afternoon": "Afternoon", "evening": "Evening",
                        "any": "Any time", "not_said": "They did not say",
                    },
                },
            },
        )
        a = r.answers
        return f"call_today={a['call_today'].noul:.2f} best_time={a['best_time'].choice} ({a['best_time'].confidence:.2f})"

    def translate():
        r = client.text.translate(
            input=heard["text"], source_language_code="hi-IN", target_language_code="en-IN", model="mayura:v1"
        )
        return r.translated_text

    def llm():
        r = client.chat.completions_v2(
            model="sarvam-105b-conversations",
            messages=[
                {"role": "system", "content": "Reply in Hindi with one warm follow-up question, at most 15 words."},
                {"role": "user", "content": heard["text"]},
            ],
            max_tokens=100,
        )
        return r.choices[0].message.content

    failed = 0
    for name, call in [("Bulbul", bulbul), ("Saaras", saaras), ("Prism", prism), ("Mayura", translate), ("Sarvam 105B", llm)]:
        try:
            print(f"ok    {name}: {call()}")
        except Exception as e:
            failed += 1
            print(f"FAIL  {name}: {type(e).__name__}: {str(e)[:300]}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
