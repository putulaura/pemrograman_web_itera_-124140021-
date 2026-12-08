from ..models.kategori import Kategori

class KategoriService:
    @staticmethod
    def semua(db):
        return db.query(Kategori).order_by(Kategori.id).all()

    @staticmethod
    def detail(db, item_id):
        return db.get(Kategori, item_id)

    @staticmethod
    def tambah(db, data):
        item = Kategori(**data)
        db.add(item)
        db.flush()
        return item

    @staticmethod
    def ubah(db, item, data):
        for key, value in data.items():
            setattr(item, key, value)
        db.flush()
        return item

    @staticmethod
    def hapus(db, item):
        db.delete(item)
        db.flush()
