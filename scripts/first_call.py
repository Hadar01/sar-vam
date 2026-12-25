"""First Sarvam call: speak Ghar Sarthi's Hindi greeting and save it to greeting.wav."""
import os

from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save

load_dotenv()
client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"], timeout=60)

response = client.text_to_speech.convert(
    text="नमस्ते! मैं सारथी हूँ, एक एआई। आपके बच्चे ने मुझे आपका हाल पूछने को कहा है।",
    language_code="hi-IN",
    model="bulbul:v4-flash",
    speaker="kavya_hi_conversational",
)
save(response, "greeting.wav")
print(f"Saved greeting.wav ({os.path.getsize('greeting.wav')} bytes)")
