import tkinter as tk
from tkinter import scrolledtext
import threading
import speech_recognition as sr
import pyttsx3
import requests
import subprocess
from openai import OpenAI

import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ---------- CONFIG ----------
 # requires API key if OpenAI mode used
ai_mode = "llama"  # default mode

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
VSCODE_PATH = r"C:\Users\lovei\AppData\Local\Programs\Microsoft VS Code\Code.exe"

# ---------- TTS ----------
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    def run():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run, daemon=True).start()

# ---------- STATUS ----------
def update_status():
    if ai_mode == "openai":
        status_label.config(text="🌐 OPENAI MODE", fg="#0ea5e9")
    else:
        status_label.config(text="💻 LLAMA3 MODE", fg="#22c55e")

# ---------- CHAT ----------
def update_chat(text):
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, text + "\n")
    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)

# ---------- LLAMA3 ----------
def ask_llama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3:latest", "prompt": prompt, "stream": False},
            timeout=120
        )
        return response.json().get("response", "Llama error.")
    except:
        return "⚠️ Ollama not running."

# ---------- OPENAI ----------
def ask_openai(prompt):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )
        return response.output_text
    except:
        return "⚠️ OpenAI error."

# ---------- HYBRID ROUTER ----------
def ask_ai(prompt):
    if ai_mode == "openai":
        update_chat("🌐 Using OpenAI...")
        return ask_openai(prompt)
    else:
        update_chat("💻 Using Llama3...")
        return ask_llama(prompt)

# ---------- SPEECH ----------
def listen():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            update_chat("🎤 Listening...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
    except:
        return ""

    try:
        text = recognizer.recognize_google(audio)
        update_chat(f"You: {text}")
        return text.lower()
    except:
        return ""

# ---------- APP LAUNCHERS ----------
def open_chrome():
    try:
        subprocess.Popen(CHROME_PATH)
        update_chat("Jarvis: Opening Chrome")
        speak("Opening Chrome")
    except:
        update_chat("⚠️ Chrome path not found")

def open_vscode():
    try:
        subprocess.Popen(VSCODE_PATH)
        update_chat("Jarvis: Opening VS Code")
        speak("Opening VS Code")
    except:
        update_chat("⚠️ VS Code path not found")

# ---------- COMMAND HANDLER ----------
def handle_command(command):
    global ai_mode

    if "use openai" in command:
        ai_mode = "openai"
        update_status()
        update_chat("🌐 Switched to OpenAI mode")
        speak("OpenAI mode activated")
        return

    if "use offline" in command or "use llama" in command:
        ai_mode = "llama"
        update_status()
        update_chat("💻 Switched to Llama3 offline mode")
        speak("Offline mode activated")
        return

    if "open chrome" in command:
        open_chrome()
        return

    if "open code" in command or "open vs code" in command:
        open_vscode()
        return

    if "your name" in command:
        reply = "I am Jarvis, running on hybrid Llama3 mode."
    else:
        reply = ask_ai(command)

    update_chat(f"Jarvis: {reply}")
    speak(reply)

# ---------- VOICE LOOP ----------
running = False

def jarvis_loop():
    speak("Jarvis online. Llama3 mode active.")
    update_status()

    while running:
        command = listen()
        if command:
            handle_command(command)

# ---------- BUTTONS ----------
def start_jarvis():
    global running
    if not running:
        running = True
        threading.Thread(target=jarvis_loop, daemon=True).start()

def stop_jarvis():
    global running
    running = False
    update_chat("Jarvis stopped.")



# ---------- UI ----------
root = tk.Tk()
root.title("Jarvis Hybrid Llama3")
root.geometry("520x650")

title = tk.Label(root, text="JARVIS HYBRID (LLAMA3 FIRST)", font=("Arial", 16, "bold"))
title.pack(pady=10)

# 🔴 STATUS LABEL
status_label = tk.Label(root, text="", font=("Arial", 11, "bold"))
status_label.pack()

chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED)
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Start", width=12, command=start_jarvis, bg="green", fg="white").grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Stop", width=12, command=stop_jarvis, bg="red", fg="white").grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Open Chrome", width=12, command=open_chrome).grid(row=1, column=0, pady=5)
tk.Button(btn_frame, text="Open VS Code", width=12, command=open_vscode).grid(row=1, column=1, pady=5)

update_status()

root.mainloop()
