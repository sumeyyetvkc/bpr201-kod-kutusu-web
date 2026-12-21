import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATABASE = DATA_DIR / "site.db"
SCHEMA_FILE = BASE_DIR / "schema.sql"


ORNEK_KAYITLAR = [
    (
        "Visual Studio Code",
        "Visual Studio Code, yazılım geliştirme için hafif ve güçlü bir kod düzenleyicisidir. "
        "Eklentiler sayesinde farklı programlama dillerini ve iş akışlarını destekler.",
        "Kategori: Kod düzenleyici · Kullanım alanı: Kod yazma ve hata ayıklama",
        "https://code.visualstudio.com/",
    ),
    (
        "Git",
        "Git, kaynak kod değişikliklerini güvenli biçimde izleyen dağıtık bir sürüm kontrol sistemidir. "
        "Birden fazla geliştiricinin aynı proje üzerinde düzenli çalışmasını sağlar.",
        "Kategori: Sürüm kontrolü · Kullanım alanı: Kod geçmişini yönetme",
        "https://git-scm.com/",
    ),
    (
        "GitHub Copilot",
        "GitHub Copilot, yazdığınız kod bağlamından yararlanarak öneriler üreten bir yapay zekâ aracıdır. "
        "Tekrar eden kodları yazarken hız kazanmanıza ve yeni örnekleri keşfetmenize yardımcı olur.",
        "Kategori: Yapay zekâ geliştirme aracı · Kullanım alanı: Kod tamamlama ve öneri",
        "https://github.com/features/copilot",
    ),
    (
        "Postman",
        "Postman, HTTP API'lerini oluşturma, gönderme ve inceleme işlemlerini kolaylaştıran bir araçtır. "
        "İstekleri düzenleyerek yanıtları görmenize ve API davranışlarını test etmenize yardımcı olur.",
        "Kategori: API istemcisi · Kullanım alanı: API testi ve belgeleme",
        "https://www.postman.com/",
    ),
    (
        "Python",
        "Python, okunabilir sözdizimiyle öğrenmesi kolay bir genel amaçlı programlama dilidir. "
        "Web geliştirme, otomasyon, veri analizi ve yapay zekâ gibi birçok alanda kullanılır.",
        "Kategori: Programlama dili · Kullanım alanı: Uygulama geliştirme ve otomasyon",
        "https://www.python.org/",
    ),
    (
        "Docker",
        "Docker, uygulamaları taşıma bilir kapsayıcılara paketleyerek tutarlı çalışma ortamları oluşturur. "
        "Bağımlılıkları izole eder ve uygulamaların farklı bilgisayarlarda aynı şekilde çalışmasını kolaylaştırır.",
        "Kategori: Kapsayıcı teknolojisi · Kullanım alanı: Uygulama paketleme ve dağıtım",
        "https://www.docker.com/",
    ),
    (
        "Figma",
        "Figma, tarayıcı üzerinden çalışan işbirlikçi bir arayüz tasarım aracıdır. "
        "Ekip üyeleri aynı tasarım üzerinde birlikte çalışabilir ve prototipleri paylaşabilir.",
        "Kategori: Tasarım aracı · Kullanım alanı: Arayüz tasarımı ve prototipleme",
        "https://www.figma.com/",
    ),
    (
        "Obsidian",
        "Obsidian, Markdown dosyalarını birbirine bağlayan kişisel bir bilgi yönetim aracıdır. "
        "Notlar arasındaki ilişkileri görerek fikirlerinizi ve öğrenme kaynaklarınızı düzenlemenizi sağlar.",
        "Kategori: Not alma · Kullanım alanı: Kişisel bilgi yönetimi",
        "https://obsidian.md/",
    ),
    (
        "Notion",
        "Notion, not, görev ve veri tablosu özelliklerini tek çalışma alanında birleştiren bir araçtır. "
        "Kişisel projelerden ekip planlamasına kadar farklı içerikleri düzenli biçimde yönetmenizi sağlar.",
        "Kategori: Üretkenlik · Kullanım alanı: Not, proje ve görev yönetimi",
        "https://www.notion.so/",
    ),
    (
        "DB Browser for SQLite",
        "DB Browser for SQLite, SQLite veritabanlarını grafik arayüz üzerinden incelemeye yarar. "
        "Tabloları görüntüleyebilir, sorgu çalıştırabilir ve verileri kolayca düzenleyebilirsiniz.",
        "Kategori: Veritabanı aracı · Kullanım alanı: SQLite veri inceleme ve sorgulama",
        "https://sqlitebrowser.org/",
    ),
]


def seed_database() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE)
    try:
        connection.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))
        columns = {
            row[1] for row in connection.execute("PRAGMA table_info(icerik)")
        }
        if "url" not in columns:
            connection.execute("ALTER TABLE icerik ADD COLUMN url TEXT")

        kayit_sayisi = connection.execute(
            "SELECT COUNT(*) FROM icerik"
        ).fetchone()[0]

        if kayit_sayisi == 0:
            connection.executemany(
                """
                INSERT INTO icerik (baslik, aciklama, bilgi, url)
                VALUES (?, ?, ?, ?)
                """,
                ORNEK_KAYITLAR,
            )
        else:
            for baslik, _aciklama, _bilgi, url in ORNEK_KAYITLAR:
                connection.execute(
                    "UPDATE icerik SET url = ? WHERE baslik = ?",
                    (url, baslik),
                )

        connection.commit()
    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()
