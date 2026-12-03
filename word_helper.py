import time
import csv
import os
import re
import ctypes
import subprocess
import threading
import pyperclip
from pynput import mouse
import argostranslate.translate

STORAGE_FILE = "my_words.csv"
last_run = 0
last_auto_word = ""

user32 = ctypes.WinDLL("user32.dll")

def is_capslock_on():
    # فحص حالة لمبة Caps Lock (1 = مضاءة، 0 = مطفأة)
    return bool(user32.GetKeyState(0x14) & 1)

def send_ctrl_c_native():
    VK_CONTROL = 0x11
    VK_C = 0x43
    KEYEVENTF_KEYUP = 0x0002

    user32.keybd_event(VK_CONTROL, 0, 0, 0)
    time.sleep(0.03)
    user32.keybd_event(VK_C, 0, 0, 0)
    time.sleep(0.03)
    user32.keybd_event(VK_C, 0, KEYEVENTF_KEYUP, 0)
    time.sleep(0.03)
    user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

def is_word_saved(word):
    if not os.path.exists(STORAGE_FILE):
        return False
    target = word.lower()
    with open(STORAGE_FILE, mode="r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        for row in reader:
            if row and row[0].strip().lower() == target:
                return True
    return False

def is_valid_english_term(text):
    if not text or len(text) > 35 or len(text.split()) > 3:
        return False
    if not re.match(r'^[a-zA-Z\s\-]+$', text):
        return False
    return True

def speak_system(en_word, ar_word):
    en_clean = en_word.replace("'", "").replace('"', '')
    ar_clean = ar_word.replace("'", "").replace('"', '')

    ps_script = f"""
    Add-Type -AssemblyName System.Speech
    $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $synth.Volume = 100
    $synth.Rate = 1

    $enVoice = $synth.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -like 'en-*' }} | Select-Object -First 1
    if ($enVoice) {{ $synth.SelectVoice($enVoice.VoiceInfo.Name) }}
    $synth.Speak('{en_clean}')
    Start-Sleep -Milliseconds 300
    $synth.Speak('{en_clean}')

    $arVoice = $synth.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -like 'ar-*' }} | Select-Object -First 1
    if ($arVoice) {{
        $synth.SelectVoice($arVoice.VoiceInfo.Name)
        $synth.Speak('{ar_clean}')
    }}
    """
    startupinfo = subprocess.STARTUPINFO()
    startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], startupinfo=startupinfo)

def capture_and_process():
    global last_run, last_auto_word
    if time.time() - last_run < 1.2:
        return
    last_run = time.time()

    old_clipboard = pyperclip.paste()

    time.sleep(0.15)
    pyperclip.copy("")
    time.sleep(0.05)
    send_ctrl_c_native()
    time.sleep(0.2)
    word = pyperclip.paste().strip()

    pyperclip.copy(old_clipboard)

    if not is_valid_english_term(word):
        return

    # تجاهل إعادة نطق نفس الكلمة إذا بقيت مظللة
    if word.lower() == last_auto_word.lower():
        return
    last_auto_word = word

    try:
        translation = argostranslate.translate.translate(word, "en", "ar")
        
        if not is_word_saved(word):
            with open(STORAGE_FILE, mode="a", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow([word, translation])
            print(f"[SAVED] {word}")
        else:
            print(f"[EXISTS] {word}")

        speak_system(word, translation)

    except Exception as e:
        print("[ERROR]:", e)

def on_click(x, y, button, pressed):
    # يعمل فقط عند إفلات زر التحديد الأيسر (سحب أو نقر مزدوج) بشرط أن تكون لمبة Caps Lock مضاءة
    if not pressed and button == mouse.Button.left:
        if is_capslock_on():
            threading.Thread(target=capture_and_process, daemon=True).start()

print("Offline Vocabulary Tool is READY (Caps Lock Mode Only)!")
print("- Caps Lock OFF : Normal mode (Tool paused).")
print("- Caps Lock ON  : Select any word to translate, save & speak.")

with mouse.Listener(on_click=on_click) as listener:
    listener.join()