# Study with Nailong

Prototipe teman belajar dengan sembilan pose Nailong, animasi 2.5D, dan paralaks. Streamlit menampilkan antarmuka HTML, sementara JavaScript menjalankan animasi di browser.

## Jalankan lokal

Dengan Python 3.12 atau 3.13, buat virtual environment dan aktifkan sebelum memasang dependensi.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

`checkpoint.html` juga bisa dibuka langsung di browser. Halaman memuat atlas Erich sesuai sumber pada checkpoint awal dan memakai gambar tertanam untuk gerak 2.5D jika atlas tidak tersedia.

## Publikasikan di Streamlit Community Cloud

1. Push proyek ke repo GitHub `study-with-nailong`.
2. Masuk ke [Streamlit Community Cloud](https://share.streamlit.io/) dengan akun GitHub yang memiliki akses admin ke repo.
3. Pilih **Create app**, pilih repo dan branch, lalu isi **Main file path** dengan `streamlit_app.py`.
4. Klik **Deploy**.
