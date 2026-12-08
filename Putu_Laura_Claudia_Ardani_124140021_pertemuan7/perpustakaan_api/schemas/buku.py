from marshmallow import Schema, fields, validate

class BukuSchema(Schema):
    id = fields.Integer(dump_only=True)
    judul = fields.String(required=True, validate=validate.Length(min=2, max=150))
    penulis = fields.String(required=True, validate=validate.Length(min=2, max=100))
    tahun_terbit = fields.Integer(required=True, validate=validate.Range(min=1000, max=2100))
    kategori_id = fields.Integer(required=True, validate=validate.Range(min=1))
