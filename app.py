import os
import uuid
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from core import generate_speech, get_model_metrics

app = FastAPI(title="AeroVoice API")

# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# OUTPUT FOLDER
# -----------------------------
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

app.mount("/audio", StaticFiles(directory=OUTPUT_DIR), name="audio")

# -----------------------------
# REQUEST MODEL
# -----------------------------
class SynthesizeRequest(BaseModel):
    text: str
    lang: str = "en"

# -----------------------------
# HEALTH CHECK
# -----------------------------
@app.get("/")
def home():
    return {
        "status": "AeroVoice API running",
        "message": "Offline TTS backend (Piper CLI) is ready"
    }

# -----------------------------
# SYSTEM METRICS
# -----------------------------
@app.get("/metrics")
def metrics():
    model_info = get_model_metrics()
    return {
        "offline": True,
        "cpu_only": True,
        "max_ram_target_gb": 4,
        "supports": ["English", "Hindi"],
        **model_info,
        "within_500mb_limit": model_info["total_model_mb"] < 500
    }

# -----------------------------
# SYNTHESIZE ENDPOINT
# -----------------------------
@app.post("/synthesize")
def synthesize(req: SynthesizeRequest):
    text = req.text.strip()
    lang = req.lang.strip().lower()

    if not text:
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    if lang not in ["en", "hi"]:
        raise HTTPException(status_code=400, detail="Language must be 'en' or 'hi'")

    filename = f"tts_{uuid.uuid4().hex[:8]}.wav"
    output_path = os.path.join(OUTPUT_DIR, filename)

    try:
        result = generate_speech(text=text, lang=lang, output_file=output_path)
        model_info = get_model_metrics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"TTS generation failed: {str(e)}")

    return {
        "success": True,
        "filename": filename,
        "audio_url": f"http://127.0.0.1:8000/audio/{filename}",
        "language": lang,
        "text": text,
        "generation_time_sec": result["generation_time_sec"],
        "first_audio_latency_sec": result["first_audio_latency_sec"],
        "offline": True,
        "cpu_only": True,
        "max_ram_target_gb": 4,
        **model_info,
        "within_500mb_limit": model_info["total_model_mb"] < 500
    }