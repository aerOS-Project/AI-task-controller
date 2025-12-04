from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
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


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_results(_, client, test_training_results):
    MongoDb.client.repository.results.insert_one(test_training_results)
    test_file = {"file": ("results.pth", b"test results data", "application/octet-stream")}
    
    response = client.put("/training-results/test_model/1.0/507f191e810c19729de860ea/507f191e810c19729de860ed", files=test_file)
    result = MongoDb.client.repository.results.find_one(test_training_results)

    assert response.status_code == 204
    assert "weights_id" in result


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_results_when_results_not_found(_, client):
    test_file = {"file": ("results.pth", b"test results data", "application/octet-stream")}
    
    response = client.put("/training-results/test_model/1.0/507f191e810c19729de860ea/507f191e810c19729de860ed", files=test_file)

    assert response.status_code == 404
    assert response.json() == {"detail": "Training results do not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_results_when_unexpected_error(_, client, test_full_training_results):
    MongoDb.client.repository.results.insert_one(test_full_training_results)
    
    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Database error")):
            test_file = {"file": ("results.pth", b"test results data", "application/octet-stream")}
            response = client.put("/training-results/test_model/1.0/507f191e810c19729de860ea/507f191e810c19729de860ed", files=test_file)
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while updating the training results."}

            