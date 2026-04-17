import os
import time
from google import genai
from google.genai import errors as genai_errors
from dotenv import load_dotenv

load_dotenv()

_client = None
_chat = None

# Model fallback order: try each until one works
MODELS = [
    "gemini-2.0-flash-lite",       # Lightest quota usage
    "gemini-2.0-flash",            # Standard flash
    "gemini-2.5-flash",            # More capable
    "gemini-2.5-flash-lite",       # Lite fallback
]

SYSTEM_INSTRUCTION = (
    "You are Orbit, a smart and friendly personal voice assistant. "
    "Keep your responses concise, clear, and conversational since they will be read aloud. "
    "Avoid using markdown formatting, bullet points, or symbols in your responses. "
    "Speak naturally as if you are having a conversation."
)


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is not set. Please fill it in your .env file."
            )
        _client = genai.Client(api_key=api_key)
    return _client


def _create_chat(model: str):
    """Create a new chat session with the given model."""
    global _chat
    client = _get_client()
    _chat = client.chats.create(
        model=model,
        config={"system_instruction": SYSTEM_INSTRUCTION},
    )
    print(f"[LLM] Using model: {model}")
    return _chat


def _get_chat(model: str = MODELS[0]):
    global _chat
    if _chat is None:
        _chat = _create_chat(model)
    return _chat


def generate_response(prompt: str) -> str:
    """
    Send a prompt to Gemini and return the text response.
    Automatically retries with fallback models if quota is exceeded.
    """
    for model in MODELS:
        try:
            # Reset chat if switching models
            global _chat
            if _chat is None:
                _chat = _create_chat(model)

            response = _chat.send_message(prompt)
            return response.text.strip()

        except genai_errors.ClientError as e:
            error_str = str(e)
            if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
                print(f"[LLM] Quota exceeded for {model}, trying next model...")
                _chat = None  # Reset so next iteration creates a new chat
                continue
            elif "400" in error_str or "INVALID_ARGUMENT" in error_str:
                print(f"[LLM Error] Invalid API key or argument: {e}")
                return "My API key appears to be invalid. Please check your .env file."
            else:
                print(f"[LLM Error] {e}")
                return "I had trouble getting a response. Please try again."

        except Exception as e:
            print(f"[LLM Error] {e}")
            _chat = None
            return "I had an unexpected error. Please try again."

    # All models exhausted
    return (
        "I've hit the usage limit on all available models. "
        "Please wait a minute and try again, or check your Gemini API quota at ai.google.dev."
    )
