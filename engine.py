import os
import threading
from gtts import gTTS
from playsound import playsound
import speech_recognition as sr

# Settings you can tweak
LANGUAGE = 'en'
ACCENT = 'com'  # 'co.uk' for British, 'com.au' for Aussie

def speak(text):
    """The 'Worker': Converts text to MP3 and plays it"""
    try:
        tts = gTTS(text=text, lang=LANGUAGE, tld=ACCENT,slow=False)
        filename = "voice_temp.mp3"
        tts.save(filename)
        
        print(f">>> {text}")
        playsound(filename)
        
        # Cleanup
        if os.path.exists(filename):
            os.remove(filename)
    except Exception as e:
        print(f"Voice Error: {e}")

# def speak_async(text):
#     """The 'Manager': Runs the worker in the background"""
#     threading.Thread(target=speak, args=(text,), daemon=True).start()

recognizer = sr.Recognizer()
def listen():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            query = recognizer.recognize_google(audio)
            print(f"You said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            print("Sorry, I couldn't understand that.")
            return ""
        except Exception as e:
            print(f"Listening Error: {e}")
            return ""
