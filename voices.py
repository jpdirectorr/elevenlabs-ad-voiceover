"""
ElevenLabs Voice Explorer
--------------------------
List all available voices in your ElevenLabs account.
Helps you find the right voice for your ad creative.

Author: JP Director (jpdirector.net)
"""

import os
import requests


API_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
BASE_URL = "https://api.elevenlabs.io/v1"


def list_voices():
    """Fetch and display all available voices."""
    if not API_KEY:
        print("❌ ELEVENLABS_API_KEY not set.")
        print("   Run: export ELEVENLABS_API_KEY='your_key_here'")
        return

    headers = {"xi-api-key": API_KEY}
    response = requests.get(f"{BASE_URL}/voices", headers=headers)
    response.raise_for_status()

    voices = response.json().get("voices", [])

    print(f"\n🎙️  Available Voices ({len(voices)} total)\n")
    print(f"{'Name':<20} {'Voice ID':<30} {'Category':<15} {'Labels'}")
    print("─" * 90)

    for v in sorted(voices, key=lambda x: x["name"]):
        name     = v.get("name", "")
        vid      = v.get("voice_id", "")
        category = v.get("category", "")
        labels   = v.get("labels", {})
        label_str = ", ".join(f"{k}: {val}" for k, val in labels.items()) if labels else ""
        print(f"{name:<20} {vid:<30} {category:<15} {label_str}")

    print(f"\n💡 Tip: Use the Voice Name with --voice flag in generate_voiceover.py")
    print(f"   Example: python generate_voiceover.py --voice 'Rachel' --script examples/ad_script_en.txt --output outputs/test.mp3")


if __name__ == "__main__":
    list_voices()
