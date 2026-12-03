@echo off
echo Installing required Python libraries...
pip install -r requirements.txt
echo Downloading offline translation model (English to Arabic)...
py setup_model.py
echo ==========================================
echo Setup finished! You can now run word_helper.py
pause
