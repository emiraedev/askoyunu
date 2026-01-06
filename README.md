# Ask Oyunu - Android APK Oluşturma Rehberi

Bu proje Pygame kullanılarak geliştirilmiş bir balon patlatma oyunudur. Android telefonlarda çalıştırmak için APK dosyası oluşturma rehberi.

## 📋 Gereksinimler

### Windows için:
1. **WSL2 (Windows Subsystem for Linux)** veya **Linux VM** (Buildozer Linux'ta çalışır)
2. **Python 3.8+**
3. **Buildozer**

### Alternatif: Linux/Mac için:
1. **Python 3.8+**
2. **Buildozer**
3. **Android SDK ve NDK**

## 🚀 Kurulum Adımları

### Yöntem 1: WSL2 ile (Windows için Önerilen)

1. **WSL2'yi yükleyin:**
   ```powershell
   wsl --install
   ```

2. **Ubuntu'yu başlatın ve güncelleyin:**
   ```bash
   sudo apt update
   sudo apt upgrade
   ```

3. **Gerekli paketleri yükleyin:**
   ```bash
   sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
   ```

4. **Buildozer'ı yükleyin:**
   ```bash
   pip3 install --user buildozer
   export PATH=$PATH:~/.local/bin
   ```

5. **Android SDK ve NDK'yı yükleyin:**
   ```bash
   mkdir -p ~/.buildozer/android/platform/android-sdk
   # Buildozer ilk çalıştırmada otomatik indirecek
   ```

6. **Projeyi WSL'e kopyalayın:**
   ```bash
   # Windows dosyalarına erişim için:
   cd /mnt/c/Users/LENOVO/Desktop/proje
   ```

7. **APK'yı oluşturun:**
   ```bash
   buildozer android debug
   ```

### Yöntem 2: Docker ile (En Kolay)

1. **Docker Desktop'ı yükleyin**

2. **Buildozer Docker imajını kullanın:**
   ```bash
   docker run --interactive --tty --rm \
     --volume "%cd%":/home/user/hostcwd \
     --workdir /home/user/hostcwd \
     kivy/buildozer buildozer android debug
   ```

### Yöntem 3: GitHub Actions ile (Önerilen - En Kolay)

Bu proje GitHub Actions ile otomatik APK oluşturma özelliğine sahiptir:

1. **Projeyi GitHub'a yükleyin:**
   ```bash
   git init
   git add .
   git commit -m "İlk commit"
   git branch -M main
   git remote add origin https://github.com/KULLANICI_ADI/askoyunu.git
   git push -u origin main
   ```

2. **Otomatik Build:**
   - Her kod değişikliğinde otomatik APK oluşturulur
   - GitHub Actions sekmesinden build durumunu takip edebilirsiniz
   - APK dosyası "Artifacts" bölümünden indirilebilir

3. **Manuel Build:**
   - GitHub repository'nizde "Actions" sekmesine gidin
   - "Build Android APK" workflow'unu seçin
   - "Run workflow" butonuna tıklayın

## 📱 APK Oluşturma

### İlk Build (Uzun sürebilir - 30-60 dakika):
```bash
buildozer android debug
```

### Sonraki Buildler (Daha hızlı):
```bash
buildozer android debug
```

### Release APK (İmzalı):
```bash
buildozer android release
```

## 📂 Dosya Yapısı

```
proje/
├── main.py              # Ana oyun dosyası
├── requirements.txt     # Python bağımlılıkları
├── buildozer.spec      # Buildozer yapılandırması
├── karakterler/        # Karakter görselleri (opsiyonel)
└── sesler/             # Ses dosyaları (opsiyonel)
```

## ⚠️ Önemli Notlar

1. **Pygame Android Desteği:** Pygame'in Android desteği sınırlıdır. Bazı özellikler çalışmayabilir:
   - Ses sistemi sorunları olabilir
   - Tam ekran modu farklı davranabilir
   - Dokunmatik kontroller test edilmeli

2. **İlk Build:** İlk build çok uzun sürebilir (30-60 dakika) çünkü tüm bağımlılıklar indirilir ve derlenir.

3. **APK Konumu:** Oluşturulan APK dosyası `bin/` klasöründe bulunur.

4. **Test:** APK'yı telefonunuza yükleyip test edin:
   ```bash
   adb install bin/askoyunu-0.1-arm64-v8a-debug.apk
   ```

## 🔧 Sorun Giderme

### Buildozer bulunamıyor:
```bash
export PATH=$PATH:~/.local/bin
```

### NDK hatası:
`buildozer.spec` dosyasında `android.ndk` versiyonunu kontrol edin.

### Pygame import hatası:
`requirements.txt` dosyasında pygame versiyonunu kontrol edin.

## 📝 Buildozer.spec Ayarları

- `title`: Uygulama adı
- `package.name`: Paket adı (küçük harf, boşluk yok)
- `version`: Uygulama versiyonu
- `requirements`: Gerekli Python paketleri
- `android.permissions`: Android izinleri
- `orientation`: Ekran yönü (portrait/landscape)

## 🎮 Oyun Özellikleri

- Balon patlatma oyunu
- Farklı balon tipleri (normal, love, gold, bomb)
- Skor ve can sistemi
- Karakter/skin sistemi
- Ses efektleri
- Kayıt sistemi (high score)

## 📞 Destek

Sorun yaşarsanız:
1. Buildozer loglarını kontrol edin: `.buildozer/` klasörü
2. Android logcat ile hataları görün: `adb logcat`

---

**Not:** Bu proje Pygame kullandığı için Android'de bazı sınırlamalar olabilir. Daha iyi Android desteği için Kivy framework'ü kullanmayı düşünebilirsiniz.
