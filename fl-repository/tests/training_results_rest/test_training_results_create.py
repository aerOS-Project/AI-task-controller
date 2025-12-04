from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_training_results, test_full_training_results


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    return TestClient(app)


def test_create_training_results(client, test_training_results):
    response = client.post("/training-results", json=test_training_results)

    assert response.status_code == 201


def test_create_training_results_when_duplicate(client, test_training_results, test_full_training_results):
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    response = client.post("/training-results", json=test_training_results)

    assert response.status_code == 400
    assert response.json() == {"detail": "Training results already exist in the repository."}


def test_create_training_results_when_database_error(client, test_training_results):
    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.results.insert_one", side_effect=Exception("Database failure")):
            response = client.post("/training-results", json=test_training_results)

            assert response.status_code == 500
            assert response.json() == {"detail": "An internal error occurred. Details: Training results with training id " +
                                   "507f191e810c19729de860ea could not be added to the database."}
            