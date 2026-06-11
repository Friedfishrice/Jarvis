import pyttsx3
import speech_recognition as sr
import eel
from backend.features import openCommand
import time 

def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 174)
    engine.say(text)
    engine.runAndWait()

@eel.expose
def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        eel.DisplayMessage("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("Processing...")
            eel.DisplayMessage("Processing...")
            
            query = r.recognize_google(audio, language='en-in')
            print("You said:", query)
            eel.DisplayMessage(f"{query}")
            time.sleep(2)
            return query.lower()
            
        except sr.UnknownValueError:
            print("Could not understand audio")
            eel.DisplayMessage("Could not understand audio")
            return ""
        except sr.RequestError as e:
            print("Google API error:", e)
            eel.DisplayMessage("Error with speech service")
            return ""
        except Exception as e:
            print("Error:", e)
            return ""
@eel.expose
def allCommand():
    query = takecommand()
    print(query)
    if "open" in query:
        openCommand(query)
    elif " on youtube":
        from backend.features import play_youtube
        play_youtube(query)
    else:
        print("not run")
    eel.ShowHood()
