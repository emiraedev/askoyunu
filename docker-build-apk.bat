@echo off
echo ========================================
echo    ASK OYUNU - DOCKER APK BUILDER
echo ========================================
echo.

REM Docker kurulu mu kontrol et
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo HATA: Docker kurulu degil!
    echo Docker Desktop'i indirin: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo Docker bulundu, APK olusturuluyor...
echo.

REM Buildozer Docker container'i ile APK olustur
docker run --rm -v "%cd%":/home/user/hostcwd kivy/buildozer buildozer android debug

REM APK dosyasini kontrol et
if exist "bin\*.apk" (
    echo.
    echo ========================================
    echo   APK BASARIYLA OLUSTURULDU!
    echo   Konum: bin\ klasoru
    echo ========================================
    dir bin\*.apk
) else (
    echo.
    echo HATA: APK olusturulamadi!
    echo Loglari kontrol edin.
)

pause