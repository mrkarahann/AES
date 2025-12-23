@echo off
echo AES Uygulamasini .exe'ye donusturuluyor...
echo.

REM Sanal ortam olustur (opsiyonel)
if not exist "venv" (
    echo Sanal ortam olusturuluyor...
    python -m venv venv
)

REM Sanal ortami aktif et
call venv\Scripts\activate.bat

REM Gerekli paketleri yukle
echo Gerekli paketler yukleniyor...
pip install -r requirements.txt
pip install pyinstaller

REM .exe dosyasi olustur
echo.
echo .exe dosyasi olusturuluyor...
pyinstaller --onefile --console --name "AES_Sifreleme" aes_encryption.py

echo.
echo Islem tamamlandi!
echo .exe dosyasi 'dist' klasorunde bulunmaktadir.
echo.
pause

