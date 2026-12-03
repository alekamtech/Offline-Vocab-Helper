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


def load_direct_ctranslate_engine():
    # الوصول المباشر إلى محرك CTranslate2 وقطع (SentencePiece) المحليين دون استخدام Stanza
    installed_languages = argostranslate.translate.get_installed_languages()
    en_lang = next((lang for lang in installed_languages if lang.code == "en"), None)
    ar_lang = next((lang for lang in installed_languages if lang.code == "ar"), None)
    if not (en_lang and ar_lang):
        return None

    translation_obj = en_lang.get_translation(ar_lang)
    if not translation_obj:
        return None

    # استخراج المترجم الداخلي (CachedTranslation -> PackageTranslation)
    pkg_trans = getattr(translation_obj, "underlying", translation_obj)
    return pkg_trans


direct_translator = load_direct_ctranslate_engine()


def translate_offline_direct(word):
    # الوصول لمسار الحزمة المحلية واستخدام CTranslate2 + SentencePiece مباشرة
    pkg = direct_translator.pkg
    model_path = str(pkg.package_path / "model")
    sp_model_path = str(pkg.package_path / "sentencepiece.model")

    import ctranslate2
    import sentencepiece as spm

    sp = spm.SentencePieceProcessor(model_file=sp_model_path)
    translator = ctranslate2.Translator(model_path, device="cpu")

    tokens = sp.encode(word, out_type=str)
    results = translator.translate_batch([tokens])
    translated_tokens = results[0].hypotheses[0]
    return sp.decode(translated_tokens)


# تهيئة المترجم المباشر مرة واحدة في الذاكرة عند بدء التشغيل لسرعة فائقة
_sp_processor = None
_ct2_translator = None

if direct_translator and hasattr(direct_translator, "pkg"):
    import ctranslate2
    import sentencepiece as spm
    _pkg_path = direct_translator.pkg.package_path
    _sp_processor = spm.SentencePieceProcessor(model_file=str(_pkg_path / "sentencepiece.model"))
    _ct2_translator = ctranslate2.Translator(str(_pkg_path / "model"), device="cpu")


def fast_offline_translate(word):
    if _sp_processor and _ct2_translator:
        tokens = _sp_processor.encode(word, out_type=str)
        results = _ct2_translator.translate_batch([tokens])
        return _sp_processor.decode(results[0].hypotheses[0])
    return direct_translator.translate(word)


def is_capslock_on():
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

    if word.lower() == last_auto_word.lower():
        return
    last_auto_word = word

    if not direct_translator:
        print("[ERROR]: Offline translation model (en -> ar) not found!")
        return

    try:
        translation = fast_offline_translate(word)

        if not is_word_saved(word):
            with open(STORAGE_FILE, mode="a", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow([word, translation])
            print(f"[SAVED] {word} -> {translation}")
        else:
            print(f"[EXISTS] {word} -> {translation}")

        speak_system(word, translation)

    except Exception as e:
        print("[ERROR]:", e)


def on_click(x, y, button, pressed):
    if not pressed and button == mouse.Button.left:
        if is_capslock_on():
            threading.Thread(target=capture_and_process, daemon=True).start()


if not direct_translator:
    print("[WARNING]: Language pack (en -> ar) is missing! Run setup_model.py first.")

print("Offline Vocabulary Tool is READY (Caps Lock Mode Only)!")
print("- Caps Lock OFF : Normal mode (Tool paused).")
print("- Caps Lock ON  : Select any word to translate, save & speak.")

with mouse.Listener(on_click=on_click) as listener:
    listener.join()
