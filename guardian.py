import os
import sys
import time
import subprocess
import requests
import json
from colorama import Fore, Style, init

# Init Colors
init(autoreset=True)

# --- ⚙️ CREDENTIALS ---
TELEGRAM_TOKEN = "8693683878:AAH-KHsTbwfn_qI5dYsziEOPZ-Po8KwdE8s"
CHAT_ID = "7641807938"
MY_PASSWORD = "alpha"

# --- 🛠️ AUTO-INSTALLER ENGINE ---
def install_requirements():
    print(Fore.CYAN + "[*] Checking System Requirements...")
    requirements = ["requests", "watchdog", "colorama", "psutil"]
    for lib in requirements:
        try:
            __import__(lib)
        except ImportError:
            print(Fore.YELLOW + f"[!] Installing {lib}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", lib])
    
    # Termux specific setup
    if os.path.exists("/data/data/com.termux"):
        print(Fore.CYAN + "[*] Setting up Termux API...")
        # Note: termux-api package must be installed via 'pkg install termux-api'
    
    # Create Folders
    folders = ["secure_files", ".system_backups"]
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(Fore.GREEN + f"[+] Created {folder}")

# --- 🛡️ PROTECTION CORE ---
def speak(text):
    if os.path.exists("/data/data/com.termux"):
        subprocess.run(["termux-tts-speak", text])
    else:
        print(Fore.MAGENTA + f"Voice Alert: {text}")

def send_intel(msg, photo_path=None):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": f"🚨 GUARDIAN ALERT: {msg}"})
    if photo_path and os.path.exists(photo_path):
        requests.post(f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendPhoto", 
                      data={'chat_id': CHAT_ID}, files={'photo': open(photo_path, 'rb')})

def get_voice():
    print(Fore.CYAN + "🎤 System is Listening for 'Alpha'...")
    try:
        result = subprocess.run(["termux-speech-to-text"], capture_output=True, text=True)
        return result.stdout.strip().lower()
    except:
        return input(Fore.WHITE + "Voice failed. Type Password: ").lower()

def login():
    os.system('clear')
    print(Fore.YELLOW + "====================================")
    print(Fore.WHITE + "      GUARDIAN AI v5.0 (GITHUB)     ")
    print(Fore.YELLOW + "====================================")
    speak("System locked. Authentication required.")
    
    attempts = 3
    while attempts > 0:
        print(Fore.WHITE + f"\nAttempts Left: {attempts}")
        input(Fore.CYAN + ">> Press [ENTER] to Speak Password...")
        
        captured = get_voice()
        print(Fore.WHITE + f"Captured: '{captured}'")

        if captured in [MY_PASSWORD, "alpha", "alfa", "alpa"]:
            print(Fore.GREEN + "\n[✔] ACCESS GRANTED")
            speak("Welcome back, Kulbir.")
            return True
        else:
            attempts -= 1
            print(Fore.RED + "[X] DENIED!")
            speak("Incorrect password.")
            
            if attempts == 0:
                print(Fore.RED + "\n[!] INTRUDER DETECTED!")
                photo = "intruder.jpg"
                if os.path.exists("/data/data/com.termux"):
                    subprocess.run(["termux-camera-photo", "-c", "1", photo])
                send_intel("Un-authorized access attempt blocked on Kulbir's system.", photo)
                return False
    return False

# --- 🚀 MAIN EXECUTION ---
if __name__ == "__main__":
    install_requirements() # Saare tools apne aap install honge
    if login():
        print(Fore.YELLOW + "\n[ GUARDIAN ENGINE: ACTIVE ]")
        print(Fore.GREEN + "Shield Status: ONLINE")
        try:
            while True:
                # File recovery/monitoring logic can be added here
                time.sleep(10)
        except KeyboardInterrupt:
            print(Fore.RED + "\nShutting down safely...")
    else:
        sys.exit()
