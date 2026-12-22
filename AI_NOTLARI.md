# AI KULLANIM NOTLARI – READORA

**Proje:** Readora – Her Sayfa Yeni Bir Dünya  
**Kullanılan araç:** ChatGPT  
**Tarih:** 22.12.2026

## 1. Kullanılan Promptlar

### Prompt 1
**İstek:** Flask ve SQLite kullanarak kitap keşif sitesi için proje yapısı hazırla.

**Amaç:** Proje klasörlerini ve dosyalarını belirlemek.

**Karar:** Önerilen yapı projeye uyarlandı.

### Prompt 2
**İstek:** Flask ile SQLite veritabanına bağlanan kitap listeleme API'si oluştur.

**Amaç:** Kitapları veritabanından listelemek.

**Karar:** Kod projede kullanıldı ve test edildi.

### Prompt 3
**İstek:** JavaScript ile kitap adına göre canlı arama ve filtreleme özelliği oluştur.

**Amaç:** Kitapların kolay bulunmasını sağlamak.

**Karar:** Kod projeye uyarlandı.

### Prompt 4
**İstek:** HTML ve CSS ile renkli, mobil uyumlu bir kitap sitesi tasarla.

**Amaç:** Kullanıcı dostu tasarım oluşturmak.

**Karar:** Tasarım önerileri projede kullanıldı.

### Prompt 5
**İstek:** Flask ile yeni kitap ekleme ve SQLite veritabanına kaydetme özelliği oluştur.

**Amaç:** Kullanıcıların kitap ekleyebilmesini sağlamak.

**Karar:** Kod kullanıldı ve veri kalıcılığı test edildi.

## 2. Yapay Zekâ Önerilerinin Değerlendirilmesi

ChatGPT tarafından verilen kod ve tasarım önerileri incelendi. Projeye uygun olan öneriler kullanıldı, gerekli düzenlemeler yapıldı ve kodlar çalıştırılarak test edildi.

## 3. Event Listener Açıklaması

**Dosya:** `static/script.js`

```javascript
searchInput.addEventListener("input", () => {
    // Arama işlemi
});
```

Bu kod, arama kutusuna her yazı girildiğinde çalışır. Böylece kitaplar anlık olarak filtrelenir.

## 4. Filtreleme Koşulu Açıklaması

**Dosya:** `static/script.js`

```javascript
const filteredBooks = allBooks.filter(book =>
    book.title.toLocaleLowerCase("tr-TR").includes(searchText)
);
```

Bu kod, kitap başlığının aranan kelimeyi içerip içermediğini kontrol eder. Büyük ve küçük harf farkını ortadan kaldırır.

## 5. Sonuç

Yapay zekâdan proje planlama, kod yazma ve hata giderme aşamalarında destek alınmıştır. Öneriler incelenmiş, projeye uyarlanmış ve test edilmiştir.