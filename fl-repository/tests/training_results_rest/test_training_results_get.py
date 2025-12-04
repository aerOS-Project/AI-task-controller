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


def test_get_all_training_results(client, test_training_results):
    MongoDb.client.repository.results.insert_one(test_training_results)

    response = client.get("/training-results")

    assert response.status_code == 200
    assert response.json() == [{"model_name": "test_model", "model_version": "1.0", "training_id": "507f191e810c19729de860ea"}]


def test_get_all_training_results_when_empty(client):
    response = client.get("/training-results")

    assert response.status_code == 200
    assert response.json() == []


def test_get_all_training_results_when_unexpected_error(client):
    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find", side_effect=Exception("Unexpected error")):
            response = client.get("/training-results")
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while fetching training results."}


def test_get_results_list(client, test_training_results):
    MongoDb.client.repository.results.insert_one(test_training_results)
    
    response = client.get("/training-results/test_model/1.0")
        
    assert response.status_code == 200
    assert response.json() == [{"model_name": "test_model", "model_version": "1.0", "training_id": "507f191e810c19729de860ea"}]


def test_get_results_list_when_empty(client):
    response = client.get("/training-results/test_model/1.0")

    assert response.status_code == 200
    assert response.json() == []


def test_get_results_list_when_unexpected_error(client):
    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find", side_effect=Exception("Unexpected error")):
            response = client.get("/training-results/test_model/1.0")
            
            assert response.status_code == 500
            assert response.json() == {"detail": "A database error occurred while fetching training results."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_get_results_weights(mock_grid, client, test_full_training_results):
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    mock_file = MagicMock()
    mock_file.read.return_value = b"test weights data"
    mock_grid.return_value.get.return_value = mock_file

    response = client.get("/training-results/weights/test_model/1.0/507f191e810c19729de860ea")
    response_content = b"".join([chunk for chunk in response.iter_bytes()])

    assert response.status_code == 200
    assert response_content == b"dGVzdCB3ZWlnaHRzIGRhdGE="


@patch("gridfs.GridFS", return_value=MagicMock())
def test_get_results_weights_when_results_not_found(mock_grid, client):
    response = client.get("/training-results/weights/test_model/1.0/507f191e810c19729de860ea")

    assert response.status_code == 404
    assert response.json() == {"detail": "Training results do not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_get_results_weights_when_unexpected_error(_, client, test_full_training_results):
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    with pytest.raises(Exception):
        with mongomock.patch("gridfs.GridFS.get", side_effect=Exception("Unexpected error")):
            response = client.get("/training-results/weights/test_model/1.0/507f191e810c19729de860ea")
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while fetching training results weights."}