from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import pytest
from scan_order import models
from scan_order.database import Base
import scan_order.dal as dal
from fastapi.testclient import TestClient
from scan_order import app


@pytest.fixture
def db(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'scan.db'}")

    Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine, expire_on_commit=False)
    monkeypatch.setattr(dal, "SessionLocal", test_session)

    with TestClient(app) as client:
        yield client
