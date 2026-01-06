@echo off
echo GitHub'a proje yukleme scripti
echo.

REM Git'in kurulu olup olmadigini kontrol et
git --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo HATA: Git kurulu degil!
    echo Git'i indirin: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo Git repository'si baslatiliyor...
git init

echo Dosyalar ekleniyor...
git add .

echo Commit yapiliyor...
git commit -m "Ask Oyunu - Ilk commit"

echo Ana branch ayarlaniyor...
git branch -M main

echo.
echo ONEMLI: GitHub'da yeni repository olusturun:
echo 1. https://github.com adresine gidin
echo 2. "New repository" butonuna tiklayin
echo 3. Repository adi: askoyunu
echo 4. Public secin
echo 5. "Create repository" tiklayin
echo.
echo Repository URL'sini girin (ornek: https://github.com/KULLANICI_ADI/askoyunu.git):
set /p REPO_URL="GitHub Repository URL: "

if "%REPO_URL%"=="" (
    echo HATA: Repository URL girmediniz!
    pause
    exit /b 1
)

echo Remote repository ekleniyor...
git remote add origin %REPO_URL%

echo GitHub'a yukleniyor...
git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo BASARILI! Proje GitHub'a yuklendi.
    echo.
    echo SONRAKI ADIMLAR:
    echo 1. GitHub repository'nizde "Actions" sekmesine gidin
    echo 2. "Build Android APK" workflow'unu goreceksiniz
    echo 3. Otomatik build baslamis olacak
    echo 4. Build tamamlandiginda APK'yi "Artifacts" bolumunden indirin
    echo.
) else (
    echo.
    echo HATA: GitHub'a yukleme basarisiz!
    echo Kullanici adi ve sifrenizi kontrol edin.
)

pause