#!/bin/bash
cd ~/askoyunu

echo "GitHub repository URL'sini girin (örnek: https://github.com/KULLANICI_ADI/askoyunu.git):"
read REPO_URL

if [ -z "$REPO_URL" ]; then
    echo "HATA: Repository URL girmediniz!"
    exit 1
fi

echo "Repository ekleniyor..."
git remote add origin $REPO_URL

echo "GitHub'a yükleniyor..."
git branch -M main
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ BAŞARILI! Proje GitHub'a yüklendi."
    echo ""
    echo "🚀 SONRAKI ADIMLAR:"
    echo "1. GitHub repository'nizde 'Actions' sekmesine gidin"
    echo "2. 'Build Android APK' workflow'unu göreceksiniz"
    echo "3. Otomatik build başlayacak (15-20 dakika sürer)"
    echo "4. Build tamamlandığında APK'yi 'Artifacts' bölümünden indirin"
    echo ""
    echo "Repository URL: $REPO_URL"
else
    echo ""
    echo "❌ HATA: GitHub'a yükleme başarısız!"
    echo "Kullanıcı adı ve şifrenizi kontrol edin."
fi