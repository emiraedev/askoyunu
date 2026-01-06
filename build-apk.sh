#!/bin/bash
# APK Oluşturma Scripti
# WSL2 veya Linux'ta çalıştırın

echo "🚀 APK oluşturma başlıyor..."

# Gerekli paketleri kontrol et ve yükle
echo "📦 Gerekli paketler kontrol ediliyor..."
sudo apt-get update
sudo apt-get install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev 2>/dev/null || true

# Buildozer'ı kontrol et ve yükle
if ! command -v buildozer &> /dev/null; then
    echo "📥 Buildozer yükleniyor..."
    pip3 install --user buildozer
    export PATH=$PATH:~/.local/bin
fi

# Proje dizinine git
cd "$(dirname "$0")"

# İlk build için temizlik (opsiyonel)
# buildozer android clean

echo "🔨 APK oluşturuluyor (bu işlem 30-60 dakika sürebilir)..."
buildozer android debug

if [ $? -eq 0 ]; then
    echo "✅ APK başarıyla oluşturuldu!"
    echo "📱 APK dosyası: bin/ klasöründe"
    ls -lh bin/*.apk 2>/dev/null || echo "APK dosyası bulunamadı, logları kontrol edin"
else
    echo "❌ APK oluşturma başarısız oldu!"
    echo "📋 Hata logları için: .buildozer/ klasörünü kontrol edin"
    exit 1
fi
