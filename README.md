# 🎙️ The Empathy Engine: Emotional TTS Service

## I. Vision & Context
In AI-driven interaction, the "uncanny valley" often creates a disconnect between a model's intelligence and its vocal delivery. **The Empathy Engine** is designed to bridge this gap by dynamically modulating vocal characteristics—pitch, rate, and volume—based on the detected emotional sentiment of the source text.

## II. Key Features
- **Emotion Detection:** Uses `vaderSentiment` to classify text into 5 granular categories (Excited, Happy, Neutral, Concerned, Frustrated).
- **Vocal Parameter Modulation:** Programmatically adjusts **Rate**, **Pitch**, and **Volume** using SSML (Speech Synthesis Markup Language).
- **Intensity Scaling:** Implements a multiplier logic where the strength of the emotion (intensity) directly dictates the degree of vocal shift.
- **Web Interface:** A responsive FastAPI-powered UI for real-time testing and audio playback.
- **High-Fidelity Audio:** Leverages `edge-tts` for natural, human-like neural voices.

## III. 🛠️ How to Run (Local Setup)

This project leverages **[uv](https://github.com/astral-sh/uv)**, a high-performance Python package installer.

### 1. Install `uv` (if not already installed)
* **Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"
    ```
* **macOS / Linux:**
    ```bash
    curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
    ```

### 2. Setup the Environment
Navigate to the project root folder and run:
```bash
# Create a virtual environment
uv venv

# Activate the virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
