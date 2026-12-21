# KodKutusu — Kullanıcı Promptları

Bu dosyada, bu konuşmada kullanıcıdan gelen promptlar kronolojik sırayla
yer alır.

## 1. Plan isteme

```text
Python + Flask + SQLite ile "KodKutusu" adında kişisel bir web sitesi geliştireceğim (üniversite dersi BPR201 – İnternet Tabanlı Programlama final projesi). Site, "kişisel yazılım ve araç kütüphanem"i tanıtır; hedef kitle: yazılıma yeni başlayan üniversite öğrencileri. Önce kod yazma; plan, dosya listesi ve kabul ölçütleri hazırla, onayımı bekle.

ZORUNLU KURALLAR:
- Ön yüz: HTML, tek bir ortak CSS (static/style.css) ve JavaScript (static/script.js). Arka yüz: Flask. Veritabanı: SQLite. İçerikler sayfa kodunun içine GÖMÜLMEZ; API üzerinden okunur ve yazılır. Login, kullanıcı hesabı ve dış servis YOK.
- Dosya yapısı: app.py, schema.sql, seed.py, data/ (site.db seed.py ile üretilir, .gitignore'a eklenir), templates/ (base.html, index.html, icerikler.html, ekle.html, hakkinda.html), static/ (style.css, script.js), screenshots/, README.md, AI_NOTLARI.md, TEST_NOTLARI.md, requirements.txt, .gitignore.
- Ortak menü her sayfada aynı: Ana Sayfa · İçerikler · Ekle · Hakkında (base.html'de tek yerde).
- Sayfalar: Ana Sayfa (site adı, hedef kitle bir cümle, kısa tanıtım, veritabanındaki içerik sayısı, İçerikler sayfasına bağlantı); İçerikler (veritabanından yüklenen en az 5 kart: başlık, açıklama ve konuya özgü bilgi; arama kutusu, sonuç sayacı, boş sonuç mesajı, Temizle düğmesi); Ekle (başlık, açıklama, bilgi alanlı form; kayıt SQLite'a yazılır; sayfa yenilense de görünür; boş başlık kabul edilmez); Hakkında (konuyu seçme gerekçesi, sitenin ziyaretçiye nasıl yardımcı olduğu).
- Şema: CREATE TABLE IF NOT EXISTS icerik (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT NOT NULL, aciklama TEXT NOT NULL, bilgi TEXT, olusturma TEXT DEFAULT CURRENT_TIMESTAMP);
- API: GET /api/icerikler (tüm kayıtlar JSON), POST /api/icerikler (yeni kayıt; başlık eksik/boşsa 400 ve JSON hata).
- Arama kuralları: yalnızca kart BAŞLIKLARINI filtreler; büyük/küçük harf duyarsız; baştaki ve sondaki boşluklar yok sayılır; yazdıkça çalışır (input olayı); sonuç sayacı eşleşen kart sayısını gösterir; hiç eşleşme yoksa boş sonuç mesajı; Temizle kutuyu boşaltır ve tüm kartları gösterir; veriler sayfa açılırken API'den BİR KEZ çekilir, filtreleme tarayıcıda yapılır.
- Erişilebilirlik ve tasarım: arama input'unun label'ı olmalı; görünür odak (focus) stili; Tab ile tüm input ve düğmelere erişim; 390 px genişlikte yatay taşma yok.
- Önerilen: seed.py veritabanını sıfırdan üretir (en az 8 kayıt), README'de bunun geçerli olduğu yazılır.

Planı yaz ve bekle.
```

## 2. Arka yüz isteme

