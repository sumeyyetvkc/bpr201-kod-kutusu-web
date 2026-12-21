# KodKutusu

KodKutusu, Python, Flask ve SQLite kullanılarak geliştirilmiş kişisel bir yazılım
ve araç kütüphanesi web sitesidir. Yazılıma yeni başlayan üniversite
öğrencilerine, yazılım araçlarını kısa açıklamalar ve konuya özgü kullanım
bilgileriyle tanıtarak doğru araçları keşfetme konusunda yardımcı olur.

## Özellikler

- Ana Sayfa'da site tanıtımı, hedef kitle ve veritabanındaki içerik sayısı
- SQLite'tan gelen içerik kartları
- Başlıklara göre büyük/küçük harf duyarsız, yazdıkça çalışan arama
- Sonuç sayacı, boş sonuç mesajı ve Temizle düğmesi
- Yeni içerik ekleme formu ve API üzerinden kayıt
- Ortak menü ve tüm sayfalarda tutarlı koyu tema
- Giriş odaklı klavye erişimi ve 390 px ekran desteği
- Kullanıcı verisini `textContent` ile güvenli biçimde ekleme

## Kurulum

1. Projeyi bilgisayarınıza alın veya klonlayın.
2. Proje klasörüne gidin.
3. Sanal ortam oluşturun:

```bash
python -m venv venv
```

4. Sanal ortamı etkinleştirin.

Linux/macOS:

```bash
source venv/bin/activate
```

Windows Command Prompt:

```bat
venv\Scripts\activate.bat
```

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

5. Bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

6. Veritabanını sıfırdan üretin:

```bash
python seed.py
```

> **Not:** `data/site.db` veritabanı dosyası repoda tutulmaz. `seed.py`,
> `schema.sql` dosyasını kullanarak veritabanını sıfırdan üretir. Veritabanı
> mevcutsa `seed.py`, tablo boş değilken örnek kayıtları yeniden eklemez.

## Çalıştırma

Flask CLI ile:

```bash
flask --app app run
```

veya Python ile:

```bash
python app.py
```

Tarayıcıda aşağıdaki adresi açın:

```text
http://127.0.0.1:5000
```

## Veritabanı Şeması

`schema.sql` içindeki tablo tanımı:

```sql
CREATE TABLE IF NOT EXISTS icerik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    bilgi TEXT,
    url TEXT,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
```

## API Uçları

### GET /api/icerikler

Tüm içerikleri JSON dizi olarak döndürür.

```bash
curl http://127.0.0.1:5000/api/icerikler
```

Örnek yanıt:

```json
[
  {
    "id": 1,
    "baslik": "Visual Studio Code",
    "aciklama": "Hafif ve güçlü bir kod düzenleyicisidir.",
    "bilgi": "Kategori: Kod düzenleyici · Kullanım alanı: Kod yazma",
    "url": "https://code.visualstudio.com/",
    "olusturma": "2026-12-21 12:00:00"
  }
]
```

### POST /api/icerikler

JSON gövdesiyle yeni içerik ekler. Başlık veya açıklama eksik, boş veya yalnızca
boşluklardan oluşuyorsa HTTP `400` döner ve JSON hata nesnesi verir.

Başlık en fazla 200 karakter olabilir.

Örnek JSON gövdesi:

```json
{
  "baslik": "SQLite",
  "aciklama": "Hafif bir ilişkisel veritabanıdır.",
  "bilgi": "Kategori: Veritabanı · Kullanım alanı: Yerel veri depolama",
  "url": "https://www.sqlite.org/"
}
```

Kayıt örneği:

```bash
curl -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d "{\"baslik\":\"SQLite\",\"aciklama\":\"Hafif bir ilişkisel veritabanıdır.\",\"bilgi\":\"Kategori: Veritabanı · Kullanım alanı: Yerel veri depolama\",\"url\":\"https://www.sqlite.org/\"}"
```

Başarılı kayıt HTTP `201` döner. Geçersiz başlık örneği:

```bash
curl -i -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d "{\"baslik\":\"   \",\"aciklama\":\"Açıklama\"}"
```

HTTP `400` yanıtı şu biçimde olabilir:

```json
{
  "hata": "Başlık boş veya eksik olamaz."
}
```

## Dosya Yapısı

```text
app.py
schema.sql
seed.py
data/
  site.db                 # seed.py ile üretilir; repoda tutulmaz
templates/
  base.html
  index.html
  icerikler.html
  ekle.html
  hakkinda.html
static/
  style.css
  script.js
screenshots/
README.md
AI_NOTLARI.md
TEST_NOTLARI.md
requirements.txt
.gitignore
```

## Testler

Elle test adımları ve T1–T9 sonuç tablosu için
[TEST_NOTLARI.md](TEST_NOTLARI.md) dosyasına bakın.

## Bağlantılar

- [KodKutusu GitHub deposu](https://github.com/sumeyyetvkc/bpr201-kod-kutusu-web)
- [Kardeş proje: REST API sürümü](https://github.com/sumeyyetvkc/bpr281-kod-kutusu-api)
