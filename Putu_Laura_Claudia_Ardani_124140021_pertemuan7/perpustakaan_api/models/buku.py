from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class Buku(Base):
    __tablename__ = "buku"

    id = Column(Integer, primary_key=True)
    judul = Column(String(150), nullable=False)
    penulis = Column(String(100), nullable=False)
    tahun_terbit = Column(Integer, nullable=False)
    kategori_id = Column(Integer, ForeignKey("kategori.id"), nullable=False)

    kategori = relationship("Kategori", back_populates="buku")
