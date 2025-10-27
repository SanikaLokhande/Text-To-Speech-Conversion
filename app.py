from flask import Flask, render_template, request, send_from_directory
import edge_tts
import uuid
import os
import asyncio

app = Flask(__name__)
AUDIO_DIR = "static/audio"

# Make sure audio directory exists
os.makedirs(AUDIO_DIR, exist_ok=True)

# Available voices (you can expand this list)
VOICE_OPTIONS = [
    {"name": "en-US-JennyNeural", "label": "English - Jenny"},
    {"name": "en-US-GuyNeural", "label": "English - Guy"},
    {"name": "en-GB-LibbyNeural", "label": "British - Libby"},
    {"name": "en-IN-NeerjaNeural", "label": "Indian - Neerja"}
]

@app.route('/')
def index():
    return render_template('index.html', voices=VOICE_OPTIONS, audio_url=None)

@app.route('/speak', methods=['POST'])
def speak():
    text = request.form.get('text')
    voice = request.form.get('voice')

    if not text or not voice:
        return render_template('index.html', voices=VOICE_OPTIONS, error="Please provide text and select a voice.", audio_url=None)

    filename = f"{uuid.uuid4()}.mp3"
    filepath = os.path.join(AUDIO_DIR, filename)

    async def generate_audio():
        tts = edge_tts.Communicate(text=text, voice=voice)
        await tts.save(filepath)

    asyncio.run(generate_audio())
    audio_url = f"/static/audio/{filename}"
    return render_template('index.html', voices=VOICE_OPTIONS, audio_url=audio_url)

if __name__ == '__main__':
    app.run(debug=True)
