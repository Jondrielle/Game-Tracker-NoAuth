import os

from dotenv import load_dotenv
from sqlalchemy import text
from sqlmodel import create_engine

load_dotenv()


def test_database_connection():
    test_db_url = os.getenv("TEST_DATABASE_URL")

    assert test_db_url is not None

    test_engine = create_engine(test_db_url)

    with test_engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar() == 1
