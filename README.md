# 🎙️ The Empathy Engine

## Overview
"The Empathy Engine" is a dynamic Text-to-Speech (TTS) microservice designed to bridge the emotional disconnect in AI voice interactions. By analyzing the sentiment and intensity of input text, the engine dynamically modulates vocal prosody (pitch, rate, and volume) to deliver highly expressive, human-like audio.

## 🚀 Features & Bonus Objectives Completed
- **Core Requirements:** Complete. Analyzes text, maps to emotions, modulates rate/pitch/volume, and outputs `.mp3`.
- **Bonus 1 - Granular Emotions:** Detects 5 emotional states (Excited, Happy, Neutral, Concerned, Frustrated).
- **Bonus 2 - Intensity Scaling:** Voice modulation scales based on the intensity of the detected emotion (e.g., slight annoyance vs. extreme frustration yield different pitch/rate changes).
- **Bonus 3 - Web Interface:** Includes a modern, lightweight FastAPI + HTML/JS frontend to instantly test the system.
- **Bonus 4 - SSML Integration:** Utilizes `edge-tts` which natively wraps Microsoft Azure TTS's SSML capabilities to apply the prosody changes flawlessly.

## 💻 How to Run (Local Setup)

1. **Clone the repository** (or extract the folder).
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`