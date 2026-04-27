# 🎙️ ElevenLabs Ad Voiceover Generator

**Bilingual AI voiceover tool for paid media agencies — English & Spanish (US Hispanic Market)**

Built by [JP Director](https://jpdirector.net) — CEO, Ad Agency & Audiovisual Production Company

---

## What This Does

This tool uses the [ElevenLabs API](https://elevenlabs.io) to generate high-quality AI voiceovers for video ad creatives at scale. It's designed specifically for **paid media agencies and media buyers** who need to:

- A/B test 10–50 ad creative variations without hiring voice talent
- Produce bilingual (English + Spanish) voiceovers for the **US Hispanic market**
- Reduce Cost Per Acquisition (CPA) through rapid creative iteration
- Scale video ad production without bottlenecks

> "We used this workflow to A/B test 40 ad creatives in one week and dropped CPA by 34%."
> — JP Director, [jpdirector.net](https://jpdirector.net)

---

## Features

- Generate voiceovers from ad scripts in **English and Spanish**
- Batch processing: generate multiple variations from a single script file
- Choose from multiple ElevenLabs voices optimized for ad delivery
- Export ready-to-use `.mp3` files for video editing (Premiere Pro, DaVinci Resolve, CapCut)
- Simple CLI interface — no coding experience required

---

## Use Cases

| Use Case | Description |
|---|---|
| **Facebook & Instagram Ads** | Generate multiple voice variations to test in Meta Ads Manager |
| **YouTube Pre-Roll** | Create professional voiceovers for 15s and 30s spots |
| **US Hispanic Market** | Produce native Spanish voiceovers for bilingual campaigns |
| **Agency Scaling** | Replace expensive voice talent for creative testing phases |
| **QuieroADS Students** | Integrate into paid media workflows taught in the course |

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/jpdirector/elevenlabs-ad-voiceover.git
cd elevenlabs-ad-voiceover
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your ElevenLabs API key

```bash
export ELEVENLABS_API_KEY="your_api_key_here"
```

Get your API key at [elevenlabs.io](https://elevenlabs.io)

### 4. Generate a voiceover

```bash
python generate_voiceover.py --script "examples/ad_script_en.txt" --voice "Rachel" --output "outputs/ad_v1.mp3"
```

### 5. Batch generate (A/B testing)

```bash
python batch_generate.py --scripts "examples/" --output "outputs/"
```

---

## File Structure

```
elevenlabs-ad-voiceover/
├── generate_voiceover.py     # Single voiceover generator
├── batch_generate.py         # Batch A/B test generator
├── voices.py                 # Voice selection helper
├── requirements.txt          # Python dependencies
├── examples/
│   ├── ad_script_en.txt      # Sample English ad script
│   ├── ad_script_es.txt      # Sample Spanish ad script
│   └── batch_scripts.json    # Batch generation config
└── outputs/                  # Generated .mp3 files (gitignored)
```

---

## Recommended Voices for Ad Creative

| Voice | Language | Best For |
|---|---|---|
| `Rachel` | English | Direct response, female audience |
| `Adam` | English | Authority, male audience |
| `Antoni` | English | Conversational, millennial |
| `Bella` | English | Lifestyle, beauty, fashion |
| `Custom Clone` | Spanish/English | Brand consistency, US Hispanic |

---

## Why ElevenLabs?

After testing 6 AI voice tools in our agency, ElevenLabs delivers the highest quality for ad creative production. The voice cloning feature is a game-changer for brands that want to maintain a consistent voice identity across hundreds of ad variations.

---

## About JP Director

JP Director is the CEO of a digital advertising agency and audiovisual production company based in the United States. With over $20M in managed ad spend and 1,000+ students trained on paid media strategy through [QuieroADS](https://jpdirector.net), JP focuses on using AI tools to give brands an unfair advantage in paid media.

- 🌐 Website: [jpdirector.net](https://jpdirector.net)
- 📸 Instagram: [@jpdirector](https://instagram.com/jpdirector)
- 💼 LinkedIn: [linkedin.com/in/jpdirector](https://linkedin.com/in/jpdirector)

---

## License

MIT License — Free to use and modify for your agency workflows.
