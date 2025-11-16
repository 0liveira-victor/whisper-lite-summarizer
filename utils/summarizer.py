import ollama

def extrair_pontos_chave(texto, modelo="qwen2.5:1.5b"):

    prompt = f"""
Summarize the text below in a clear and simple way.
Then list the main key points.

Text:
\"\"\"{texto}\"\"\"
"""

    resposta = ollama.chat(
        model=modelo,
        messages=[{"role": "user", "content": prompt}],
        stream=False
    )

    return resposta["message"]["content"].strip()