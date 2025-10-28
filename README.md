# Todo App dengan Flask, SQLAlchemy, dan Flask-Login

Aplikasi Todo List sederhana menggunakan Flask dengan struktur Blueprint, SQLAlchemy untuk ORM, serta autentikasi dasar via Flask-Login.

## Persiapan

1. **Buat virtual environment (opsional tapi disarankan):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

## Menjalankan Aplikasi

```bash
flask --app wsgi run --debug
```

Aplikasi akan berjalan di `http://127.0.0.1:5000/`.

## Fitur Utama

- Registrasi dan login pengguna menggunakan Flask-Login.
- CRUD Todo per pengguna (setiap pengguna hanya melihat dan mengelola todo miliknya).
- Struktur modular memakai Blueprint (`auth` dan `todo`).
- Template berbasis Bootstrap 5 untuk tampilan sederhana.

## Struktur Direktori

```
app/
  __init__.py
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
requirements.txt
wsgi.py
README.md
```

## Catatan

- Database menggunakan SQLite (`todo.db`) dan otomatis dibuat saat aplikasi pertama kali dijalankan.
- Untuk reset data, hapus file `instance/todo.db` (atau `todo.db` di root bila terbentuk di sana) lalu jalankan ulang aplikasi.
