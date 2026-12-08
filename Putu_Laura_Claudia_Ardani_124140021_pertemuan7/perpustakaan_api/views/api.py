from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent
from ..schemas.kategori import KategoriSchema
from ..schemas.buku import BukuSchema
from ..services.kategori import KategoriService
from ..services.buku import BukuService
from ..models.kategori import Kategori
from ..models.buku import Buku

@view_config(route_name="home", request_method="GET", renderer="json")
def home(request):
    return {"status": "ok", "app": "Manajemen Perpustakaan API"}

def read_payload(request, schema, partial=False):
    try:
        return schema.load(request.json_body, partial=partial)
    except (ValidationError, ValueError) as err:
        errors = err.messages if isinstance(err, ValidationError) else {"body": ["JSON tidak valid"]}
        raise HTTPBadRequest(json={"errors": errors})

# KATEGORI
@view_config(route_name="kategori_list", request_method="GET", renderer="json")
def kategori_semua(request):
    return KategoriSchema(many=True).dump(KategoriService.semua(request.dbsession))

@view_config(route_name="kategori_list", request_method="POST", renderer="json")
def kategori_tambah(request):
    data = read_payload(request, KategoriSchema())
    if request.dbsession.query(Kategori).filter_by(nama=data["nama"]).first():
        raise HTTPBadRequest(json={"errors": {"nama": ["Nama kategori sudah digunakan"]}})
    item = KategoriService.tambah(request.dbsession, data)
    request.dbsession.commit()
    request.response.status = 201
    return KategoriSchema().dump(item)

@view_config(route_name="kategori_detail", request_method="GET", renderer="json")
def kategori_detail(request):
    item = KategoriService.detail(request.dbsession, int(request.matchdict["id"]))
    if not item:
        raise HTTPNotFound(json={"message": "Kategori tidak ditemukan"})
    return KategoriSchema().dump(item)

@view_config(route_name="kategori_detail", request_method="PUT", renderer="json")
def kategori_ubah(request):
    item = KategoriService.detail(request.dbsession, int(request.matchdict["id"]))
    if not item:
        raise HTTPNotFound(json={"message": "Kategori tidak ditemukan"})
    data = read_payload(request, KategoriSchema(), partial=True)
    item = KategoriService.ubah(request.dbsession, item, data)
    request.dbsession.commit()
    return KategoriSchema().dump(item)

@view_config(route_name="kategori_detail", request_method="DELETE")
def kategori_hapus(request):
    item = KategoriService.detail(request.dbsession, int(request.matchdict["id"]))
    if not item:
        raise HTTPNotFound(json={"message": "Kategori tidak ditemukan"})
    if item.buku:
        raise HTTPBadRequest(json={"message": "Kategori masih digunakan oleh buku"})
    KategoriService.hapus(request.dbsession, item)
    request.dbsession.commit()
    return HTTPNoContent()

# BUKU
@view_config(route_name="buku_list", request_method="GET", renderer="json")
def buku_semua(request):
    return BukuSchema(many=True).dump(BukuService.semua(request.dbsession))

@view_config(route_name="buku_list", request_method="POST", renderer="json")
def buku_tambah(request):
    data = read_payload(request, BukuSchema())
    if not request.dbsession.get(Kategori, data["kategori_id"]):
        raise HTTPBadRequest(json={"errors": {"kategori_id": ["Kategori tidak ditemukan"]}})
    item = BukuService.tambah(request.dbsession, data)
    request.dbsession.commit()
    request.response.status = 201
    return BukuSchema().dump(item)

@view_config(route_name="buku_detail", request_method="GET", renderer="json")
def buku_detail(request):
    item = BukuService.detail(request.dbsession, int(request.matchdict["id"]))
    if not item:
        raise HTTPNotFound(json={"message": "Buku tidak ditemukan"})
    return BukuSchema().dump(item)

@view_config(route_name="buku_detail", request_method="PUT", renderer="json")
def buku_ubah(request):
    item = BukuService.detail(request.dbsession, int(request.matchdict["id"]))
    if not item:
        raise HTTPNotFound(json={"message": "Buku tidak ditemukan"})
    data = read_payload(request, BukuSchema(), partial=True)
    if "kategori_id" in data and not request.dbsession.get(Kategori, data["kategori_id"]):
        raise HTTPBadRequest(json={"errors": {"kategori_id": ["Kategori tidak ditemukan"]}})
    item = BukuService.ubah(request.dbsession, item, data)
    request.dbsession.commit()
    return BukuSchema().dump(item)

@view_config(route_name="buku_detail", request_method="DELETE")
def buku_hapus(request):
    item = BukuService.detail(request.dbsession, int(request.matchdict["id"]))
    if not item:
        raise HTTPNotFound(json={"message": "Buku tidak ditemukan"})
    BukuService.hapus(request.dbsession, item)
    request.dbsession.commit()
    return HTTPNoContent()
