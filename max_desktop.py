import os
import pyttsx3
import psutil

# Voice Setup
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id) 

def speak(text):
    print(f"MAX: {text}")
    engine.say(text)
    engine.runAndWait()

def get_system_info():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    speak(f"System status: CPU usage {cpu} percent hai, aur RAM {memory} percent istemal ho rahi hai.")

speak("Hello Sheraz, I am online.")

# Main Loop
while True:
    command = input("\nType Command (status / shutdown / restart / stop): ").lower()
    
    if "status" in command:
        get_system_info()
        
    elif "shutdown" in command:
        speak("System shutdown ho raha hai.")
        os.system("shutdown /s /t 5")
        break
        
    elif "restart" in command:
        speak("System restart ho raha hai.")
        os.system("shutdown /r /t 5")
        break
            
    elif "stop" in command:
        speak("Goodbye, Sheraz!")
        break
        
    else:
        print("MAX: Command samajh nahi aayi.")