from voice.listen import listen_once
from voice.speak_text import speak

print("\nKay Voice Loop Started.\n")

while True:
    try:
        # 1. Listen from mic
        user_text = listen_once()

        if not user_text:
            continue

        print(f"You said: {user_text}")

        # 2. Speak back (for now just repeat)
        speak(f"You said {user_text}")

    except KeyboardInterrupt:
        print("\nExiting Kay.")
        break

    except Exception as e:
        print("Error:", e)
