# 🧠 Therapeutic Companion

An emotion-aware AI mental health assistant with voice + text support.
Gradio has been replaced with a custom dark-theme web UI served by Flask.

---

## Project Structure

```
therapeutic-companion/
├── app.py              ← Flask backend (API routes + serves frontend)
├── ai_engine.py        ← Gemini AI response generation
├── sentiment.py        ← VADER sentiment analysis
├── config.py           ← Config & env vars
├── requirements.txt    ← Python dependencies
├── .env.example        ← Copy to .env and fill in your key
└── static/
    └── index.html      ← Custom frontend UI
```

---

## Setup

### 1. Clone / navigate to project folder
```bash
cd therapeutic-companion
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variable
```bash
cp .env.example .env
# Edit .env and add your Gemini API key
```

### 5. Run
```bash
python app.py
```

Open **http://localhost:5000** in your browser.

---

## API Endpoints

| Method | Endpoint           | Description                        |
|--------|--------------------|------------------------------------|
| GET    | `/`                | Serves the frontend UI             |
| POST   | `/api/chat/text`   | Send text message, get AI reply    |
| POST   | `/api/chat/voice`  | Send audio file, get AI reply      |
| GET    | `/api/audio/<id>`  | Stream TTS audio response          |

### POST `/api/chat/text`
```json
Request:  { "message": "I feel anxious today", "voice": true }
Response: { "reply": "...", "sentiment": "Negative", "audio_url": "/api/audio/reply_xxx.mp3" }
```

### POST `/api/chat/voice`
```json
Request:  multipart/form-data  { audio: <file>, voice: "true" }
Response: { "transcript": "...", "reply": "...", "sentiment": "...", "audio_url": "..." }
```

---

## Tech Stack

- **Backend**: Python, Flask, Flask-CORS
- **AI**: Google Gemini 2.0 Flash
- **Sentiment**: VADER (vaderSentiment)
- **Speech-to-Text**: Faster-Whisper (tiny model, CPU)
- **Text-to-Speech**: gTTS
- **Frontend**: Vanilla HTML/CSS/JS (custom dark UI)
