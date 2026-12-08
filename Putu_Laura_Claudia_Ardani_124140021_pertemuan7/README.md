# Praktikum PAW Pertemuan 7 - Manajemen Perpustakaan

**Nama:** Putu Laura Claudia Ardani  
**NIM:** 124140021  
**Kelas:** RB

## Deskripsi

Aplikasi ini merupakan REST API sederhana untuk mengelola kategori dan buku perpustakaan. Satu kategori dapat memiliki banyak buku. Tabel `buku` memiliki foreign key `kategori_id` yang terhubung ke tabel `kategori`.

## Fitur

- CRUD kategori: tambah, lihat semua, lihat detail, ubah, dan hapus.
- CRUD buku: tambah, lihat semua, lihat detail, ubah, dan hapus.
- Validasi input menggunakan Marshmallow.
- Pemisahan logika bisnis menggunakan service layer.
- Pengelolaan model dan relasi menggunakan SQLAlchemy.
- Migrasi database menggunakan Alembic.
- Pengujian endpoint menggunakan pytest dan WebTest.

## 1. Persiapan

Gunakan Python dan PostgreSQL yang kompatibel dengan dependensi proyek.

Buat virtual environment:

```bash
python -m venv venv
```

Aktifkan virtual environment pada Windows:

```bash
venv\Scripts\activate
```

Untuk macOS/Linux:

```bash
source venv/bin/activate
```

Install dependensi:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## 2. Konfigurasi Database

Buat database PostgreSQL bernama `perpustakaan_db`, kemudian salin file `.env.example` menjadi `.env`.

Buat database menggunakan perintah:

```bash
createdb -U postgres perpustakaan_db
```

Sesuaikan konfigurasi koneksi database pada file `.env`:

```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/perpustakaan_db
```

Sesuaikan username, password, host, port, dan nama database dengan konfigurasi PostgreSQL masing-masing.

## 3. Migrasi Alembic

Jalankan migrasi dari folder utama proyek:

```bash
python -m alembic upgrade head
```

File migrasi awal tersedia di:

`perpustakaan_api/alembic/versions/0001_create_kategori_buku.py`

Jika terdapat perubahan model pada tahap berikutnya, buat migrasi baru menggunakan:

```bash
python -m alembic revision --autogenerate -m "Deskripsi perubahan"
python -m alembic upgrade head
```

## 4. Menjalankan Server

Jalankan server menggunakan perintah:

```bash
python -m pyramid.scripts.pserve development.ini --reload
```

Server berjalan pada alamat:

`http://localhost:6543`

## 5. Endpoint API

### Kategori

| Method | Endpoint             | Keterangan                  |
| ------ | -------------------- | --------------------------- |
| GET    | `/api/kategori`      | Menampilkan semua kategori  |
| POST   | `/api/kategori`      | Menambahkan kategori        |
| GET    | `/api/kategori/{id}` | Menampilkan detail kategori |
| PUT    | `/api/kategori/{id}` | Mengubah kategori           |
| DELETE | `/api/kategori/{id}` | Menghapus kategori          |

Contoh request POST kategori:

```json
{
  "nama": "Teknologi",
  "deskripsi": "Buku tentang teknologi"
}
```

### Buku

| Method | Endpoint         | Keterangan              |
| ------ | ---------------- | ----------------------- |
| GET    | `/api/buku`      | Menampilkan semua buku  |
| POST   | `/api/buku`      | Menambahkan buku        |
| GET    | `/api/buku/{id}` | Menampilkan detail buku |
| PUT    | `/api/buku/{id}` | Mengubah buku           |
| DELETE | `/api/buku/{id}` | Menghapus buku          |

Contoh request POST buku:

```json
{
  "judul": "Belajar Python",
  "penulis": "Andi",
  "tahun_terbit": 2024,
  "kategori_id": 1
}
```

## 6. Menjalankan Unit Test

Jalankan pengujian menggunakan perintah:

```bash
python -m pytest
```

Pengujian menggunakan database SQLite sementara sehingga tidak mengubah data pada database PostgreSQL.

## 7. Catatan

- File `.env` tidak perlu diunggah ke GitHub karena berisi konfigurasi database pribadi.
- Folder `venv/` dan `__pycache__/` tidak perlu diunggah.
- Folder `.pytest_cache/` dan file lokal lainnya juga tidak perlu diunggah.
- Gunakan file `.env.example` sebagai contoh konfigurasi database.
- Pastikan database PostgreSQL sudah dibuat dan konfigurasi `.env` sudah disesuaikan sebelum menjalankan aplikasi.
