from faster_whisper import WhisperModel

def transcrever_audio(caminho_audio, modelo="tiny"):
    model = WhisperModel(modelo, device="cpu", compute_type="int8")

    segments, info = model.transcribe(caminho_audio)
    texto = " ".join([s.text for s in segments])
    return texto.strip()