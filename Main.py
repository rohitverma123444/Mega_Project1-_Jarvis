# Ultimate Continuous Listening Jarvis
import speech_recognition as sr
import pyttsx3
import webbrowser
import urllib.parse
import threading

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def handle_command(command):
    command = command.lower()
    
    if "play" in command:
        song = command.replace("play", "").strip()
        speak(f"Playing {song} on YouTube")
        webbrowser.open(f"https://www.youtube.com/results?search_query={urllib.parse.quote(song)}")
    
    elif "search" in command:
        query = command.replace("search", "").strip()
        speak(f"Searching {query} on Google")
        webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(query)}")
    
    elif "open" in command:
        site = command.replace("open", "").strip()
        if not site.startswith("http"):
            site = "https://www." + site.replace(" ", "") + ".com"
        speak(f"Opening {site}")
        webbrowser.open(site)
    
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        exit()
    
    else:
        speak("Sorry, I can't do that yet.")

def listen_continuous():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        speak("Hello! I am Jarvis. I am listening continuously.")
        while True:
            print("Listening...")
            try:
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                command = r.recognize_google(audio)
                print(f"You said: {command}")
                threading.Thread(target=handle_command, args=(command,)).start()
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except sr.RequestError:
                speak("Network error.")
                continue

# Start continuous listening
listen_continuous()
