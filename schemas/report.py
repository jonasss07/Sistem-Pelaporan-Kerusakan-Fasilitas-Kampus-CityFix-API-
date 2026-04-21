from pydantic import BaseModel
from typing import Optional

class ReportBase(BaseModel):
    nama_fasilitas: str
    ruangan: str
    deskripsi_kerusakan: str

class ReportCreate(ReportBase):
    pass

class ReportUpdate(BaseModel):
    nama_fasilitas: Optional[str] = None
    ruangan: Optional[str] = None
    deskripsi_kerusakan: Optional[str] = None
    status: Optional[str] = None

class ReportResponse(ReportBase):
    id: int
    status: str
    user_id: int

    class Config:
        from_attributes = True
