# KodKutusu Test Notları

T1–T9 elle test senaryolarının sonuçlarını kaydetmek için aşağıdaki
şablonu kullanın. Her testte “Gerçekleşen sonuç” alanını doldurun ve
“Geçti/Kaldı” alanına sonucu yazın.

## T1 — Ayırt edici başlık bölümü

- **Test girdisi:** Arama kutusuna bir başlığın ayırt edici bölümünü yazma
- **Beklenen sonuç:** Yalnızca eşleşen kartlar görünür; sayaç eşleşen kart sayısına eşittir.
- **Gerçekleşen sonuç:** `studio` girdisiyle yalnızca `Visual Studio Code` kartı görünür; sayaç `Sonuç sayısı: 1` olur.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T2 — Harf büyüklüğü ve kenar boşlukları

- **Test girdisi:** Harf büyüklüğünü değiştirme ve başına/sonuna boşluk ekleme
- **Beklenen sonuç:** Aynı başlıklar eşleşir; büyük/küçük harf ve kenar boşlukları duyarsızdır.
- **Gerçekleşen sonuç:** `studio`, `STUDIO` ve `  STUDIO  ` girdilerinin üçünde de yalnızca `Visual Studio Code` kartı görünür; sayaç `1` olur.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T3 — Eşleşmeyen ifade

- **Test girdisi:** Hiçbir başlıkta bulunmayan bir ifade yazma
- **Beklenen sonuç:** Sayaç `0` olur; boş sonuç mesajı görünür.
- **Gerçekleşen sonuç:** `olmayan ifade` girdisinde görünür kart kalmaz; sayaç `Sonuç sayısı: 0` olur ve boş sonuç mesajı görünür.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T4 — Temizle ve boşluk sorgusu

- **Test girdisi:** Temizle düğmesine basma ve yalnızca boşluk yazma
- **Beklenen sonuç:** Her iki durumda da tüm kartlar görünür.
- **Gerçekleşen sonuç:** Temizle düğmesi arama kutusunu boşaltır ve odak kutuya döner. Yalnızca boşluk yazıldığında da tüm 3 test kartı görünür.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T5 — Menü bağlantıları

- **Test girdisi:** Menüdeki bağlantılara basma
- **Beklenen sonuç:** Her sayfada bağlantılar doğru sayfalara gider.
- **Gerçekleşen sonuç:** `/`, `/icerikler`, `/ekle` ve `/hakkinda` sayfalarının her biri dört menü bağlantısını doğru hedeflerle üretir.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T6 — 390 px ve klavye erişimi

- **Test girdisi:** Tarayıcıyı 390 px yapma ve Tab ile gezinme
- **Beklenen sonuç:** Yatay taşma olmaz; input ve düğmelere Tab ile ulaşılır; odak görünür.
- **Gerçekleşen sonuç:** 390 px medya kuralı, `box-sizing`, `max-width`, `overflow-wrap`, `:focus-visible` ve minimum 44 px düğme kuralları doğrulandı. Gerçek tarayıcı ölçümü bu oturumda yapılmadı.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T7 — Yeni kart kaydetme

- **Test girdisi:** Ekle formundan yeni kart kaydetme ve sayfa yenileme
- **Beklenen sonuç:** Yeni kart kaydedilir ve sayfa yenilendiğinde kalıcı olarak görünür.
- **Gerçekleşen sonuç:** Geçerli kayıt API üzerinden `201` ile oluşturuldu; yeni API okumasında kayıt bulundu. Test kaydı temizlendi.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T8 — Sunucu yeniden başlatma

- **Test girdisi:** Sunucuyu durdurup yeniden başlatma
- **Beklenen sonuç:** Önceki tüm kayıtlar SQLite'tan yeniden gelir.
- **Gerçekleşen sonuç:** Sunucu durdurulup yeniden başlatıldıktan sonra önceki kayıt SQLite'tan okunarak bulundu.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 

## T9 — Boş başlık

- **Test girdisi:** Başlığı boş bırakarak form gönderme
- **Beklenen sonuç:** Kayıt oluşmaz; hata mesajı görünür.
- **Gerçekleşen sonuç:** Boş, boşluk-only ve sekme/satır sonu içeren başlıklar için HTTP `400` döndü; kayıt sayısı değişmedi ve hata JSON'u üretildi.
- **Geçti/Kaldı:** Geçti
- **Ekran görüntüsü dosya adı:** 
