import customtkinter as ctk
import os
import pyttsx3
import psutil
import threading

# Voice Setup
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# GUI Setup
ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.geometry("400x450")
app.title("MAX AI Assistant")

def get_system_info():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    info = f"CPU: {cpu}% | RAM: {memory}%"
    text_area.insert("0.0", f"MAX: System status - {info}\n")
    speak(f"CPU usage {cpu} percent hai, aur RAM {memory} percent istemal ho rahi hai.")

def handle_command(cmd):
    if "status" in cmd:
        threading.Thread(target=get_system_info).start()
    elif "shutdown" in cmd:
        speak("System shutdown ho raha hai.")
        os.system("shutdown /s /t 5")
    elif "restart" in cmd:
        speak("System restart ho raha hai.")
        os.system("shutdown /r /t 5")
    elif "stop" in cmd:
        app.destroy()

# UI Elements
label = ctk.CTkLabel(app, text="MAX AI Assistant", font=("Arial", 20, "bold"))
label.pack(pady=20)

text_area = ctk.CTkTextbox(app, width=300, height=150)
text_area.pack(pady=10)

# Buttons
btn_status = ctk.CTkButton(app, text="Check Status", command=lambda: handle_command("status"))
btn_status.pack(pady=10)

btn_shutdown = ctk.CTkButton(app, text="Shutdown", fg_color="red", command=lambda: handle_command("shutdown"))
btn_shutdown.pack(pady=10)

app.mainloop()