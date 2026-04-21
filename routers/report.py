from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.report import Report
from models.user import User
from schemas.report import ReportCreate, ReportUpdate, ReportResponse
from auth.jwt_handler import get_current_user

router = APIRouter(prefix="/reports", tags=["Reports"])


# ---------------------------------------------------------------------------
# CREATE — Buat laporan baru (hanya user yang login)
# ---------------------------------------------------------------------------
@router.post("/", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
def create_report(
    report: ReportCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Buat laporan kerusakan fasilitas baru. Hanya bisa dilakukan oleh user yang sudah login."""
    new_report = Report(
        nama_fasilitas=report.nama_fasilitas,
        ruangan=report.ruangan,
        deskripsi_kerusakan=report.deskripsi_kerusakan,
        status="Pending",
        user_id=current_user.id,
    )
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    return new_report


# ---------------------------------------------------------------------------
# READ ALL — Ambil semua laporan (user yang login dapat melihat semua)
# ---------------------------------------------------------------------------
@router.get("/", response_model=List[ReportResponse])
def get_all_reports(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Ambil semua laporan. Dapat diakses oleh semua user yang sudah login."""
    reports = db.query(Report).all()
    return reports


# ---------------------------------------------------------------------------
# READ ONE — Ambil satu laporan berdasarkan ID
# ---------------------------------------------------------------------------
@router.get("/{report_id}", response_model=ReportResponse)
def get_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Ambil detail satu laporan berdasarkan ID."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Laporan dengan ID {report_id} tidak ditemukan",
        )
    return report


# ---------------------------------------------------------------------------
# UPDATE — Update laporan (hanya pembuat laporan)
# ---------------------------------------------------------------------------
@router.put("/{report_id}", response_model=ReportResponse)
def update_report(
    report_id: int,
    report_data: ReportUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update laporan. Hanya pembuat laporan yang bisa mengubahnya."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Laporan dengan ID {report_id} tidak ditemukan",
        )

    # Hanya pembuat laporan yang boleh update
    if report.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Anda tidak memiliki izin untuk mengubah laporan ini",
        )

    # Update hanya field yang dikirim (partial update)
    if report_data.nama_fasilitas is not None:
        report.nama_fasilitas = report_data.nama_fasilitas
    if report_data.ruangan is not None:
        report.ruangan = report_data.ruangan
    if report_data.deskripsi_kerusakan is not None:
        report.deskripsi_kerusakan = report_data.deskripsi_kerusakan
    if report_data.status is not None:
        report.status = report_data.status

    db.commit()
    db.refresh(report)
    return report


# ---------------------------------------------------------------------------
# DELETE — Hapus laporan (hanya pembuat laporan)
# ---------------------------------------------------------------------------
@router.delete("/{report_id}", status_code=status.HTTP_200_OK)
def delete_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Hapus laporan. Hanya pembuat laporan yang bisa menghapusnya."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Laporan dengan ID {report_id} tidak ditemukan",
        )

    # Hanya pembuat laporan yang boleh hapus
    if report.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Anda tidak memiliki izin untuk menghapus laporan ini",
        )

    db.delete(report)
    db.commit()
    return {"message": f"Laporan ID {report_id} berhasil dihapus"}


# ---------------------------------------------------------------------------
# READ MY REPORTS — Ambil hanya laporan milik user yang sedang login
# ---------------------------------------------------------------------------
@router.get("/my/reports", response_model=List[ReportResponse])
def get_my_reports(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Ambil semua laporan milik user yang sedang login."""
    reports = db.query(Report).filter(Report.user_id == current_user.id).all()
    return reports