```text
KodKutusu sitesinin arka yüzünü yaz.
- schema.sql: icerik tablosu (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT NOT NULL, aciklama TEXT NOT NULL, bilgi TEXT, olusturma TEXT DEFAULT CURRENT_TIMESTAMP).
- seed.py: data klasörünü oluşturur, schema.sql'i çalıştırır, tablo boşsa 10 örnek kayıt ekler (Visual Studio Code, Git, GitHub Copilot, Postman, Python, Docker, Figma, Obsidian, Notion, DB Browser for SQLite). Her kayıtta baslik, 2 cümlelik özgün Türkçe aciklama ve konuya özgü bilgi ("Kategori: ... · Kullanım alanı: ..." biçiminde). Çalıştırmayı tekrarlayınca kayıtlar çoğalmasın.
- app.py: Flask uygulaması; sayfa rotaları (/, /icerikler, /ekle, /hakkinda), GET /api/icerikler (JSON dizi), POST /api/icerikler (JSON gövde; baslik ve aciklama boş/eksik/yalnızca boşluksa 400 ve {"hata": "..."}; başarıda 201 ve kayıt). Başlık en fazla 200 karakter. Ana sayfaya içerik sayısını şablonla gönder (SELECT COUNT(*)).
- Tüm SQL sorguları parametreli (?). Bağlantı her istekte açılıp kapatılsın. Beklenmeyen hatada JSON 500 dön.
- Veritabanı dosyası yoksa uygulama başlarken otomatik oluştursun.
requirements.txt ekle. Çalıştırma komutlarını ve curl ile elle test örneklerini ver.
```

## 3. Şablonlar ve JavaScript isteme

```text
KodKutusu sitesinin şablonlarını ve static/script.js dosyasını yaz.
- templates/base.html: ortak head (style.css, meta viewport), ortak menü (Ana Sayfa · İçerikler · Ekle · Hakkında; aktif sayfa işaretli), {% block content %}, footer, script.js. Menü bağlantıları doğru sayfalara gitsin. Dil tr.
- index.html: site adı, hedef kitle cümlesi, kısa tanıtım, veritabanındaki içerik sayısı, İçerikler'e bağlantı (CTA düğmesi).
- icerikler.html: <label for="arama"> ile bağlı arama input'u, Temizle düğmesi, sonuç sayacı (aria-live="polite"), kart kapsayıcısı, boş sonuç mesajı (başta gizli).
- ekle.html: başlık (zorunlu), açıklama (zorunlu), bilgi alanları (hepsi label'lı), gönder düğmesi, durum/hata mesajı alanı (aria-live). Form JS ile POST /api/icerikler'e fetch ile gönderilsin; başarıda "Kaydedildi" mesajı ve form temizlensin; başlık boşsa (istemci tarafı ve sunucu 400) hata mesajı görünsün ve kayıt oluşmasın.
- hakkinda.html: konuyu seçme gerekçesi, sitenin ziyaretçiye nasıl yardımcı olduğu, kardeş proje olan REST API sürümüne bağlantı ([API_REPO_URL] yer tutucusu).
- script.js (yalnız İçerikler sayfasında çalışan kısım): sayfa açılırken fetch('/api/icerikler') ile veriyi BİR KEZ çek ve dizide sakla; kartları DOM'a yaz (kullanıcı verisini innerHTML ile değil textContent ile ekle, XSS'e karşı); arama input'unda 'input' olayını dinle; filtre koşulu: baslik.toLowerCase().includes(sorgu.trim().toLowerCase()) — sadece başlığa bakar; Türkçe için toLocaleLowerCase('tr') kullanımını değerlendir; sayaç eşleşen kart sayısını gösterir; sonuç 0 ise boş sonuç mesajı görünür; Temizle input'u boşaltır, tüm kartları gösterir ve input'a odaklanır; yalnızca boşluk yazılırsa tüm kartlar görünür.
Kodlara kısa Türkçe yorumlar ekle. Event listener ve filtre koşulu satırlarını ayrıca işaretle (bunları raporda kendi sözlerimle açıklayacağım).
```

## 4. CSS tasarım isteme

