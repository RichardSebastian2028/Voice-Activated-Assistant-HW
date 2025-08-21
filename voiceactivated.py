import speech_recognition as sr
import pyttsx3
from datetime import datetime

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_audio(prompt=None):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        if prompt:
            speak(prompt)
        speak("🎤 Speak Now...")
        audio = r.listen(source)

        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("⚠️ Sorry, I did not understand that.")
        except sr.RequestError as e:
            print(f"⚠️ API Error: {e}")
    return ""

def get_name():
    name = get_audio("👋 What's your name?")
    if name:
        print(f"Your name is: {name}")
        speak(f"Nice to meet you, {name}!")
        return name
    else:
        speak("I didn’t catch your name, I’ll just call you friend.")
        return "friend"

def respond_to_command(command, user_name):
    if "hello" in command:
        speak(f"Hello {user_name}! How can I assist you today?")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The current time is {now}")
    elif "date" in command:
        today = datetime.now().strftime("%B %d, %Y")  # Example: August 21, 2025
        speak(f"Today's date is {today}")
    elif "day" in command:
        day = datetime.now().strftime("%A")  # Example: Thursday
        speak(f"Today is {day}")
    elif "your name" in command or "what is your name" in command:
        speak("I am your voice assistant created by Richard.")
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I am sorry, I can't help with that.")
    return True

def main():
    speak("✅ Voice assistant activated. How can I help you?")
    user_name = get_name() 

    while True:
        command = get_audio()
        if command and not respond_to_command(command, user_name):
            break

if __name__ == "__main__":
    main()
