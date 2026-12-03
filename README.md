# Offline English-to-Arabic Vocabulary Helper
**Developed by /  ÿÊÌ—:** Yahya Al-Ekam

---

## ‰»–… ⁄‰ «·„‘—Ê⁄ ÊÂœ›Â «· ⁄·Ì„Ì
√œ«… Œ›Ì›…  ⁄„· **»œÊ‰ ≈‰ —‰  (100% Offline)** ⁄·Ï ‰Ÿ«„ Windows° ’ı„„  ·„”«⁄œ… «·„ ⁄·„Ì‰ ⁄·Ï «ﬂ ”«» «··€… «·≈‰Ã·Ì“Ì… Ê ﬁÊÌ… „Â«—… «·«” „«⁄ Ê»‰«¡ Õ’Ì·… ·€ÊÌ… ÕﬁÌﬁÌ… √À‰«¡ «·ﬁ—«¡…:
* ** —Ã„… ’Ê Ì…  ·ﬁ«∆Ì…:**  ‰ÿﬁ «·ﬂ·„… «·≈‰Ã·Ì“Ì… «·„Ÿ··… **„— Ì‰ „  «·Ì Ì‰** · œ—Ì» «·√–‰ Ê ﬁÊÌ… „Â«—… «·«” „«⁄° „ »Ê⁄… »‰ÿﬁ **«· —Ã„… «·⁄—»Ì… „—… Ê«Õœ…** · —”ÌŒ «·„⁄‰Ï.
* **»‰«¡ „Œ“‰ ﬂ·„«  ‘Œ’Ì (`my_words.csv`):**  Õ›Ÿ ﬂ· ﬂ·„… ÃœÌœ…  ·ﬁ«∆Ì« œÊ‰  ﬂ—«— ·„—«Ã⁄ Â« Ê ÊŸÌ›Â« ›Ì Ã„· Ê«·«” ⁄œ«œ ··«Œ »«—« .

### ÿ—Ìﬁ… «· Õﬂ„ Ê«·«Œ ’«—«  («·“— «·÷Ê∆Ì Caps Lock)
* **Caps Lock „ÿ›√… (OFF):** «·√œ«… „ Êﬁ›… Ê ⁄„· ⁄·Ï ÃÂ«“ﬂ »‘ﬂ· ÿ»Ì⁄Ì.
* **Caps Lock „÷«¡… (ON):** »„Ã—œ  Ÿ·Ì· √Ì ﬂ·„… ≈‰Ã·Ì“Ì… (»«·„«Ê” √Ê ·ÊÕ… «··„”)  ı —Ã„ Ê ı‰ÿﬁ Ê ıÕ›Ÿ  ·ﬁ«∆Ì«.

---

## About & Educational Goal
A lightweight **100% Offline** Windows tool designed to help learners acquire English vocabulary, strengthen listening skills, and build a personal word bank while reading:
* **Automatic Dual Audio:** Pronounces the selected English word **twice** (for listening practice) followed by **one Arabic translation**.
* **Personal Word Bank (`my_words.csv`):** Automatically logs new words without duplicates for later review, sentence building, and exam preparation.

### Controls & Shortcuts (Caps Lock Indicator)
* **Caps Lock OFF:** Tool is paused (normal PC mode).
* **Caps Lock ON:** Highlighting any English word automatically translates, speaks, and saves it.

---

## Installation & Setup / ŒÿÊ«  «· À»Ì  Ê«· ‘€Ì·

1. **Install Python 3 /  À»Ì  »«ÌÀÊ‰ 3** (with `Add Python to PATH`).

2. **One-Click Setup / «· À»Ì  «· ·ﬁ«∆Ì** (Double-click `install.bat` or run in CMD / «‰ﬁ— „— Ì‰ ⁄·Ï `install.bat` √Ê ‰›¯–):

    pip install -r requirements.txt
    py setup_model.py

3. **Enable Arabic Voice (Optional) /  ›⁄Ì· «·’Ê  «·⁄—»Ì ›Ì ÊÌ‰œÊ“ («Œ Ì«—Ì):**
   Download `Arabic (Saudi Arabia)` speech pack from Windows Settings, then run in CMD as Admin:

    reg copy "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices\Tokens\MSTTS_V110_arSA_NaayfM" "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\MSTTS_V110_arSA_NaayfM" /s /f

4. **Run Offline /  ‘€Ì· «·√œ«… »œÊ‰ ≈‰ —‰ :**
   * **Option A (Easiest / «·√”Â·):** Double-click **`run.bat`** inside the project folder (you can right-click `run.bat` -> *Send to* -> *Desktop (create shortcut)* for quick access).
   * **Option B (Via Terminal / ⁄»— «·ÿ—›Ì…):** Open CMD **inside the project folder** (`Offline-Vocab-Helper`) and run:

    py word_helper.py

   *(Note: Always run the tool from the project folder or via `run.bat` so that your `my_words.csv` word bank stays saved in the same directory).*