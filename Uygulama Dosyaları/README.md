Abdullah Samet Karahan
211118068

# AES Şifreleme Uygulaması

Bu uygulama, Advanced Encryption Standard (AES) algoritmasını kullanarak metinleri şifreler.

## Özellikler

- AES-256-CBC şifreleme
- Kullanıcı dostu konsol arayüzü
- Base64 kodlanmış çıktı
- .exe dosyasına dönüştürülebilir

## Kurulum

### Gereksinimler

- Python 3.7 veya üzeri
- pip paket yöneticisi

### Adımlar

1. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

2. Uygulamayı çalıştırın:
```bash
python aes_encryption.py
```

## .exe Dosyası Oluşturma

Windows'ta .exe dosyası oluşturmak için:

1. `build_exe.bat` dosyasını çalıştırın (çift tıklayın)

VEYA manuel olarak:

```bash
pip install pyinstaller
pyinstaller --onefile --console --name "AES_Sifreleme" aes_encryption.py
```

Oluşturulan .exe dosyası `dist` klasöründe bulunacaktır.

## Kullanım

1. Uygulamayı çalıştırın
2. Şifrelenecek metni girin
3. Enter'a basın
4. Şifrelenmiş metin ve anahtar ekranda gösterilecektir

## Notlar

- Her çalıştırmada yeni bir anahtar oluşturulur
- Şifre çözmek için hem şifrelenmiş metni hem de anahtarı saklamanız gerekir
- Şifrelenmiş metin Base64 formatında kodlanmıştır

