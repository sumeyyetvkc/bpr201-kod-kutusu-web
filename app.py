import sqlite3
from pathlib import Path
from urllib.parse import urlparse

from flask import (
    Flask,
    g,
    jsonify,
    render_template,
    request,
)
from werkzeug.exceptions import HTTPException


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATABASE = DATA_DIR / "site.db"
SCHEMA_FILE = BASE_DIR / "schema.sql"

app = Flask(__name__)


def init_db() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE)
    try:
        connection.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))
        columns = {
            row[1] for row in connection.execute("PRAGMA table_info(icerik)")
        }
        if "url" not in columns:
            connection.execute("ALTER TABLE icerik ADD COLUMN url TEXT")
        connection.commit()
    finally:
        connection.close()


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        connection = sqlite3.connect(DATABASE)
        connection.row_factory = sqlite3.Row
        g.db = connection
    return g.db


@app.before_request
def open_db_connection() -> None:
    get_db()


@app.teardown_appcontext
def close_db_connection(_exception: Exception | None) -> None:
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


@app.errorhandler(Exception)
def handle_unexpected_error(error: Exception):
    if isinstance(error, HTTPException):
        return jsonify({"hata": error.description}), error.code

    app.logger.exception("Beklenmeyen hata oluştu", exc_info=error)
    return jsonify({"hata": "Beklenmeyen bir hata oluştu."}), 500


@app.get("/")
def ana_sayfa():
    row = get_db().execute(
        "SELECT COUNT(*) AS sayi FROM icerik"
    ).fetchone()
    return render_template("index.html", icerik_sayisi=row["sayi"])


@app.get("/icerikler")
def icerikler_sayfasi():
    return render_template("icerikler.html")


@app.get("/ekle")
def ekle_sayfasi():
    return render_template("ekle.html")


@app.get("/hakkinda")
def hakkinda_sayfasi():
    return render_template("hakkinda.html")


@app.get("/api/icerikler")
def api_icerikler_get():
    rows = get_db().execute(
        """
        SELECT id, baslik, aciklama, bilgi, url, olusturma
        FROM icerik
        ORDER BY id
        """
    ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.post("/api/icerikler")
def api_icerikler_post():
    veri = request.get_json(silent=True)
    if not isinstance(veri, dict):
        return jsonify({"hata": "JSON gövdesi gereklidir."}), 400

    baslik = veri.get("baslik")
    aciklama = veri.get("aciklama")

    if not isinstance(baslik, str) or not baslik.strip():
        return jsonify({"hata": "Başlık boş veya eksik olamaz."}), 400

    if not isinstance(aciklama, str) or not aciklama.strip():
        return jsonify({"hata": "Açıklama boş veya eksik olamaz."}), 400

    baslik = baslik.strip()
    aciklama = aciklama.strip()

    if len(baslik) > 200:
        return jsonify({"hata": "Başlık en fazla 200 karakter olabilir."}), 400

    bilgi = veri.get("bilgi")
    if bilgi is not None and not isinstance(bilgi, str):
        return jsonify({"hata": "Bilgi metin biçiminde olmalıdır."}), 400

    url = veri.get("url")
    if url is not None and not isinstance(url, str):
        return jsonify({"hata": "URL metin biçiminde olmalıdır."}), 400

    url = url.strip() if isinstance(url, str) else None
    if url:
        parsed_url = urlparse(url)
        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            return jsonify({"hata": "URL http veya https ile başlamalıdır."}), 400
    else:
        url = None

    cursor = get_db().execute(
        """
        INSERT INTO icerik (baslik, aciklama, bilgi, url)
        VALUES (?, ?, ?, ?)
        """,
        (baslik, aciklama, bilgi, url),
    )
    get_db().commit()

    row = get_db().execute(
        """
        SELECT id, baslik, aciklama, bilgi, url, olusturma
        FROM icerik
        WHERE id = ?
        """,
        (cursor.lastrowid,),
    ).fetchone()

    return jsonify(dict(row)), 201


init_db()


if __name__ == "__main__":
    app.run(debug=True)
