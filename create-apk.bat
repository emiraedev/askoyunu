@echo off
echo ========================================
echo    ASK OYUNU - APK OLUSTURUCU
echo ========================================
echo.

REM Cordova kurulumunu kontrol et
where cordova >nul 2>nul
if %errorlevel% neq 0 (
    echo Cordova kuruluyor...
    npm install -g cordova
)

REM Android SDK kontrol
if not exist "%ANDROID_HOME%" (
    echo UYARI: Android SDK bulunamadi!
    echo Android Studio'yu kurun ve ANDROID_HOME degiskenini ayarlayin.
    echo Ornek: set ANDROID_HOME=C:\Users\%USERNAME%\AppData\Local\Android\Sdk
    pause
    exit /b 1
)

REM Proje dizini olustur
if exist "askoyunu-app" rmdir /s /q "askoyunu-app"
cordova create askoyunu-app com.askoyunu.game "Ask Oyunu"
cd askoyunu-app

REM Android platformu ekle
cordova platform add android

REM HTML dosyasini kopyala
copy "..\askoyunu.html" "www\index.html"

REM config.xml'i guncelle
echo ^<?xml version='1.0' encoding='utf-8'?^> > config.xml
echo ^<widget id="com.askoyunu.game" version="1.0.0" xmlns="http://www.w3.org/ns/widgets" xmlns:cdv="http://cordova.apache.org/ns/1.0"^> >> config.xml
echo     ^<name^>Ask Oyunu^</name^> >> config.xml
echo     ^<description^>Ezgi ve Emir icin ozel balon patlatma oyunu^</description^> >> config.xml
echo     ^<author email="dev@askoyunu.com" href="http://askoyunu.com"^>Ask Oyunu Team^</author^> >> config.xml
echo     ^<content src="index.html" /^> >> config.xml
echo     ^<access origin="*" /^> >> config.xml
echo     ^<allow-intent href="http://*/*" /^> >> config.xml
echo     ^<allow-intent href="https://*/*" /^> >> config.xml
echo     ^<platform name="android"^> >> config.xml
echo         ^<allow-intent href="market:*" /^> >> config.xml
echo         ^<preference name="Orientation" value="portrait" /^> >> config.xml
echo         ^<preference name="Fullscreen" value="true" /^> >> config.xml
echo     ^</platform^> >> config.xml
echo ^</widget^> >> config.xml

REM APK olustur
echo.
echo APK olusturuluyor...
cordova build android

REM APK'yi ana dizine kopyala
if exist "platforms\android\app\build\outputs\apk\debug\app-debug.apk" (
    copy "platforms\android\app\build\outputs\apk\debug\app-debug.apk" "..\askoyunu.apk"
    echo.
    echo ========================================
    echo   APK BASARIYLA OLUSTURULDU!
    echo   Dosya: askoyunu.apk
    echo ========================================
) else (
    echo.
    echo HATA: APK olusturulamadi!
    echo Loglari kontrol edin.
)

cd ..
pause