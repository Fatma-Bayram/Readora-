# Readora – Her Sayfa Yeni Bir Dünya 📚

## Proje Hakkında
Readora, kitap keşfetmek ve yeni kitaplar hakkında bilgi edinmek isteyen kullanıcılar için hazırlanmış renkli ve kullanıcı dostu bir web sitesidir.

## Hedef Kitle
Kitap okumayı seven, yeni kitaplar keşfetmek isteyen öğrenciler ve tüm kitapseverler.

## Kullanılan Teknolojiler
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Özellikler
- Kitapları listeleme
- Kitap adına göre canlı arama
- Arama sonuçlarını filtreleme
- Arama alanını temizleme
- Yeni kitap ekleme
- Eklenen kitapları veritabanında saklama
- Mobil uyumlu tasarım

## Kurulum ve Çalıştırma

1. Proje klasörünü açın.
2. Terminali açın.
3. Gerekli kütüphaneyi yükleyin:

```bash
pip install flask
```

4. Veritabanını hazırlayın:

```bash
python seed.py
```

5. Uygulamayı başlatın:

```bash
python app.py
```

6. Tarayıcıdan şu adresi açın:

```text
http://127.0.0.1:5000
```

## API Bilgileri

- `GET /api/kitaplar` – Kitapları listeler.
- `POST /api/kitaplar` – Yeni kitap ekler.

## Veritabanı
Proje SQLite veritabanı kullanır. Kitap bilgileri `data/readora.db` dosyasında saklanır.

## Proje Dosyaları
- `app.py`: Flask uygulaması ve API işlemleri
- `schema.sql`: Veritabanı tablosu
- `seed.py`: Örnek kitap kayıtları
- `templates/`: HTML sayfaları
- `static/`: CSS ve JavaScript dosyaları
- `data/`: SQLite veritabanı
- `screenshots/`: Proje ekran görüntüleri

## Geliştirici
BPR201 dersi final projesi kapsamında hazırlanmıştır.