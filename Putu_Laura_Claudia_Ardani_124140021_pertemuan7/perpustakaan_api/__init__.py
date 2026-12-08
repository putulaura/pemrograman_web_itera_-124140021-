
import os
from dotenv import load_dotenv
from pyramid.config import Configurator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def database_url():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    load_dotenv(os.path.join(project_root, ".env"), override=True)

    url = os.getenv("DATABASE_URL")

    if not url:
        raise RuntimeError("DATABASE_URL tidak ditemukan di file .env")

    return url


def main(global_config, **settings):
    engine = create_engine(database_url(), pool_pre_ping=True)
    Session = sessionmaker(bind=engine, expire_on_commit=False)

    def get_db(request):
        session = Session()
        request.add_finished_callback(lambda req: session.close())
        return session

    with Configurator(settings=settings) as config:
        config.add_request_method(get_db, "dbsession", reify=True)
        config.include(".routes")
        config.scan(".views")
        return config.make_wsgi_app()
