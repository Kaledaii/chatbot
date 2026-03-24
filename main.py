from engine import speak, listen
from ollama import get_ai_response

def main():
    speak("Luna is online. What's on your mind, darling?")

    while True:
        command = listen()

        if not command:
            continue

        command = command.lower().strip()

        if "goodbye" in command or "stop" in command:
            speak("I'll be waiting for you. Goodbye!")
            break

        try:
            # Send the voice text to the AI Brain
            ai_reply = get_ai_response(command)  # Example input
            
            
            speak(ai_reply)
        except Exception as e:
            speak("Oops, something went wrong. Try again.")
            print("Error:", e)

if __name__ == "__main__":
    main()