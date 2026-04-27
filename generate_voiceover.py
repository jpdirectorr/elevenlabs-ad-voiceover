"""
ElevenLabs Ad Voiceover Generator
----------------------------------
Generate high-quality AI voiceovers for paid media ad creatives.
Built for agencies and media buyers who need to scale creative production.

Author: JP Director (jpdirector.net)
GitHub: github.com/jpdirector/elevenlabs-ad-voiceover
"""

import os
import argparse
import requests
from pathlib import Path


# ─────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────

API_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
BASE_URL = "https://api.elevenlabs.io/v1"

# Curated voices optimized for ad creative delivery
RECOMMENDED_VOICES = {
    "Rachel":  "21m00Tcm4TlvDq8ikWAM",  # English – female, direct response
    "Adam":    "pNInz6obpgDQGcFmaJgB",  # English – male, authority
    "Antoni":  "ErXwobaYiN019PkySvjV",  # English – conversational, millennial
    "Bella":   "EXAVITQu4vr4xnSDxMaL",  # English – lifestyle, beauty
    "Elli":    "MF3mGyEYCl7XYWbV9V6O",  # English – energetic, youthful
    "Josh":    "TxGEqnHWrfWFTfGW9XjX",  # English – deep, trustworthy
}


# ─────────────────────────────────────────────
# Core Functions
# ─────────────────────────────────────────────

def list_voices() -> list:
    """Fetch all available voices from ElevenLabs."""
    headers = {"xi-api-key": API_KEY}
    response = requests.get(f"{BASE_URL}/voices", headers=headers)
    response.raise_for_status()
    return response.json().get("voices", [])


def generate_voiceover(
    script: str,
    voice_id: str,
    output_path: str,
    model: str = "eleven_multilingual_v2",
    stability: float = 0.5,
    similarity_boost: float = 0.75,
) -> str:
    """
    Generate a voiceover from a script using ElevenLabs TTS API.

    Args:
        script:           The ad script text to convert to speech.
        voice_id:         ElevenLabs voice ID.
        output_path:      File path to save the generated .mp3.
        model:            ElevenLabs model. Use 'eleven_multilingual_v2' for Spanish.
        stability:        Voice stability (0.0–1.0). Lower = more expressive.
        similarity_boost: Voice clarity (0.0–1.0). Higher = closer to original voice.

    Returns:
        Path to the generated audio file.
    """
    if not API_KEY:
        raise ValueError(
            "ELEVENLABS_API_KEY environment variable is not set.\n"
            "Get your API key at: https://elevenlabs.io\n"
            "Then run: export ELEVENLABS_API_KEY='your_key_here'"
        )

    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg",
    }

    payload = {
        "text": script,
        "model_id": model,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": similarity_boost,
        },
    }

    url = f"{BASE_URL}/text-to-speech/{voice_id}"
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()

    # Save audio file
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(response.content)

    print(f"✅ Voiceover saved: {output_path}")
    return str(output_path)


def get_voice_id(voice_name: str) -> str:
    """Resolve a voice name to its ElevenLabs voice ID."""
    if voice_name in RECOMMENDED_VOICES:
        return RECOMMENDED_VOICES[voice_name]

    # Try fetching from API if not in local list
    voices = list_voices()
    for voice in voices:
        if voice["name"].lower() == voice_name.lower():
            return voice["voice_id"]

    available = ", ".join(RECOMMENDED_VOICES.keys())
    raise ValueError(
        f"Voice '{voice_name}' not found.\n"
        f"Recommended voices: {available}\n"
        f"Or run: python voices.py to see all available voices."
    )


# ─────────────────────────────────────────────
# CLI Interface
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Generate AI voiceovers for ad creatives using ElevenLabs.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate English voiceover
  python generate_voiceover.py --script examples/ad_script_en.txt --voice Rachel --output outputs/ad_en_v1.mp3

  # Generate Spanish voiceover (US Hispanic market)
  python generate_voiceover.py --script examples/ad_script_es.txt --voice Rachel --output outputs/ad_es_v1.mp3

  # More expressive delivery (lower stability)
  python generate_voiceover.py --script examples/ad_script_en.txt --voice Adam --stability 0.3 --output outputs/ad_expressive.mp3
        """
    )

    parser.add_argument("--script", required=True, help="Path to the ad script .txt file")
    parser.add_argument("--voice", default="Rachel", help="Voice name (default: Rachel)")
    parser.add_argument("--output", required=True, help="Output .mp3 file path")
    parser.add_argument("--model", default="eleven_multilingual_v2", help="ElevenLabs model ID")
    parser.add_argument("--stability", type=float, default=0.5, help="Voice stability 0.0–1.0")
    parser.add_argument("--similarity", type=float, default=0.75, help="Similarity boost 0.0–1.0")

    args = parser.parse_args()

    # Read script file
    script_path = Path(args.script)
    if not script_path.exists():
        print(f"❌ Script file not found: {script_path}")
        return

    script_text = script_path.read_text(encoding="utf-8").strip()
    if not script_text:
        print("❌ Script file is empty.")
        return

    print(f"🎙️  Generating voiceover...")
    print(f"   Voice:  {args.voice}")
    print(f"   Script: {script_path.name} ({len(script_text)} chars)")
    print(f"   Model:  {args.model}")

    voice_id = get_voice_id(args.voice)
    generate_voiceover(
        script=script_text,
        voice_id=voice_id,
        output_path=args.output,
        model=args.model,
        stability=args.stability,
        similarity_boost=args.similarity,
    )


if __name__ == "__main__":
    main()
