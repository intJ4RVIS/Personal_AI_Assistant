"""
task_manager.py
Parses user commands and routes them to the appropriate task module or the LLM.
"""

from tasks import system_task, wiki_task, todo_task, email_task
import llm


# --- Keyword Maps ---
OPEN_TRIGGERS   = ["open ", "go to ", "launch ", "visit "]
PLAY_TRIGGERS   = ["play "]
WIKI_TRIGGERS   = ["tell me about", "who is", "what is", "wikipedia", "search for"]
EMAIL_TRIGGERS  = ["send email", "send an email", "email", "write an email"]
TODO_ADD        = ["add to my list", "add to list", "add to my to-do", "add to todo",
                   "remind me to", "remember to"]
TODO_READ       = ["read my list", "show my list", "what's on my list", "my to-do",
                   "my todo", "my tasks"]
TODO_CLEAR      = ["clear my list", "delete my list", "clear to-do", "clear todo"]
STOP_TRIGGERS   = ["stop", "quit", "exit", "goodbye", "bye", "shut down", "sleep"]
GREET_TRIGGERS  = ["hello", "hi orbit", "hey orbit", "what's up", "how are you"]


def _contains_any(command: str, triggers: list[str]) -> bool:
    return any(t in command for t in triggers)


def handle_command(command: str, speak_fn, listen_fn) -> str | None:
    """
    Route the command to the correct handler.
    Returns a response string, or None if the command is a stop signal.
    """
    cmd = command.lower().strip()

    # --- Stop / Sleep ---
    if _contains_any(cmd, STOP_TRIGGERS):
        return None  # Signal to main loop to stop

    # --- Greetings ---
    if _contains_any(cmd, GREET_TRIGGERS):
        return "Hey there! I'm Orbit, your personal assistant. How can I help you today?"

    # --- Open Website ---
    if _contains_any(cmd, OPEN_TRIGGERS):
        return system_task.open_website(cmd)

    # --- Play Music ---
    if _contains_any(cmd, PLAY_TRIGGERS):
        return system_task.play_music(cmd)

    # --- Wikipedia ---
    if _contains_any(cmd, WIKI_TRIGGERS):
        return wiki_task.get_wikipedia_summary(cmd)

    # --- Email ---
    if _contains_any(cmd, EMAIL_TRIGGERS):
        return email_task.handle_email_command(cmd, speak_fn, listen_fn)

    # --- To-Do: Read ---
    if _contains_any(cmd, TODO_READ):
        return todo_task.read_todos()

    # --- To-Do: Clear ---
    if _contains_any(cmd, TODO_CLEAR):
        return todo_task.clear_todos()

    # --- To-Do: Add (check add last, it's broad) ---
    if _contains_any(cmd, TODO_ADD) or cmd.startswith("add "):
        return todo_task.add_todo(cmd)

    # --- Fallback: Gemini LLM ---
    return llm.generate_response(cmd)
