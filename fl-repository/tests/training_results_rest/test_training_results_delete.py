from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_full_training_results


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    return TestClient(app)


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_training_results(_, client, test_full_training_results):
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    response = client.delete("/training-results/test_model/1.0/507f191e810c19729de860ea")
    
    assert response.status_code == 204


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_training_results_when_results_not_found(_, client):
    response = client.delete("/training-results/test_model/1.0/507f191e810c19729de860ea")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Training results do not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_training_results_when_unexpected_error(_, client, test_full_training_results):
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Unexpected error")):
            response = client.delete("/training-results/test_model/1.0/507f191e810c19729de860ea")
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while deleting the training results."}