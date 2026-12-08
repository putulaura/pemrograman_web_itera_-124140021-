import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from webtest import TestApp
from pyramid.config import Configurator
from perpustakaan_api.models import Base
from perpustakaan_api.routes import includeme

@pytest.fixture
def app():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    def get_db(request):
        session = Session()
        request.add_finished_callback(lambda req: session.close())
        return session
    with Configurator() as config:
        config.add_request_method(get_db, "dbsession", reify=True)
        config.include(includeme)
        config.scan("perpustakaan_api.views")
        wsgi = config.make_wsgi_app()
    test_app = TestApp(wsgi)
    test_app.engine = engine
    yield test_app
    Base.metadata.drop_all(engine)
    engine.dispose()
