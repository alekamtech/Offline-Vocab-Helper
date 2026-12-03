# Offline English-to-Arabic Vocabulary Helper
**Developed by / تطوير:** Yahya Al-Ekam ([@alekamtech](https://github.com/alekamtech))

---

## نبذة عن المشروع وهدفه التعليمي
-أداة خفيفة تعمل **بدون إنترنت (100% Offline)** على نظام Windows، صُممت لمساعدتك على الترجمة وعلى تعلم و اكتساب اللغة الإنجليزية وتقوية مهارة الاستماع وبناء حصيلة لغوية حقيقية أثناء القراءة: **ترجمة صوتية تلقائية:** تنطق الكلمة الإنجليزية المظللة **مرتين متتاليتين** لتدريب الأذن وتقوية مهارة الاستماع، متبوعة بنطق **الترجمة العربية مرة واحدة** لترسيخ المعنى.
- **بناء مخزن كلمات شخصي (`my_words.csv`):** تحفظ كل كلمة جديدة تلقائياً دون تكرار لمراجعتها وتوظيفها في جمل والاستعداد للاختبارات.

### طريقة التحكم والاختصارات (الزر الضوئي Caps Lock)
- **Caps Lock مطفأة (OFF):** الأداة متوقفة وتعمل على جهازك بشكل طبيعي.
- **Caps Lock مضاءة (ON):** بمجرد تظليل أي كلمة إنجليزية (بالماوس أو لوحة اللمس) تُترجم وتُنطق وتُحفظ تلقائياً.

---

## About & Educational Goal
A lightweight **100% Offline** Windows tool designed to help learners acquire English vocabulary, strengthen listening skills, and build a personal word bank while reading:
- **Automatic Dual Audio:** Pronounces the selected English word **twice** (for listening practice) followed by **one Arabic translation**.
- **Personal Word Bank (`my_words.csv`):** Automatically logs new words without duplicates for later review, sentence building, and exam preparation.

### Controls & Shortcuts (Caps Lock Indicator)
- **Caps Lock OFF:** Tool is paused (normal PC mode).
- **Caps Lock ON:** Highlighting any English word automatically translates, speaks, and saves it.

---

## Installation & Setup / خطوات التثبيت والتشغيل

1. **Install Python 3 / تثبيت بايثون 3** (with `Add Python to PATH`).

2. **One-Click Setup / التثبيت التلقائي** (Double-click `install.bat` or run in CMD / انقر مرتين على `install.bat` أو نفّذ):

        pip install -r requirements.txt
        py setup_model.py

3. **Enable Arabic Voice (Optional) / تفعيل الصوت العربي في ويندوز (اختياري):**
   Download `Arabic (Saudi Arabia)` speech pack from Windows Settings, then run in CMD as Admin:

        reg copy "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices\Tokens\MSTTS_V110_arSA_NaayfM" "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\MSTTS_V110_arSA_NaayfM" /s /f

4. **Run Offline / تشغيل الأداة بدون إنترنت:**
   * **Option A (Easiest / الأسهل):** Double-click **`run.bat`** inside the project folder (you can right-click `run.bat` -> *Send to* -> *Desktop (create shortcut)* for quick access).
   * **Option B (Via Terminal / عبر الطرفية):** Open CMD **inside the project folder** (`Offline-Vocab-Helper`) and run:

        py word_helper.py

   *(Note: Always run the tool from the project folder or via `run.bat` so that your `my_words.csv` word bank stays saved in the same directory).*
