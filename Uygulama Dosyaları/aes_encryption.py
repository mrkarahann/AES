#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AES Şifreleme Uygulaması
Kullanıcıdan metin alır ve AES algoritması ile şifreler
"""

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import os
import base64

def generate_key():
    """32 byte (256 bit) AES anahtarı oluşturur"""
    return os.urandom(32)

def generate_iv():
    """16 byte (128 bit) IV (Initialization Vector) oluşturur"""
    return os.urandom(16)

def encrypt_text(plaintext, key, iv):
    """
    Metni AES-256-CBC ile şifreler
    
    Args:
        plaintext: Şifrelenecek metin
        key: 32 byte AES anahtarı
        iv: 16 byte başlangıç vektörü
    
    Returns:
        Base64 kodlanmış şifrelenmiş metin
    """
    # Metni byte'a çevir
    plaintext_bytes = plaintext.encode('utf-8')
    
    # PKCS7 padding ekle
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext_bytes)
    padded_data += padder.finalize()
    
    # AES şifreleme
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    
    # IV ve şifrelenmiş metni birleştir (IV + ciphertext)
    encrypted_data = iv + ciphertext
    
    # Base64 ile kodla
    encrypted_base64 = base64.b64encode(encrypted_data).decode('utf-8')
    
    return encrypted_base64

def main():
    """Ana uygulama fonksiyonu"""
    print("=" * 60)
    print("AES Şifreleme Uygulaması")
    print("=" * 60)
    print()
    
    # Anahtar oluştur (uygulama her çalıştığında yeni anahtar)
    key = generate_key()
    
    try:
        # Kullanıcıdan metin al
        print("Lütfen şifrelenecek metni girin:")
        plaintext = input("> ")
        
        if not plaintext:
            print("\nHata: Boş metin girilemez!")
            input("\nÇıkmak için Enter'a basın...")
            return
        
        # Şifreleme işlemi
        print("\nŞifreleme yapılıyor...")
        iv = generate_iv()
        encrypted_text = encrypt_text(plaintext, key, iv)
        
        # Sonuçları göster
        print("\n" + "=" * 60)
        print("ŞİFRELEME TAMAMLANDI")
        print("=" * 60)
        print(f"\nOrijinal Metin: {plaintext}")
        print(f"\nŞifrelenmiş Metin (Base64):")
        print(encrypted_text)
        print("\n" + "=" * 60)
        
        # Anahtarı da göster (şifre çözme için gerekli)
        key_base64 = base64.b64encode(key).decode('utf-8')
        print(f"\nAnahtar (Base64) - Şifre çözmek için gerekli:")
        print(key_base64)
        print("=" * 60)
        
    except KeyboardInterrupt:
        print("\n\nİşlem kullanıcı tarafından iptal edildi.")
    except Exception as e:
        print(f"\nHata oluştu: {str(e)}")
    
    input("\nÇıkmak için Enter'a basın...")

if __name__ == "__main__":
    main()

