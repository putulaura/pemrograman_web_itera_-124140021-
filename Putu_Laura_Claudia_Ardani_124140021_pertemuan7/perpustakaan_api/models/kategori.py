from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from . import Base

class Kategori(Base):
    __tablename__ = "kategori"

    id = Column(Integer, primary_key=True)
    nama = Column(String(100), nullable=False, unique=True)
    deskripsi = Column(Text, nullable=True)

    buku = relationship("Buku", back_populates="kategori")
