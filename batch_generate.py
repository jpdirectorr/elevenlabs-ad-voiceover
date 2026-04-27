"""
ElevenLabs Batch Ad Voiceover Generator
-----------------------------------------
Generate multiple voiceover variations from a config file.
Designed for A/B testing in Meta Ads, Google Ads, and TikTok.

Author: JP Director (jpdirector.net)
"""

import os
import json
import time
import argparse
from pathlib import Path
from generate_voiceover import generate_voiceover, get_voice_id


def run_batch(config_path: str, output_dir: str = "outputs/"):
    """
    Generate multiple voiceovers from a JSON batch config.

    Config format:
    [
        {
            "name": "ad_v1_rachel_en",
            "script": "examples/ad_script_en.txt",
            "voice": "Rachel",
            "language": "en"
        },
        ...
    ]
    """
    config_file = Path(config_path)
    if not config_file.exists():
        print(f"❌ Config file not found: {config_path}")
        return

    with open(config_file, "r", encoding="utf-8") as f:
        batch = json.load(f)

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    total = len(batch)
    success = 0
    failed = []

    print(f"\n🚀 Starting batch generation: {total} voiceovers\n")
    print("─" * 50)

    for i, item in enumerate(batch, 1):
        name     = item.get("name", f"voiceover_{i}")
        script   = item.get("script", "")
        voice    = item.get("voice", "Rachel")
        language = item.get("language", "en")
        model    = "eleven_multilingual_v2"  # Supports both EN and ES

        output_path = output_dir / f"{name}.mp3"

        print(f"[{i}/{total}] {name} | Voice: {voice} | Lang: {language.upper()}")

        try:
            script_text = Path(script).read_text(encoding="utf-8").strip()
            voice_id    = get_voice_id(voice)

            generate_voiceover(
                script=script_text,
                voice_id=voice_id,
                output_path=str(output_path),
                model=model,
            )
            success += 1

        except Exception as e:
            print(f"   ❌ Failed: {e}")
            failed.append(name)

        # Respect ElevenLabs rate limits
        if i < total:
            time.sleep(0.5)

    print("\n─" * 50)
    print(f"✅ Completed: {success}/{total} voiceovers generated")
    print(f"📁 Output folder: {output_dir.resolve()}")

    if failed:
        print(f"❌ Failed: {', '.join(failed)}")


def main():
    parser = argparse.ArgumentParser(
        description="Batch generate voiceovers for A/B testing ad creatives.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Example:
  python batch_generate.py --config examples/batch_scripts.json --output outputs/
        """
    )
    parser.add_argument("--config", default="examples/batch_scripts.json", help="Path to batch JSON config")
    parser.add_argument("--output", default="outputs/", help="Output directory for .mp3 files")

    args = parser.parse_args()
    run_batch(args.config, args.output)


if __name__ == "__main__":
    main()
