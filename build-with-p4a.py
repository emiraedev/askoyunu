#!/usr/bin/env python3
"""
Python-for-Android kullanarak APK olustur
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(cmd, cwd=None):
    """Komut calistir"""
    print(f"Calistiriliyor: {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Hata: {e}")
        return False

def install_p4a():
    """Python-for-Android kur"""
    print("Python-for-Android kuruluyor...")
    
    # pip ile p4a kur
    if not run_command("pip install python-for-android"):
        print("P4A kurulumu basarisiz!")
        return False
    
    return True

def create_apk():
    """APK olustur"""
    print("APK olusturuluyor...")
    
    # P4A ile APK olustur
    cmd = """p4a apk --private . --package=com.askoyunu.game --name="Ask Oyunu" --version=0.1 --bootstrap=sdl2 --requirements=python3,pygame --permission INTERNET --permission WRITE_EXTERNAL_STORAGE --arch armeabi-v7a --icon-name="Ask Oyunu" --orientation=portrait"""
    
    if run_command(cmd):
        print("APK basariyla olusturuldu!")
        return True
    else:
        print("APK olusturma basarisiz!")
        return False

def main():
    print("🎮 Ask Oyunu - P4A APK Builder")
    print("=" * 40)
    
    # P4A kur
    if not install_p4a():
        return
    
    # APK olustur
    if create_apk():
        print("\n🎉 APK basariyla olusturuldu!")
        print("APK dosyasi dist/ klasorunde bulunabilir.")
    else:
        print("\n❌ APK olusturulamadi!")

if __name__ == "__main__":
    main()