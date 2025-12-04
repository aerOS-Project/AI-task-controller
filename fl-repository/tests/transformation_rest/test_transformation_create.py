from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_transformation_rest


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    return TestClient(app)


def test_create_transformation(client, test_transformation_rest):
    response = client.post("/transformation", json=test_transformation_rest)

    assert response.status_code == 201


def test_create_transformation_when_duplicate(client, test_transformation_rest):
    client.post("/transformation", json=test_transformation_rest)
    response = client.post("/transformation", json=test_transformation_rest)

    assert response.status_code == 400
    assert response.json() == {"detail": "Transformation already exists in the repository."}


def test_create_transformation_when_database_error(client, test_transformation_rest):
    with patch("application.service.database.MongoDb.client.repository.transformations.insert_one", side_effect=Exception("Database failure")):
        response = client.post("/transformation", json=test_transformation_rest)

        assert response.status_code == 500
        assert response.json() == {"detail": "An internal error occurred. Details: Couldn't add transformation test_transformation_id to the database."} 


