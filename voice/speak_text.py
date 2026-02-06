import pyttsx3

def speak(text):
    try:
        engine = pyttsx3.init()

        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)

        voices = engine.getProperty('voices')
        if voices:
            engine.setProperty('voice', voices[0].id)

        print(f"Kay says: {text}")

        engine.say(text)
        engine.runAndWait()  
        engine.stop()

        #fully delete engine to prevent freeze
        del engine

    except Exception as e:
        print("TTS Error:", e)
