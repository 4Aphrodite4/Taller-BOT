import whisper

print("⏳ Cargando modelo Whisper...")

model = whisper.load_model("base")

print("✅ Whisper cargado correctamente")


def transcribir_audio(ruta_audio: str) -> str:
    resultado = model.transcribe(ruta_audio)
    return resultado["text"]