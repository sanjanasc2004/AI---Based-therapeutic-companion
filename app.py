import os
import uuid
import tempfile
from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_cors import CORS
from gtts import gTTS
from faster_whisper import WhisperModel

# Import your custom logic
from ai_engine import generate_reply
from sentiment import analyze_sentiment

app = Flask(__name__, static_folder='static')
CORS(app, resources={r"/api/*": {"origins": "*"}})

# ✅ Initialize Whisper once at startup (using 'tiny' for speed on Mac)
print("Loading Whisper model...")
whisper_model = WhisperModel("tiny", device="cpu", compute_type="int8", cpu_threads=4)

# ✅ Setup Audio Directory
AUDIO_DIR = os.path.join(os.getcwd(), "temp_audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

def text_to_speech(text):
    """Convert AI reply to MP3 and return the filename."""
    try:
        filename = f"reply_{uuid.uuid4().hex}.mp3"
        filepath = os.path.join(AUDIO_DIR, filename)
        tts = gTTS(text)
        tts.save(filepath)
        return filename
    except Exception as e:
        print(f"TTS Error: {e}")
        return None

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/chat/text', methods=['POST'])
def chat_text():
    try:
        data = request.json
        message = data.get("message", "")
        voice_enabled = data.get("voice", True)
        
        sentiment = analyze_sentiment(message)
        reply = generate_reply(message, sentiment)
        
        audio_url = None
        if voice_enabled:
            audio_file = text_to_speech(reply)
            if audio_file:
                audio_url = f"/api/audio/{audio_file}"
        
        return jsonify({
            "reply": reply,
            "sentiment": sentiment,
            "audio_url": audio_url
        })
    except Exception as e:
        print(f"Text Chat Error: {e}")
        return jsonify({"reply": "Error processing text."}), 500

@app.route('/api/chat/voice', methods=['POST'])
def chat_voice():
    try:
        if 'audio' not in request.files:
            return jsonify({"error": "No audio file"}), 400
        
        audio_file = request.files['audio']
        voice_enabled = request.form.get("voice", "true").lower() == "true"

        # Save the uploaded webm file
        tmp_filename = f"upload_{uuid.uuid4().hex}.webm"
        tmp_path = os.path.join(AUDIO_DIR, tmp_filename)
        audio_file.save(tmp_path)

        # 1. Transcribe (Speech to Text)
        segments, _ = whisper_model.transcribe(tmp_path)
        transcript = " ".join(seg.text for seg in segments).strip()
        
        if not transcript:
            return jsonify({"reply": "I couldn't quite hear you. Could you try again?"}), 400

        # 2. Process AI logic
        sentiment = analyze_sentiment(transcript)
        reply = generate_reply(transcript, sentiment)

        # 3. Generate TTS if enabled
        audio_url = None
        if voice_enabled:
            audio_out = text_to_speech(reply)
            if audio_out:
                audio_url = f"/api/audio/{audio_out}"

        # Cleanup the uploaded file
        os.remove(tmp_path)

        return jsonify({
            "transcript": transcript,
            "reply": reply,
            "sentiment": sentiment,
            "audio_url": audio_url
        })
    except Exception as e:
        print(f"Voice Chat Error: {e}")
        return jsonify({"reply": "Error processing voice."}), 500

@app.route('/api/audio/<filename>')
def serve_audio(filename):
    """Serve the generated MP3 files."""
    return send_from_directory(AUDIO_DIR, filename)

if __name__ == "__main__":
    # Cleanup old audio files on start
    for f in os.listdir(AUDIO_DIR):
        if f.endswith(".mp3") or f.endswith(".webm"):
            try: os.remove(os.path.join(AUDIO_DIR, f))
            except: pass
            
    print("Therapeutic Companion Backend Running on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)