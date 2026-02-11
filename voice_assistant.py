
import os
import json
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import pyttsx3
import webbrowser
from datetime import datetime

# Text-to-speech engine
engine = pyttsx3.init()
engine.say("Hello! I am your voice assistant.")
engine.runAndWait()

# Load Vosk model
model = Model("vosk-model/vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, 16000)

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def listen():
    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    ):
        print("Listening...")
        while True:
            data = q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                return result.get("text", "")

while True:
    command = listen()
    print("You said:", command)

    if "time" in command:
        time_now = datetime.now().strftime("%H:%M")
        engine.say(f"The time is {time_now}")
        engine.runAndWait()

    elif "youtube" in command:
        engine.say("Opening YouTube")
        engine.runAndWait()
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        engine.say("Opening Google")
        engine.runAndWait()
        webbrowser.open("https://google.com")

    elif "exit" in command or "stop" in command:
        engine.say("Goodbye")
        engine.runAndWait()
        break

    elif command != "":
        engine.say("I heard you")
        engine.runAndWait()