```text
static/style.css dosyasını KodKutusu sitesi için baştan tasarla; tek ortak CSS dosyası olsun.
Görsel yön: modern, "geliştirici aracı" hissi veren koyu tema (derin lacivert/mor zemin, cyan–mor gradyan vurgu), cam efektli (glassmorphism) kartlar, Inter veya sistem fontu, rahat boşluklar. CSS değişkenleri (:root) ile renk paleti.
Animasyonlar (yalnız CSS, kütüphane yok): hero alanında yavaş hareket eden gradyan arka plan; sayfa yüklenince kartların kademeli (stagger) fade-in + yukarı kayma girişi; kart hover'ında hafif yükselme ve parlayan kenar; düğmelerde hover/active geçişleri; menüde alt çizgi kayma animasyonu; sonuç sayacı değişince küçük bir vurgu animasyonu; boş sonuç mesajında yumuşak giriş. @media (prefers-reduced-motion: reduce) içinde tüm animasyonları kapat.
Zorunlu teknik kurallar: 390 px genişlikte yatay taşma KESİNLİKLE olmasın (box-sizing: border-box, max-width: 100%, grid ile auto-fill/minmax, uzun kelimeler için overflow-wrap); menü dar ekranda alt alta/sarmalanarak düzgün görünsün; tüm input ve düğmelerde belirgin :focus-visible stili (örn. 3 px parlak outline); yeterli renk kontrastı; dokunmatik için en az 44 px yüksekliğinde düğmeler; label'lar görünür.
İçerikler kartları (başlık, açıklama, bilgi rozeti), arama çubuğu, sayaç, boş sonuç mesajı, Ekle formu, Hakkında ve Ana Sayfa hero bölümü için sınıfları templates ile uyumlu yaz; gerekirse şablonlarda gereken sınıf değişikliklerini de listele. Ana sayfada site adı için büyük, etkileyici bir hero bölümü ve içerik sayısını gösteren animasyonlu bir istatistik kutusu olsun.
```

## 5. Test senaryolarına göre kontrol isteme

```text
KodKutusu sitesini şu test senaryolarına göre kontrol et ve bulduğun hataları düzelt. Her senaryo için hangi dosya/satırın ilgili olduğunu belirt.
T1 Bir başlığın ayırt edici bölümünü yazınca yalnızca eşleşen kartlar görünür, sayaç bu sayıya eşittir.
T2 Harf büyüklüğü değişince ve kenarlara boşluk eklenince aynı başlıklar eşleşir.
T3 Hiçbir başlıkta olmayan ifade → sayaç 0, boş sonuç mesajı görünür.
T4 Temizle'ye basınca ve yalnızca boşluk yazınca her iki durumda da tüm kartlar görünür.
T5 Menüdeki bağlantılar her sayfada doğru sayfalara gider.
T6 390 px genişlikte yatay taşma yok; Tab ile gezinirken input ve düğmeye ulaşılır, odak görünür.
T7 Ekle formundan yeni kart kaydedilip sayfa yenilenince kart kalıcı görünür.
T8 Sunucu durdurulup yeniden başlatılınca önceki tüm kayıtlar SQLite'tan gelir.
T9 Başlık boş bırakılıp gönderilince kayıt oluşmaz, hata mesajı görünür.
Ayrıca XSS (başlığa <script> yazma), çok uzun başlık ve boşluk-only başlık durumlarını kontrol et. Elle test adımlarımı (tarayıcıda ne yapacağım) T1–T9 için tek tek yaz.
```

## 6. README ve test şablonu isteme

```text
KodKutusu web sitesi için README.md yaz: proje amacı ve hedef kitle; özellikler; kurulum ve çalıştırma adımları (python -m venv venv, etkinleştirme, pip install -r requirements.txt, python seed.py, flask --app app run veya python app.py, adres http://127.0.0.1:5000); "Veritabanı dosyası repoda tutulmaz, seed.py ile sıfırdan üretilir" notu; veritabanı şeması (CREATE TABLE ifadesi); API uçları (GET /api/icerikler, POST /api/icerikler 400 davranışı, örnek JSON); dosya yapısı; test için TEST_NOTLARI.md'ye yönlendirme; GitHub bağlantısı [REPO_URL] ve kardeş proje REST API bağlantısı [API_REPO_URL] yer tutucuları. Ayrıca TEST_NOTLARI.md için T1–T9 tablosu şablonu hazırla (No, Test girdisi, Beklenen sonuç, Gerçekleşen sonuç, Geçti/Kaldı, Ekran görüntüsü dosya adı); gerçekleşen sonuç sütununu boş bırak.
```

## 7. Tarayıcıda aç

```text
tarayıcıda aç
```

## 8. 8000 portunda aç

```text
8000 portunda tarayıcıda aç
```

## 9. Kartlara yönlendiren URL ekle

```text
içerikler kısmındaki kartların altına yönlendiren url leri ekle vesela visual studio code a o sayfanın web adresini git e gitin adresini mesela hepsine bunu ekle
```

## 10. Test notlarını ayrı biçime getir

```text
bu kısmı daha düzenli bi hale getir tablo şeklinde olmasın her birini ayrı yap
```

Bu promptta `TEST_NOTLARI.md` dosyası etiketli olarak gönderildi.
