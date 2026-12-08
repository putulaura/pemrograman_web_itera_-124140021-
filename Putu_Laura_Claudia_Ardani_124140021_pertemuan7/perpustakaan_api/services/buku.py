from ..models.buku import Buku

class BukuService:
    @staticmethod
    def semua(db):
        return db.query(Buku).order_by(Buku.id).all()

    @staticmethod
    def detail(db, item_id):
        return db.get(Buku, item_id)

    @staticmethod
    def tambah(db, data):
        item = Buku(**data)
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
