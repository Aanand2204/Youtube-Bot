# 🎬 ClawTube — AI Voice Assistant for YouTube

A voice-enabled YouTube search assistant built with **Pipecat 0.0.108**, **FastAPI**, and a local **Ollama** LLM. Search for videos by typing or speaking, and play them with a single voice command — all running entirely on your local machine.

---

## ✨ Features

- 🎤 **Voice search** — speak your query, get results instantly
- ⌨️ **Text search** — fast direct search bypassing the LLM (~3-4s)
- 🤖 **AI assistant** — conversational voice bot powered by a local Ollama model
- 🔊 **Text-to-speech** — bot speaks back using Microsoft Edge TTS
- ▶️ **Voice play** — say *"play the first one"* to open a video on YouTube
- 🔒 **100% local** — no cloud APIs, no data sent externally

---

## 🏗️ Project Structure

```
ClawTube/
├── server.py               # FastAPI entry point
├── src/
│   ├── config.py           # Environment config & constants
│   ├── bot_orchestrator.py # Thin bot class
│   ├── pipeline.py         # Pipecat pipeline factory
│   ├── serializer.py       # WebSocket ↔ Frame serializer
│   ├── tts.py              # Edge-TTS service
│   ├── tools.py            # LLM tool definitions & handlers
│   ├── youtube_utils.py    # YouTube search via yt-dlp
│   └── log_config.py       # Loguru logging setup
├── templates/
│   ├── index.html          # Main dashboard
│   └── video.html          # Video player page
├── .env.example            # Environment variable template
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.11+
- [Ollama](https://ollama.com) installed and running

### 2. Clone & install

```bash
git clone https://github.com/your-username/clawtube.git
cd clawtube
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure

```bash
cp .env.example .env
```

Edit `.env` and set your preferred Ollama model:

```env
OLLAMA_MODEL=qwen3.5:latest   # or llama3.1:8b, mistral-nemo, etc.
OLLAMA_BASE_URL=http://127.0.0.1:11434/v1
TTS_VOICE=en-US-ChristopherNeural
PORT=8000
```

### 4. Pull your model

```bash
ollama pull qwen3.5:latest   # or whichever model you set
```

### 5. Run

```bash
# Terminal 1 — start Ollama
ollama serve

# Terminal 2 — start ClawTube
python server.py
```

Open **http://127.0.0.1:8000** in your browser.

---

## 🎮 Usage

| Action | How |
|---|---|
| **Search** | Type in the search box and press Enter / click Send |
| **Voice search** | Click the mic button 🎤 and speak |
| **Play a video** | Click any card, or say *"play the first one"* / *"open video 3"* |
| **Voice commands** | *"play 1–8"*, *"open the second video"*, *"watch the last one"* |

---

## ⚙️ Configuration

All settings live in `.env`:

| Variable | Default | Description |
|---|---|---|
| `OLLAMA_MODEL` | `qwen3.5:latest` | Ollama model for the AI assistant |
| `OLLAMA_BASE_URL` | `http://127.0.0.1:11434/v1` | Ollama API endpoint |
| `TTS_VOICE` | `en-US-ChristopherNeural` | Edge-TTS voice ([browse voices](https://aka.ms/edgetts-voices)) |
| `HOST` | `0.0.0.0` | Server bind address |
| `PORT` | `8000` | Server port |

### Recommended models for tool calling

| Model | Size | Notes |
|---|---|---|
| `qwen3.5:latest` | 6.6 GB | ✅ Good tool calling |
| `llama3.1:8b` | 4.7 GB | ✅ Excellent tool calling |
| `mistral-nemo` | 7.1 GB | ✅ Strong function calling |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | [FastAPI](https://fastapi.tiangolo.com) + [Uvicorn](https://www.uvicorn.org) |
| AI Pipeline | [Pipecat 0.0.108](https://github.com/pipecat-ai/pipecat) |
| LLM | [Ollama](https://ollama.com) (local, OpenAI-compatible) |
| TTS | [Edge-TTS](https://github.com/rany2/edge-tts) |
| YouTube Search | [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| Logging | [Loguru](https://github.com/Delgan/loguru) |

---

## 📄 License

MIT
