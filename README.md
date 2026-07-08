# Platform Kelas

Aplikasi manajemen kelas sederhana berbasis Django. Fitur utama:
- Manajemen data siswa, guru, dan kelas
- Pencatatan absensi
- Pembuatan tugas dan input nilai
- Login untuk guru
- Dukungan multi-bahasa (Indonesia/English)

## Cara Menjalankan

1. Clone repo ini
2. Buat virtual environment: `python3 -m venv env`
3. Aktifkan: `source env/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Buat file `.env` dengan isi `SECRET_KEY=your-secret-key-here`
6. Jalankan migrasi: `python manage.py migrate`
7. Jalankan server: `python manage.py runserver`
