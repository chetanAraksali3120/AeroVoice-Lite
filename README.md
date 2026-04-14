# AeroVoice Lite – Offline Multilingual Edge TTS Engine

AeroVoice Lite is a fully offline multilingual text-to-speech (TTS) engine built for low-resource and edge-device environments. It uses a React frontend, FastAPI backend, and Piper CLI with local ONNX voice models to generate speech locally in **English** and **Hindi** without any cloud API dependency.

## Features
- Fully offline TTS generation
- CPU-only inference
- English + Hindi support
- React frontend for user interaction
- FastAPI backend for local API service
- Piper CLI based speech synthesis
- Local WAV output and browser playback
- Performance dashboard (latency, model size, constraint status)

## Tech Stack
- **Frontend:** React (Vite), HTML, CSS, JavaScript
- **Backend:** FastAPI, Uvicorn
- **Inference Runtime:** Piper CLI
- **Model Format:** ONNX
- **Languages:** English, Hindi

## Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd AeroVoice1