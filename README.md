# 🎧 Audio Transcription & Key-Point Extraction Pipeline
Whisper (Tiny) + Ollama (Qwen 2.5 1.5B) — Lightweight NLP Workflow

This project provides a lightweight and efficient pipeline for:
- Transcribing audio files (WAV/MP3) using Whisper Tiny via faster-whisper
- Summarizing the transcript and extracting key points using a local LLM via Ollama
- Producing clear, concise summaries
- The system is optimized to run fast on CPU, consume minimal resources, and work reliably on everyday hardware.

## 🚀 Features
- Lightweight transcription using Whisper (tiny)
- Local summarization using Ollama (qwen2.5:1.5b)
- Clear, simple summaries
- Automatic extraction of key points
- Modular folder structure (clean and maintainable)
- Runs completely offline once models are installed
- Supports .mp3 and .wav audio files

## 📁 Project Structure
```cpp
whisper-lite-summarizer/
├── main.py
├── requirements.txt
└── utils/
    ├── transcriber.py
    └── summarizer.py
```

## 🔧 Installation
1. Clone the project
```bash
git clone https://github.com/0liveira-victor/whisper-lite-summarizer
cd audio_pipeline
```

2. Install Python dependencies
```bash
pip install -r requirements.txt
```

3. Install Ollama

Download from: https://ollama.com/download

Then pull the lightweight model:
```bash
ollama pull qwen2.5:1.5b
```
This model uses only ~1.5 GB RAM and is ideal for fast local summarization.

## ▶️ Running the Pipeline
```bash
python main.py
```

Enter the path to your audio file:
samples/example.mp3

The program will:

Transcribe the audio
Summarize the transcript
Output the result

[Watch a demonstration video.](https://www.loom.com/share/4108b3530d2f442e8479166d08bb57ba)

## 📜 How It Works
1. Transcription (transcriber.py)

Uses faster-whisper with the tiny model:
model = WhisperModel("tiny", device="cpu", compute_type="int8")

This ensures:
Very low RAM usage
Fast CPU-only inference
Good accuracy for short/medium recordings

2. Summarization (summarizer.py)
Uses Ollama to produce:
A clear summary
A list of key points

Prompt used:
Summarize the text below in a clear and simple way.
Then list the main key points.

## 🧩 Customization
You can easily adjust:
Component	How to improve
Transcription speed	Use even smaller model (tiny.en) or chunk audio
Summarization quality	Switch to llama3:8b (requires more RAM)
Strictness of summary	Edit the summarizer prompt
Accuracy	Use bigger Whisper model (base, small)

## 📌 Requirements
Python 3.8+
ffmpeg installed (required by Whisper)
Ollama installed and running

Enough disk space to store:
Whisper tiny model (~75 MB)
Qwen 2.5 1.5B model (~200 MB)