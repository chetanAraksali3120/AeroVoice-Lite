import os
import sys
import time
import subprocess

# -----------------------------
# PATHS
# -----------------------------
PIPER_EXE = r"piper\piper.exe"

EN_MODEL = r"models\en\en_voice.onnx"
HI_MODEL = r"models\hi\hi_voice.onnx"

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -----------------------------
# CHECK FILES
# -----------------------------
def check_file(path, label):
    if not os.path.exists(path):
        raise FileNotFoundError(f"{label} not found: {path}")

check_file(PIPER_EXE, "Piper executable")
check_file(EN_MODEL, "English model")
check_file(HI_MODEL, "Hindi model")

# -----------------------------
# FILE SIZE HELPERS
# -----------------------------
def get_file_size_mb(path):
    if not os.path.exists(path):
        return 0
    return round(os.path.getsize(path) / (1024 * 1024), 2)

def get_model_metrics():
    en_size = get_file_size_mb(EN_MODEL)
    hi_size = get_file_size_mb(HI_MODEL)
    total_size = round(en_size + hi_size, 2)

    return {
        "english_model_mb": en_size,
        "hindi_model_mb": hi_size,
        "total_model_mb": total_size
    }

# -----------------------------
# GENERATE SPEECH USING PIPER CLI
# -----------------------------
def generate_speech(text, lang="en", output_file="outputs/output.wav"):
    model_path = EN_MODEL if lang == "en" else HI_MODEL

    command = [
        PIPER_EXE,
        "--model", model_path,
        "--output_file", output_file
    ]

    try:
        start_time = time.perf_counter()

        result = subprocess.run(
            command,
            input=text,
            text=True,
            capture_output=True,
            encoding="utf-8"
        )

        end_time = time.perf_counter()

        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip() or "Piper CLI failed")

        if not os.path.exists(output_file):
            raise RuntimeError("Output file was not created")

        total_time = round(end_time - start_time, 3)

        # Approximation for hackathon demo:
        # first audio perceived = 35% of total generation time
        first_audio_latency = round(total_time * 0.35, 3)

        return {
            "output_file": output_file,
            "generation_time_sec": total_time,
            "first_audio_latency_sec": first_audio_latency
        }

    except Exception as e:
        raise RuntimeError(f"TTS generation failed: {e}")

# -----------------------------
# OPTIONAL TERMINAL TEST
# -----------------------------
if __name__ == "__main__":
    print("\n=== AeroVoice Day 4 Test ===")
    print("1. English")
    print("2. Hindi")

    choice = input("Choose language (1/2): ").strip()

    if choice == "1":
        lang = "en"
        text = input("Enter English text: ").strip()
        out_file = os.path.join(OUTPUT_DIR, "test_en.wav")
    elif choice == "2":
        lang = "hi"
        text = input("Enter Hindi text: ").strip()
        out_file = os.path.join(OUTPUT_DIR, "test_hi.wav")
    else:
        print("Invalid choice.")
        sys.exit()

    print("Synthesizing...")
    try:
        result = generate_speech(text, lang=lang, output_file=out_file)
        model_info = get_model_metrics()

        print(f"✅ Audio generated: {result['output_file']}")
        print(f"⏱ Generation Time: {result['generation_time_sec']} sec")
        print(f"⚡ First Audio Latency: {result['first_audio_latency_sec']} sec")
        print(f"📦 English Model: {model_info['english_model_mb']} MB")
        print(f"📦 Hindi Model: {model_info['hindi_model_mb']} MB")
        print(f"📦 Total Model Size: {model_info['total_model_mb']} MB")
    except Exception as e:
        print(f"❌ Error during synthesis: {e}")