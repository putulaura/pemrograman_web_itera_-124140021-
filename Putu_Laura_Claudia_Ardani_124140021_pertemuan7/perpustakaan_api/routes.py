def includeme(config):
    config.add_route("home", "/")
    config.add_route("kategori_list", "/api/kategori")
    config.add_route("kategori_detail", "/api/kategori/{id}")
    config.add_route("buku_list", "/api/buku")
    config.add_route("buku_detail", "/api/buku/{id}")
