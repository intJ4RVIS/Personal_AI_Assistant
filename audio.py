import pyttsx3
import speech_recognition as sr

# --- Text-to-Speech Engine Setup ---
engine = pyttsx3.init()
engine.setProperty('rate', 175)   # Speaking speed (words per minute)
engine.setProperty('volume', 1.0) # Volume: 0.0 to 1.0

# Try to set a nicer voice (female if available)
voices = engine.getProperty('voices')
for voice in voices:
    if 'zira' in voice.name.lower() or 'female' in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break


def speak(text: str) -> None:
    """Convert text to speech and play it."""
    print(f"[Orbit] {text}")
    engine.say(text)
    engine.runAndWait()


def listen(timeout: int = 5, phrase_limit: int = 10) -> str | None:
    """
    Listen to the microphone and return the recognized text (lowercase).
    Returns None if speech could not be recognized.
    """
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        print("[Listening...]")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
        except sr.WaitTimeoutError:
            return None

    try:
        text = recognizer.recognize_google(audio)
        print(f"[You said] {text}")
        return text.lower()
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        print(f"[Audio Error] Speech service error: {e}")
        return None
