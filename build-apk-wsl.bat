@echo off
REM Windows'tan WSL2'de APK oluşturma scripti
REM Sistem yeniden başlatıldıktan sonra çalıştırın

echo APK olusturma basliyor...
echo.

REM WSL2'de script'i çalıştır
wsl bash -c "cd /mnt/c/Users/LENOVO/Desktop/proje && chmod +x build-apk.sh && ./build-apk.sh"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo APK basariyla olusturuldu!
    echo APK dosyasi: bin\ klasorunde
    pause
) else (
    echo.
    echo Hata: APK olusturulamadi!
    pause
)
