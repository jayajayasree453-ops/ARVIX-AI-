
import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import pyttsx3
import os

# Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text: str):
    """Convert text into speech."""
    engine.say(text)
    engine.runAndWait()


def listen(duration: int = 5):
    """Record voice and convert it into text."""
    filename = "data/voice_input.wav"
    os.makedirs("data", exist_ok=True)

    try:
        sample_rate = 16000

        print("Listening... Speak now!")

        audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        sf.write(filename, audio, sample_rate)

        recognizer = sr.Recognizer()

        with sr.AudioFile(filename) as source:
            recorded_audio = recognizer.record(source)

        text = recognizer.recognize_google(
            recorded_audio,
            language="en-IN"
        )

        print("You said:", text)
        return text

    except sr.UnknownValueError:
        return "Sorry, I could not understand your voice."

    except sr.RequestError:
        return "Speech recognition service is unavailable."

    except Exception as error:
        return f"Voice error: {error}"
