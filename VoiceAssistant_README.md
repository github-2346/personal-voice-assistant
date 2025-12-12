# Personal Voice Assistant

## Project Overview

This project implements a Python-based **Voice Assistant** capable of: -
Speech-to-text command recognition\
- Mapping commands to system actions\
- Opening applications\
- Performing web searches\
- Responding with text-to-speech

It uses `SpeechRecognition` for voice input and `pyttsx3` for offline
text‑to‑speech output.

## Features

-   Voice-based command input\
-   Open apps like Notepad, Calculator\
-   Search YouTube or Google\
-   Tell the current time\
-   Robust error handling\
-   Modular and easy to extend

## Folder Structure

    voice_assistant_project/
    │
    ├── voice_assistant.py
    ├── README.md
    └── requirements.txt

## How to Run

Open your terminal inside the project folder and run:

    python voice_assistant.py

Speak commands like: - "open google" - "open youtube" - "open notepad" -
"what is the time" - "search AI tools" - "exit"


## Requirements
SpeechRecognition pyttsx3 pyaudio

## Notes

-   Microphone is required for speech input.
-   Internet connection needed for Google SpeechRecognition API.
