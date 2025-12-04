from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_strategy


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    app.client = MongoDb.client
    return TestClient(app)


def test_create_strategy(client, test_strategy):
    response = client.post("/strategy", json=test_strategy)

    assert response.status_code == 201


def test_create_strategy_when_duplicate(client, test_strategy):
    client.post("/strategy", json=test_strategy)
    response = client.post("/strategy", json=test_strategy)
    
    assert response.status_code == 400
    assert response.json() == {"detail": "Strategy already exists in the repository."}


def test_create_strategy_when_database_error(client, test_strategy):
    with patch("application.service.database.MongoDb.client.repository.strategies.insert_one", side_effect=Exception("Database failure")):
        response = client.post("/strategy", json=test_strategy)

        assert response.status_code == 500
        assert response.json() == {"detail": "An internal error occurred. Details: Couldn't add strategy test_strategy to the database."}