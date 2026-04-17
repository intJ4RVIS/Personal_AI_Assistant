"""
main.py — Orbit Personal Assistant
Entry point. Continuously listens for the wake word "orbit",
then activates to receive and handle a voice command.
"""

import time
from dotenv import load_dotenv

load_dotenv()

from audio import speak, listen
import task_manager

WAKE_WORD = "orbit"
WAKE_TIMEOUT = 3       # Seconds to wait for audio before looping again
COMMAND_TIMEOUT = 7    # Seconds to wait for a command after wake word


def wait_for_wake_word() -> bool:
    """
    Passively listen for the wake word.
    Returns True if the wake word was detected, False otherwise.
    """
    text = listen(timeout=WAKE_TIMEOUT, phrase_limit=5)
    if text and WAKE_WORD in text:
        return True
    return False


def handle_active_session():
    """
    Called after the wake word is detected.
    Greets the user, listens for a command, processes it, and speaks the response.
    """
    speak("mmm hmmm")
    command = listen(timeout=COMMAND_TIMEOUT, phrase_limit=15)

    if not command:
        speak("I didn't catch that. Just say Orbit whenever you need me.")
        return

    print(f"[Command received] {command}")
    response = task_manager.handle_command(command, speak, listen)

    if response is None:
        # None signals a stop/sleep command
        speak("Going to sleep. Say Orbit whenever you need me. Goodbye!")
        return None  # Propagate stop signal

    speak(response)
    return True  # Continue running


def main():
    print("=" * 50)
    print("  🌌  Orbit Personal Assistant  🌌")
    print("=" * 50)
    print(f'  Waiting for wake word: "{WAKE_WORD.upper()}"')
    print("  Press Ctrl+C to exit.\n")

    speak("Orbit is online. Say Orbit to wake me up.")

    running = True
    while running:
        try:
            if wait_for_wake_word():
                result = handle_active_session()
                if result is None:
                    running = False
            time.sleep(0.1)  # Small pause to reduce CPU usage

        except KeyboardInterrupt:
            print("\n[Shutting down...]")
            speak("Shutting down. Goodbye!")
            running = False
        except Exception as e:
            print(f"[Error] {e}")
            time.sleep(1)  # Brief pause before retrying


if __name__ == "__main__":
    main()
