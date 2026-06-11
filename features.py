import re
from playsound import playsound
import eel
import speech_recognition as sr
from backend.config import ASSISTANT_NAME
import pyttsx3
import os
import pywhatkit as kit
import webbrowser  
import sqlite3  


conn = sqlite3.connect('jarvis.db')  
cursor = conn.cursor()

def speak(text):
    try:
        engine = pyttsx3.init('sapi5')
        voices = engine.getProperty('voices')
        if len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
        engine.setProperty('rate', 174)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")


@eel.expose
def playAssistantSound():
    try:
        music_dir = os.path.join("frontend", "assets", "audio", "www_assets_audio_start_sound.mp3")
        if os.path.exists(music_dir):
            playsound(music_dir)
        else:
            print(f"Audio file not found: {music_dir}")
    except Exception as e:
        print(f"Error playing assistant sound: {e}")

def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("open", "")
    query = query.lower()  
    
    app_name = query.strip()

    if app_name:
        try:
            # Database operation for system commands
            cursor.execute(
                'SELECT path FROM sys_command WHERE name = ?', (app_name,))
            results = cursor.fetchall()

            if results:
                speak(f"Opening {app_name}")
                os.startfile(results[0][0])
            else:
                # Database operation for web commands
                cursor.execute(
                    'SELECT url FROM web_command WHERE name = ?', (app_name,))
                results = cursor.fetchall()
                
                if results:
                    speak(f"Opening {app_name}")
                    webbrowser.open(results[0][0])
                else:
                    # Try to open directly
                    speak(f"Opening {app_name}")
                    try:
                        os.system(f'start {app_name}')
                    except Exception as e:
                        speak("Application not found")
                        print(f"Error: {e}")
        except Exception as e:
            speak("Something went wrong")
            print(f"Database error: {e}")

def play_youtube(query):
    search_term = extract_yt_term(query)
    if search_term:
        speak(f"Playing {search_term} on YouTube")
        try:
            kit.playonyt(search_term)
        except Exception as e:
            speak("Error playing YouTube video")
            print(f"YouTube error: {e}")
    else:
        speak("I couldn't understand what to play on YouTube")

def extract_yt_term(command):
    patterns = [
        r'play\s+(.*?)\s+on\s+youtube',
        r'play\s+(.*?)\s+in\s+youtube',
        r'youtube\s+(.*?)$'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, command, re.IGNORECASE)
        if match:
            return match.group(1).strip()
    return None