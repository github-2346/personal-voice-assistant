import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import sys

# Initialize Text-to-Speech

engine = pyttsx3.init()
engine.setProperty("rate", 165)    # speaking speed
engine.setProperty("volume", 1.0)  # volume

def speak(message):
    engine.say(message)
    engine.runAndWait()


# Recognize Voice Command

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio, language="en-IN")
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
        return ""
    except sr.RequestError:
        speak("Speech service is not available at the moment.")
        return ""


# Command Handling

def perform_action(command):
    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you today?")
    
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
    
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    
    elif "search" in command:
        speak("What do you want me to search?")
        query = listen()
        if query:
            speak(f"Searching for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")
    
    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")
    
    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc")
    
    elif "exit" in command or "quit" in command or "stop" in command:
        speak("Goodbye!")
        sys.exit()
    
    elif command.strip() == "":
        pass  # nothing to do
    
    else:
        speak("Sorry, I don't know how to do that yet.")


# Main Program Loop

def main():
    speak("Voice assistant activated. Say a command.")
    
    while True:
        command = listen()
        perform_action(command)


if __name__ == "__main__":
    main()
