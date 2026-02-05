import sounddevice as sd
import soundfile as sf
import numpy as np

SAMPLE_RATE = 16000
DURATION = 5   # seconds

print("Recording for 5 seconds... Speak clearly.")

audio = sd.rec(int(DURATION * SAMPLE_RATE),
               samplerate=SAMPLE_RATE,
               channels=1,
               dtype="float32")

sd.wait()

sf.write("test_mic.wav", audio, SAMPLE_RATE)

print("Saved as test_mic.wav. Playing back...")

data, rate = sf.read("test_mic.wav")
sd.play(data, rate)
sd.wait()

print("Done.")
