"use strict";

// İçerikler sayfasındaki veri yalnızca bir kez API'den alınır.
async function yukleIcerikler() {
    const kapsayici = document.getElementById("kart-kapsayici");
    if (!kapsayici) {
        return;
    }

    const arama = document.getElementById("arama");
    const temizle = document.getElementById("temizle");
    const sayaç = document.getElementById("sonuc-sayaci");
    const bosSonuc = document.getElementById("bos-sonuc");
    let icerikler = [];

    try {
        const yanit = await fetch("/api/icerikler");
        if (!yanit.ok) {
            throw new Error("İçerikler yüklenemedi.");
        }

        icerikler = await yanit.json();
        kartlariOlustur(icerikler, kapsayici);
        filtreleVeGoster();
    } catch (_hata) {
        sayaç.textContent = "İçerikler yüklenirken hata oluştu.";
        bosSonuc.hidden = false;
        bosSonuc.textContent = "İçerikler şu anda yüklenemiyor.";
    }

    // EVENT LISTENER: arama input'unda yazıldıkça filtreleme çalışır.
    arama.addEventListener("input", filtreleVeGoster);

    temizle.addEventListener("click", () => {
        arama.value = "";
        filtreleVeGoster();
        arama.focus();
    });

    function kartlariOlustur(veriler, hedef) {
        veriler.forEach((icerik) => {
            const kart = document.createElement("article");
            kart.className = "icerik-karti";

            const baslik = document.createElement("h2");
            baslik.textContent = icerik.baslik;

            const aciklama = document.createElement("p");
            aciklama.textContent = icerik.aciklama;

            const bilgi = document.createElement("p");
            bilgi.textContent = icerik.bilgi || "";

            kart.append(baslik, aciklama, bilgi);

            if (icerik.url) {
                try {
                    const hedefUrl = new URL(icerik.url);
                    if (hedefUrl.protocol === "http:" || hedefUrl.protocol === "https:") {
                        const link = document.createElement("a");
                        link.className = "kart-link";
                        link.href = hedefUrl.href;
                        link.target = "_blank";
                        link.rel = "noopener noreferrer";
                        link.textContent = "Resmi web sitesine git";
                        kart.appendChild(link);
                    }
                } catch (_hata) {
                    // Geçersiz URL için kartta yönlendirme gösterilmez.
                }
            }

            hedef.appendChild(kart);
        });
    }

    function filtreleVeGoster() {
        const sorgu = turkceKucukHarfeCevir(arama.value.trim());
        const kartlar = Array.from(kapsayici.children);

        // FİLTRE KOŞULU: yalnızca başlıkta arama yapılır.
        const eslesenler = icerikler.filter((icerik) => {
            const baslik = turkceKucukHarfeCevir(icerik.baslik);
            return baslik.includes(sorgu);
        });

        const eslesenIdler = new Set(eslesenler.map((icerik) => String(icerik.id)));
        kartlar.forEach((kart, indeks) => {
            const eslesiyor = eslesenIdler.has(String(icerikler[indeks].id));
            kart.hidden = !eslesiyor;
        });

        sayaç.textContent = `Sonuç sayısı: ${eslesenler.length}`;
        bosSonuc.hidden = eslesenler.length !== 0;

        // Sayaç metni değiştiğinde CSS vurgu animasyonunu yeniden tetikle.
        sayaç.classList.remove("vurgu");
        void sayaç.offsetWidth;
        sayaç.classList.add("vurgu");
    }

    function turkceKucukHarfeCevir(metin) {
        return metin
            .toLocaleLowerCase("tr")
            .replaceAll("\u0131", "i")
            .replaceAll("\u0307", "");
    }
}

// Ekle sayfasındaki formu API'ye gönderir.
async function kurEkleFormu() {
    const form = document.getElementById("icerik-formu");
    if (!form) {
        return;
    }

    const baslik = document.getElementById("baslik");
    const aciklama = document.getElementById("aciklama");
    const bilgi = document.getElementById("bilgi");
    const url = document.getElementById("url");
    const durum = document.getElementById("form-durumu");

    form.addEventListener("submit", async (olay) => {
        olay.preventDefault();

        if (!baslik.value.trim()) {
            durum.textContent = "Başlık boş olamaz.";
            baslik.focus();
            return;
        }

        if (!aciklama.value.trim()) {
            durum.textContent = "Açıklama boş olamaz.";
            aciklama.focus();
            return;
        }

        durum.textContent = "Kaydediliyor...";

        try {
            const yanit = await fetch("/api/icerikler", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    baslik: baslik.value.trim(),
                    aciklama: aciklama.value.trim(),
                    bilgi: bilgi.value.trim(),
                    url: url.value.trim() || null,
                }),
            });

            const veri = await yanit.json();
            if (!yanit.ok) {
                throw new Error(veri.hata || "Kayıt oluşturulamadı.");
            }

            durum.textContent = "Kaydedildi";
            form.reset();
            baslik.focus();
        } catch (hata) {
            durum.textContent = hata.message || "Kayıt oluşturulamadı.";
        }
    });
}

document.addEventListener("DOMContentLoaded", () => {
    yukleIcerikler();
    kurEkleFormu();
});
