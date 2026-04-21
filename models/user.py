from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String)
    nim = Column(String, unique=True, index=True)
    password_hashed = Column(String)

    # Relasi ke Report (One-to-Many)
    laporan = relationship("Report", back_populates="pembuat")
