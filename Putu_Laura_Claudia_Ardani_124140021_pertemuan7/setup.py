from setuptools import setup, find_packages

setup(
    name="perpustakaan_api",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "pyramid>=2.0.2",
        "waitress>=3.0.0",
        "sqlalchemy>=2.0.31",
        "psycopg2-binary>=2.9.10",
        "marshmallow>=3.19.0,<4.0.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={"paste.app_factory": ["main = perpustakaan_api:main"]},
)
