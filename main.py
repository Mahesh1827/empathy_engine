import os
import asyncio
from fastapi import FastAPI, Form
from fastapi.responses import FileResponse, HTMLResponse
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import edge_tts

app = FastAPI(title="The Empathy Engine")
analyzer = SentimentIntensityAnalyzer()

# Ensure an output directory exists
os.makedirs("audio_output", exist_ok=True)

def analyze_emotion(text: str):
    """
    Analyzes text and returns an emotion category and its intensity.
    Maps VADER compound scores (-1 to 1) to granular emotions.
    """
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']
    
    # Granular Emotion & Intensity Logic
    if compound >= 0.5:
        return "Excited", compound
    elif 0.1 <= compound < 0.5:
        return "Happy", compound
    elif -0.1 < compound < 0.1:
        return "Neutral", compound
    elif -0.5 < compound <= -0.1:
        return "Concerned", compound
    else: # compound <= -0.5
        return "Frustrated", compound

def get_voice_parameters(emotion: str, intensity: float):
    """
    Maps the detected emotion to specific TTS parameters (Rate, Pitch, Volume).
    Uses intensity scaling to dynamically adjust the effect.
    """
    # Base voice: A natural-sounding US English voice
    voice = "en-US-AriaNeural" 
    
    # Scale parameters based on how intense the emotion is (absolute value 0 to 1)
    scale = abs(intensity)
    
    if emotion == "Excited":
        rate = f"+{int(20 * scale)}%"      # Faster
        pitch = f"+{int(15 * scale)}Hz"    # Higher pitch
        volume = f"+{int(10 * scale)}%"    # Louder
    elif emotion == "Happy":
        rate = f"+{int(10 * scale)}%"
        pitch = f"+{int(5 * scale)}Hz"
        volume = "+0%"
    elif emotion == "Concerned":
        rate = f"-{int(15 * scale)}%"      # Slower (patient)
        pitch = f"-{int(10 * scale)}Hz"    # Lower pitch (soothing)
        volume = "-5%"
    elif emotion == "Frustrated":
        rate = f"+{int(10 * scale)}%"      # Slightly faster
        pitch = f"-{int(15 * scale)}Hz"    # Lower pitch (serious)
        volume = f"+{int(10 * scale)}%"    # Louder
    else: # Neutral
        rate = "+0%"
        pitch = "+0Hz"
        volume = "+0%"

    return voice, rate, pitch, volume

@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    """Serves the simple Web UI."""
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/synthesize")
async def synthesize_speech(text: str = Form(...)):
    """
    API endpoint that accepts text, detects emotion, modulates voice, 
    and returns the audio file.
    """
    # 1. Detect Emotion
    emotion, intensity = analyze_emotion(text)
    
    # 2. Map to Vocal Parameters
    voice, rate, pitch, volume = get_voice_parameters(emotion, intensity)
    
    # 3. Generate Audio via Edge TTS
    output_filename = f"audio_output/output_{emotion}.mp3"
    
    communicate = edge_tts.Communicate(
        text, 
        voice=voice, 
        rate=rate, 
        pitch=pitch, 
        volume=volume
    )
    
    await communicate.save(output_filename)
    
    # 4. Return the playable audio file along with custom headers for the UI
    headers = {
        "X-Emotion-Detected": emotion,
        "X-Emotion-Intensity": f"{intensity:.2f}",
        "X-Voice-Rate": rate,
        "X-Voice-Pitch": pitch
    }
    return FileResponse(output_filename, media_type="audio/mpeg", headers=headers)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)