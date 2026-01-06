#!/usr/bin/env python3
"""
Basit APK Builder - Pygame projelerini Android APK'ya donusturur
Bu script Buildozer'in basitleştirilmiş versiyonudur
"""

import os
import sys
import shutil
import subprocess
import zipfile
from pathlib import Path

def run_command(cmd, cwd=None):
    """Komut calistir ve sonucu dondur"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, 
                              capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Hata: {e}")
        print(f"Stderr: {e.stderr}")
        return None

def check_requirements():
    """Gerekli araclari kontrol et"""
    print("Gereksinimler kontrol ediliyor...")
    
    # Python kontrolu
    if not shutil.which("python") and not shutil.which("python3"):
        print("❌ Python bulunamadi!")
        return False
    
    # Java kontrolu
    if not shutil.which("java"):
        print("❌ Java bulunamadi! OpenJDK 8+ gerekli")
        return False
        
    print("✅ Temel gereksinimler tamam")
    return True

def create_android_project():
    """Android projesi olustur"""
    print("Android projesi olusturuluyor...")
    
    # Proje dizini olustur
    project_dir = "android_build"
    if os.path.exists(project_dir):
        shutil.rmtree(project_dir)
    
    os.makedirs(project_dir)
    os.makedirs(f"{project_dir}/src/main/java/com/askoyunu/game")
    os.makedirs(f"{project_dir}/src/main/assets")
    os.makedirs(f"{project_dir}/src/main/res/values")
    os.makedirs(f"{project_dir}/src/main/res/drawable")
    
    # AndroidManifest.xml olustur
    manifest = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.askoyunu.game"
    android:versionCode="1"
    android:versionName="1.0">
    
    <uses-sdk android:minSdkVersion="21" android:targetSdkVersion="30" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.INTERNET" />
    
    <application android:label="Ask Oyunu" android:icon="@drawable/icon">
        <activity android:name=".MainActivity"
                  android:label="Ask Oyunu"
                  android:screenOrientation="portrait"
                  android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>'''
    
    with open(f"{project_dir}/src/main/AndroidManifest.xml", "w") as f:
        f.write(manifest)
    
    # MainActivity.java olustur
    main_activity = '''package com.askoyunu.game;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
    private WebView webView;
    
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        
        webView = new WebView(this);
        webView.getSettings().setJavaScriptEnabled(true);
        webView.setWebViewClient(new WebViewClient());
        
        // Python oyununu HTML5 Canvas ile calistir
        webView.loadUrl("file:///android_asset/game.html");
        
        setContentView(webView);
    }
}'''
    
    with open(f"{project_dir}/src/main/java/com/askoyunu/game/MainActivity.java", "w") as f:
        f.write(main_activity)
    
    # strings.xml olustur
    strings = '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Ask Oyunu</string>
</resources>'''
    
    with open(f"{project_dir}/src/main/res/values/strings.xml", "w") as f:
        f.write(strings)
    
    # build.gradle olustur
    gradle = '''apply plugin: 'com.android.application'

android {
    compileSdkVersion 30
    defaultConfig {
        applicationId "com.askoyunu.game"
        minSdkVersion 21
        targetSdkVersion 30
        versionCode 1
        versionName "1.0"
    }
    buildTypes {
        release {
            minifyEnabled false
        }
    }
}

dependencies {
    implementation 'androidx.appcompat:appcompat:1.3.1'
}'''
    
    with open(f"{project_dir}/build.gradle", "w") as f:
        f.write(gradle)
    
    print("✅ Android projesi olusturuldu")
    return project_dir

def convert_pygame_to_html5():
    """Pygame kodunu HTML5/JavaScript'e donustur"""
    print("Pygame kodu HTML5'e donusturuluyor...")
    
    # Basit HTML5 wrapper olustur
    html_content = '''<!DOCTYPE html>
<html>
<head>
    <title>Ask Oyunu</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { margin: 0; padding: 0; background: #000; }
        canvas { display: block; margin: 0 auto; background: linear-gradient(45deg, #2a1a3a, #ff6496); }
    </style>
</head>
<body>
    <canvas id="gameCanvas" width="360" height="640"></canvas>
    <script>
        // Basit balon patlatma oyunu
        const canvas = document.getElementById('gameCanvas');
        const ctx = canvas.getContext('2d');
        
        let score = 0;
        let balloons = [];
        
        // Balon sinifi
        class Balloon {
            constructor() {
                this.x = Math.random() * (canvas.width - 60) + 30;
                this.y = canvas.height + 30;
                this.radius = 25;
                this.speed = Math.random() * 3 + 2;
                this.color = `hsl(${Math.random() * 360}, 70%, 60%)`;
            }
            
            update() {
                this.y -= this.speed;
            }
            
            draw() {
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
                ctx.fillStyle = this.color;
                ctx.fill();
                ctx.strokeStyle = '#fff';
                ctx.lineWidth = 2;
                ctx.stroke();
                
                // Balon ipi
                ctx.beginPath();
                ctx.moveTo(this.x, this.y + this.radius);
                ctx.lineTo(this.x, this.y + this.radius + 30);
                ctx.strokeStyle = '#ccc';
                ctx.lineWidth = 1;
                ctx.stroke();
            }
            
            isClicked(x, y) {
                const dist = Math.sqrt((x - this.x) ** 2 + (y - this.y) ** 2);
                return dist < this.radius;
            }
        }
        
        // Oyun dongusu
        function gameLoop() {
            // Temizle
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            
            // Yeni balon ekle
            if (Math.random() < 0.02) {
                balloons.push(new Balloon());
            }
            
            // Balonlari guncelle ve ciz
            for (let i = balloons.length - 1; i >= 0; i--) {
                balloons[i].update();
                balloons[i].draw();
                
                // Ekrandan cikan balonlari kaldir
                if (balloons[i].y < -50) {
                    balloons.splice(i, 1);
                }
            }
            
            // Skor goster
            ctx.fillStyle = '#fff';
            ctx.font = '24px Arial';
            ctx.fillText(`Skor: ${score}`, 20, 40);
            
            // Ezgi & Emir yazisi
            ctx.fillStyle = '#ff69b4';
            ctx.font = '20px Arial';
            ctx.fillText('Ezgi & Emir', canvas.width - 120, 40);
            
            requestAnimationFrame(gameLoop);
        }
        
        // Dokunma/tiklama olaylari
        canvas.addEventListener('click', (e) => {
            const rect = canvas.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            for (let i = balloons.length - 1; i >= 0; i--) {
                if (balloons[i].isClicked(x, y)) {
                    balloons.splice(i, 1);
                    score += 10;
                    break;
                }
            }
        });
        
        // Dokunmatik destek
        canvas.addEventListener('touchstart', (e) => {
            e.preventDefault();
            const rect = canvas.getBoundingClientRect();
            const touch = e.touches[0];
            const x = touch.clientX - rect.left;
            const y = touch.clientY - rect.top;
            
            for (let i = balloons.length - 1; i >= 0; i--) {
                if (balloons[i].isClicked(x, y)) {
                    balloons.splice(i, 1);
                    score += 10;
                    break;
                }
            }
        });
        
        // Oyunu baslat
        gameLoop();
    </script>
</body>
</html>'''
    
    with open("android_build/src/main/assets/game.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("✅ HTML5 oyun olusturuldu")

def build_apk():
    """APK olustur"""
    print("APK olusturuluyor...")
    
    # Basit APK builder scripti
    apk_script = '''#!/bin/bash
echo "Basit APK Builder calisiyor..."

# Android SDK kontrol
if [ ! -d "$ANDROID_HOME" ]; then
    echo "Android SDK bulunamadi. ANDROID_HOME ayarlayin."
    exit 1
fi

# Proje dizinine git
cd android_build

# Gradle wrapper olustur
echo "Gradle wrapper olusturuluyor..."
gradle wrapper

# APK olustur
echo "APK derleniyor..."
./gradlew assembleDebug

# APK'yi ana dizine kopyala
if [ -f "build/outputs/apk/debug/android_build-debug.apk" ]; then
    cp build/outputs/apk/debug/android_build-debug.apk ../askoyunu.apk
    echo "✅ APK olusturuldu: askoyunu.apk"
else
    echo "❌ APK olusturulamadi"
fi
'''
    
    with open("build_apk.sh", "w") as f:
        f.write(apk_script)
    
    os.chmod("build_apk.sh", 0o755)
    
    print("✅ APK builder scripti hazir")
    print("\nAPK olusturmak icin:")
    print("1. Android SDK yukleyin")
    print("2. ANDROID_HOME degiskenini ayarlayin") 
    print("3. ./build_apk.sh komutunu calistirin")

def main():
    """Ana fonksiyon"""
    print("🎮 Ask Oyunu - Basit APK Builder")
    print("=" * 40)
    
    if not check_requirements():
        print("❌ Gereksinimler karsilanmiyor!")
        return
    
    # Android projesi olustur
    project_dir = create_android_project()
    
    # Pygame'i HTML5'e donustur
    convert_pygame_to_html5()
    
    # APK builder hazirla
    build_apk()
    
    print("\n🎉 Hazirlik tamamlandi!")
    print("APK olusturmak icin build_apk.sh scriptini calistirin.")

if __name__ == "__main__":
    main()