<div align="center">

# 🌌 Orbit — Personal Voice Assistant

**A modular, voice-controlled AI assistant that wakes when you call its name.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini%20API-2.0%20Flash-orange?style=for-the-badge&logo=google&logoColor=white)
![SpeechRecognition](https://img.shields.io/badge/SpeechRecognition-3.10.4-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

</div>

---

## 📖 Overview

**Orbit** is a voice-controlled personal assistant built with Python. Just say **"Orbit"** to wake it up, then speak your command. It handles a wide range of tasks — from opening websites and playing music to fetching Wikipedia summaries, managing your to-do list, sending emails, and answering general questions using the **Google Gemini AI**.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎙️ **Wake Word Detection** | Continuously listens for the keyword `"Orbit"` to activate |
| 🤖 **AI Conversations** | Uses Google Gemini 2.0 Flash for natural, conversational responses |
| 🌐 **Open Websites** | Launch YouTube, GitHub, Gmail, Maps, Instagram, and more by voice |
| 🎵 **Play Music** | Searches and plays any song or artist on YouTube |
| 📚 **Wikipedia Lookup** | Fetches concise 2-sentence summaries on any topic |
| ✉️ **Send Emails** | Composes and sends emails via voice using Gmail SMTP |
| ✅ **To-Do List** | Add, read, and clear a local to-do list — all by voice |
| 🔊 **Text-to-Speech** | Speaks back responses naturally using `pyttsx3` |

---

## 🗂️ Project Structure

```
orbit/
│
├── main.py              # Entry point — wake word detection loop
├── audio.py             # Text-to-Speech & Speech-to-Text engine
├── llm.py               # Google Gemini API integration
├── task_manager.py      # Routes voice commands to the right handler
│
├── tasks/
│   ├── __init__.py      # Package initializer
│   ├── system_task.py   # Open websites & play music on YouTube
│   ├── wiki_task.py     # Wikipedia summary fetcher
│   ├── email_task.py    # Email composer & sender via smtplib
│   └── todo_task.py     # Local to-do list manager (JSON)
│
├── .env                 # Your private credentials (DO NOT share)
├── .env.example         # Template for .env
├── requirements.txt     # Python dependencies
├── start_orbit.bat      # Windows one-click launcher
└── README.md
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.10+** | Core language |
| **SpeechRecognition** | Microphone input → text (via Google Speech API) |
| **pyttsx3** | Text → Speech (offline TTS engine) |
| **google-genai** | Gemini 2.0 Flash LLM for AI responses |
| **smtplib** | Sending emails via Gmail SMTP |
| **wikipedia** | Fetching Wikipedia article summaries |
| **python-dotenv** | Secure environment variable management |
| **pyaudio** | Microphone audio capture |

---

## ⚙️ Setup & Installation

### 1. Clone or Download the Project

```bash
git clone https://github.com/yourusername/orbit.git
cd orbit
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

```bash
# Windows
.\venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Copy the example file and fill in your credentials:

```bash
copy .env.example .env
```

Then open `.env` and fill in your values:

```env
GEMINI_API_KEY=your_gemini_api_key_here
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password_here
```

> **Get your Gemini API key:** https://aistudio.google.com/app/apikey
>
> **Get a Gmail App Password:** https://myaccount.google.com/apppasswords
> *(Use an App Password — NOT your real Gmail password)*

---

## 🚀 Running Orbit

### Option 1 — Double-Click (Windows)

Simply double-click **`start_orbit.bat`** in the project folder.

### Option 2 — Terminal

```bash
# Activate the virtual environment first
.\venv\Scripts\activate

# Run Orbit
python main.py
```

You'll see:

```
==================================================
  🌌  Orbit Personal Assistant  🌌
==================================================
  Waiting for wake word: "ORBIT"
  Press Ctrl+C to exit.
```

---

## 🗣️ Voice Commands

Say **"Orbit"** first to wake the assistant, then speak your command:

### 🌐 Open Websites
```
"Open YouTube"
"Open GitHub"
"Open Gmail"
"Open Google Maps"
"Open Netflix"
```

### 🎵 Play Music
```
"Play Bohemian Rhapsody"
"Play lofi study music"
"Play Arijit Singh"
```

### 📚 Wikipedia
```
"Tell me about black holes"
"Who is Elon Musk"
"What is quantum computing"
"Wikipedia artificial intelligence"
```

### ✉️ Send Email
```
"Send an email"
"Write an email"
```
*(Orbit will interactively ask for recipient, subject, and message)*

### ✅ To-Do List
```
"Add buy groceries to my list"
"Remind me to study for exams"
"Read my list"
"Clear my list"
```

### 🤖 AI Questions (via Gemini)
```
"What's the capital of Japan?"
"Explain machine learning in simple terms"
"Write a Python function to sort a list"
"What are the benefits of meditation?"
```

### 🛑 Stop / Sleep
```
"Goodbye"
"Stop"
"Sleep"
"Exit"
```

---

## 🔐 Security Notes

- **Never commit your `.env` file** to version control. It is already listed in `.gitignore` (add it if not present).
- Use a **Gmail App Password** instead of your real account password for email functionality.
- Your Gemini API key should be kept private.

---

## 🐛 Troubleshooting

| Problem | Solution |
|---|---|
| `GEMINI_API_KEY not set` | Ensure your `.env` file exists and has the key filled in |
| Microphone not detected | Check your system's default microphone settings |
| Speech not recognized | Speak clearly and ensure you have an active internet connection (Google STT requires it) |
| Email authentication error | Use a Gmail **App Password**, not your regular Gmail password |
| `PyAudio` install error | On Windows, `pyaudio` is pre-compiled in `requirements.txt`. On Linux, run `sudo apt-get install portaudio19-dev` first |

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it.

---

<div align="center">

Made with ❤️ · Powered by **Google Gemini AI**

</div>
