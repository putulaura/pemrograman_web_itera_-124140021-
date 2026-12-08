def test_tambah_dan_lihat_kategori(app):
    response = app.post_json("/api/kategori", {
        "nama": "Teknologi",
        "deskripsi": "Kategori teknologi"
    }, status=201)
    assert response.json["nama"] == "Teknologi"

    response = app.get("/api/kategori")
    assert len(response.json) == 1
    assert response.json[0]["nama"] == "Teknologi"

def test_tambah_buku_dan_detail(app):
    kategori = app.post_json("/api/kategori", {
        "nama": "Komputer",
        "deskripsi": "Buku komputer"
    }, status=201).json

    buku = app.post_json("/api/buku", {
        "judul": "Belajar Python",
        "penulis": "Andi",
        "tahun_terbit": 2024,
        "kategori_id": kategori["id"]
    }, status=201).json

    response = app.get("/api/buku/{}".format(buku["id"]))
    assert response.json["judul"] == "Belajar Python"
    assert response.json["kategori_id"] == kategori["id"]
