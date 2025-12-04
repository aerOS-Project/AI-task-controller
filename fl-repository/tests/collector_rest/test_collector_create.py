from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_collector


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    return TestClient(app)


def test_create_collector(client, test_collector):
    response = client.post("/collector", json=test_collector)

    assert response.status_code == 201


def test_create_collector_when_duplicate(client, test_collector):
    client.post("/collector", json=test_collector)
    response = client.post("/collector", json=test_collector)

    assert response.status_code == 400
    assert response.json() == {"detail": "Collector already exists in the repository."}


def test_create_collector_when_database_error(client, test_collector):
    with patch("application.service.database.MongoDb.client.repository.collectors.insert_one", side_effect=Exception("Database failure")):
        response = client.post("/collector", json=test_collector)

        assert response.status_code == 500
        assert response.json() == {"detail": "An internal error occurred. Details: Couldn't add collector test_collector 1 to the database."}