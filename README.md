# Todo App dengan Flask, SQLAlchemy, dan Flask-Login

Aplikasi Todo List modular menggunakan Flask Blueprint, SQLAlchemy ORM, autentikasi via Flask-Login, serta siap diperluas ke lingkungan produksi.

## Persiapan Lingkungan

1. **Buat virtual environment (opsional tapi disarankan):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Salin berkas contoh environment:**
   ```bash
   copy .env.example .env
   ```
   Lalu ubah nilai `SECRET_KEY`, `DATABASE_URL`, dan konfigurasi lain sesuai kebutuhan.

## Menjalankan Aplikasi (Development)

```bash
set FLASK_APP=wsgi
set FLASK_CONFIG=development
flask run --debug
```

Aplikasi berjalan di `http://127.0.0.1:5000/`.

## Migrasi Database

Gunakan Flask-Migrate untuk menjaga data saat skema berubah:

```bash
set FLASK_APP=wsgi
flask db init            # sekali saja
flask db migrate -m "pesan"
flask db upgrade
```

Jika `AUTO_CREATE_DB=true` pada environment, aplikasi tetap bisa membuat tabel kosong otomatis (berguna untuk demo), namun migrasi tetap dianjurkan di produksi.

## Menjalankan dengan Waitress (Production-ready)

```bash
set FLASK_APP=wsgi
set FLASK_CONFIG=production
set USE_WAITRESS=true
set HOST=0.0.0.0
set PORT=8000
python wsgi.py
```

Biasanya Waitress dijalankan di belakang reverse proxy (misal Nginx) dengan HTTPS.

## Fitur Utama

- Registrasi dan login pengguna menggunakan Flask-Login.
- CRUD Todo per pengguna; setiap user hanya mengelola data miliknya.
- Terintegrasi dengan Flask-Migrate dan konfigurasi environment.
- Template berbasis Bootstrap 5 dan styling dasar di `static/styles.css`.

## Struktur Direktori

```
app/
  __init__.py
  config.py
  models.py
  auth/
    __init__.py
    routes.py
  todo/
    __init__.py
    routes.py
  templates/
    base.html
    auth/
      login.html
      register.html
    todo/
      list.html
      create.html
      edit.html
  static/
    styles.css
.env.example
requirements.txt
wsgi.py
README.md
```

## Catatan

- Default database memakai `sqlite:///todo.db`; ganti `DATABASE_URL` di `.env` untuk MySQL/PostgreSQL.
- Pastikan `SECRET_KEY` diganti saat produksi dan simpan di environment, bukan kode sumber; nilainya dipakai Flask untuk menandatangani session cookie, flash message, dan token CSRF sehingga login dan session tetap aman.
- Aktifkan logging sesuai kebutuhan via variabel `LOG_LEVEL`.
- Tambahkan pengujian dan monitoring sebelum rilis produksi.
- Jalankan aplikasi menggunakan WSGI server production (Waitress/Gunicorn) di belakang reverse proxy (misal Nginx) dan pastikan HTTPS diaktifkan.
- Gunakan Flask-Migrate (`flask db migrate`/`flask db upgrade`) setiap kali skema database berubah agar data produksi tetap aman.
- Matikan `AUTO_CREATE_DB` di produksi sehingga perubahan skema hanya dikelola lewat migrasi resmi.
