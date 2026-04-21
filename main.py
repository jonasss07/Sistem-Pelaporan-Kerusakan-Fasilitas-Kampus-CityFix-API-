"""
main.py - Aplikasi FastAPI: Sistem Pelaporan Fasilitas Kampus
=============================================================
Nama   : Jonas Ba'ka
NIM    : h071241031
"""

from fastapi import FastAPI
from database import Base, engine

# Import semua model agar SQLAlchemy mengenali tabel sebelum create_all
from models import user, report  # noqa: F401

# Import semua router
from routers import auth as auth_router
from routers import report as report_router

# ---------------------------------------------------------------------------
# Inisialisasi tabel di database (buat otomatis jika belum ada)
# ---------------------------------------------------------------------------
Base.metadata.create_all(bind=engine)

# ---------------------------------------------------------------------------
# Inisialisasi Aplikasi FastAPI
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Sistem Pelaporan Fasilitas Kampus",
    description=(
        "API untuk pelaporan kerusakan fasilitas kampus. "
        "Mahasiswa dapat membuat laporan kerusakan, dan laporan dapat dikelola oleh pemiliknya.\n\n"
        "## Panduan Penggunaan\n"
        "1. **Register** — Buat akun baru via `POST /register`\n"
        "2. **Login** — Dapatkan token JWT via `POST /login`\n"
        "3. **Authorize** — Klik tombol 🔒 Authorize, isi token, klik Authorize\n"
        "4. **CRUD Reports** — Gunakan endpoint `/reports` untuk kelola laporan"
    ),
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# Daftarkan Router
# ---------------------------------------------------------------------------
app.include_router(auth_router.router)
app.include_router(report_router.router)

# ---------------------------------------------------------------------------
# Root Endpoint
# ---------------------------------------------------------------------------
@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Selamat datang di API Sistem Pelaporan Fasilitas Kampus!",
        "nama": "Jonas Ba'ka",
        "nim": "h071241031",
        "docs": "/docs",
        "redoc": "/redoc",
    }
