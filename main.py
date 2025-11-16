from utils.transcriber import transcrever_audio
from utils.summarizer import extrair_pontos_chave

def pipeline(audio_path):
    print("\nTranscrevendo áudio com Whisper (tiny)...")
    texto = transcrever_audio(audio_path)

    print("\nGerando resumo e pontos-chave com Ollama (qwen2.5:1.5b)...")
    resumo = extrair_pontos_chave(texto)

    return resumo


if __name__ == "__main__":
    arquivo = input("Digite o caminho do arquivo de áudio: ")

    analise = pipeline(arquivo)

    print("\n=== RESUMO ===\n")
    print(analise)
