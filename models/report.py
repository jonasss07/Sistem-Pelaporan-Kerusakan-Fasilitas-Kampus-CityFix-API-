from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    nama_fasilitas = Column(String, index=True)
    ruangan = Column(String)
    deskripsi_kerusakan = Column(String)
    status = Column(String, default="Pending")
    
    user_id = Column(Integer, ForeignKey("users.id"))

    # Relasi balik ke User (Many-to-One)
    pembuat = relationship("User", back_populates="laporan")
