from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_simple_model


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    return TestClient(app)


def test_create_model(client, test_simple_model):
    response = client.post("/model", json=test_simple_model)
    assert response.status_code == 201


def test_create_model_when_duplicate(client, test_simple_model):
    client.post("/model", json=test_simple_model)
    response = client.post("/model", json=test_simple_model)
    
    assert response.status_code == 400
    assert response.json() == {"detail": "Model already exists in the repository."}


def test_create_model_when_database_error(client, test_simple_model):
    with patch("application.service.database.MongoDb.client.repository.models.insert_one", side_effect=Exception("Database failure")):
        response = client.post("/model", json=test_simple_model)

        assert response.status_code == 500
        assert response.json() == {"detail": "An internal error occurred. Details: Model with name " +
                                   "test_model and version 1.0 could not be added to the database."}

