import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import queue
import time

MODEL_SIZE = "small"
SAMPLE_RATE = 16000
DEVICE = "cuda"

SILENCE_THRESHOLD = 0.006
SILENCE_DURATION = 1.6

print("Loading Whisper model...")
model = WhisperModel(MODEL_SIZE, device=DEVICE, compute_type="float16")
print("Whisper ready.\n")

audio_queue = queue.Queue()

def audio_callback(indata):
    audio_queue.put(indata.copy())

def record_until_silence():
    print("Listening... Speak.")

    audio_buffer = []
    silence_start = None

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        callback=audio_callback,
    ):
        while True:
            chunk = audio_queue.get()
            volume = np.sqrt(np.mean(chunk**2))  # RMS loudness

            if volume > SILENCE_THRESHOLD:
                audio_buffer.append(chunk)
                silence_start = None
            else:
                if silence_start is None:
                    silence_start = time.time()
                elif time.time() - silence_start > SILENCE_DURATION:
                    break

    if not audio_buffer:
        return None

    return np.concatenate(audio_buffer, axis=0).flatten()


def listen_once():
    audio = record_until_silence()
    if audio is None:
        return None

    segments, _ = model.transcribe(
    audio,
    language="en",
    task="transcribe",
    beam_size=7,          # higher = more accurate
    best_of=2,
    vad_filter=True,
    temperature=0.0
)


    text = ""
    for seg in segments:
        text += seg.text

    return text.strip()

if __name__ == "__main__":
    while True:
        try:
            result = listen_once()
            if result:
                print(f"\nYou said: {result}\n")
        except KeyboardInterrupt:
            print("\nStopped.")
            break
