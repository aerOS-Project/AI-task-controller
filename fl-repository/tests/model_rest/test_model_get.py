from dotenv import load_dotenv
load_dotenv()

import pytest
import logging
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_simple_model, test_simple_model_2, test_full_model, test_model_file, test_model_file_2, test_model_file_rest


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 

@pytest.fixture
def client(mongo_mock):
    MongoDb.open_connection()
    return TestClient(app)


def test_get_model_list(client, test_simple_model, test_simple_model_2):
    MongoDb.client.repository.models.insert_one(test_simple_model)
    MongoDb.client.repository.models.insert_one(test_simple_model_2)

    response = client.get("/model")

    assert response.status_code == 200
    assert {"model_name": "test_model", "model_version": "1.0"} in response.json()
    assert {"model_name": "test_model", "model_version": "2.0"} in response.json()


def test_get_model_list_when_training_flag(client, test_simple_model, test_simple_model_2):
    MongoDb.client.repository.models.insert_one(test_simple_model)
    MongoDb.client.repository.models.insert_one(test_simple_model_2)
    MongoDb.client.repository.results.insert_one(test_simple_model)

    response = client.get("/model?trained=true")

    assert response.status_code == 200
    assert {"model_name": "test_model", "model_version": "1.0"} in response.json()
    assert {"model_name": "test_model", "model_version": "2.0"} not in response.json()


def test_get_available_models(client, test_model_file, test_model_file_2):
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file)
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file_2)

    response = client.get("/models/available")

    assert response.status_code == 200
    assert {"filename": "test_model.pth", "model_name": "test_model", "model_version": "1.0", "uploadDate": "2021-01-01T00:00:00Z"} in response.json()
    assert {"filename": "test_model_2.pth", "model_name": "test_model", "model_version": "2.0", "uploadDate": "2021-01-10T00:00:00Z"} in response.json()


def test_get_available_models_when_empty(client):
    response = client.get("/models/available")

    assert response.status_code == 200
    assert response.json() == []


@patch("gridfs.GridFSBucket")
def test_get_model(mock_gridfs, client, test_full_model):
    MongoDb.client.repository.models.insert_one(test_full_model)

    mock_file_handler = MagicMock()
    mock_file_handler.readline.side_effect = [b"test data\n", b""]
    mock_gridfs.return_value.open_download_stream.return_value = mock_file_handler
    
    response = client.get("/model/test_model/1.0")
    response_content = b"".join([chunk for chunk in response.iter_bytes()])

    assert response.status_code == 200
    assert response_content == b"test data\n"


def test_get_model_when_model_not_found(client):
    response = client.get("/model/test_model/1.0")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Model does not exist in the repository."}


def test_get_model_when_missing_model_id(client, test_simple_model):
    MongoDb.client.repository.models.insert_one(test_simple_model)
    response = client.get("/model/test_model/1.0")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Model does not have object's data in the repository."}


@patch("gridfs.GridFSBucket", return_value=MagicMock())
@patch("gridfs.GridFSBucket.open_download_stream", side_effect=Exception("Error opening file"))
def test_get_model_when_unexpected_error(_g, _m, client, test_full_model):
    MongoDb.client.repository.models.insert_one(test_full_model)

    with pytest.raises(Exception):
        response = client.get("/model/test_model/1.0")

        assert response.status_code == 500
        assert response.json() == {"detail": "An unexpected error occurred while fetching the model file."}


def test_get_model_trained(client, test_model_file_rest):
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file_rest)

    response = client.get("/models/download/shell/testmodel.pth")

    assert response.status_code == 200
    assert response.json() == [{"filename": "testmodel.pth", "model_name": "test_model", "model_version": "1.0", "uploadDate": "2021-01-01T00:00:00Z"}]


def test_get_model_edge_case(client, test_model_file):
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file)

    response = client.get("/models/download/shell/test_model.pth")

    logging.warning("Edge case! Be aware that the name of the file cannot contain '_' characters.")

    assert response.status_code == 200
    assert response.json() == []


def test_get_model_trained_when_empty(client):
    response = client.get("/models/download/shell/test_model.pth")

    assert response.status_code == 200
    assert response.json() == []


def test_get_model_metadata(client, test_full_model):
    MongoDb.client.repository.models.insert_one(test_full_model)

    response = client.get("/model/meta", params={"model_name": "test_model", "model_version": "1.0"})

    assert response.status_code == 200
    assert response.json() == {"model_name": "test_model", 
                               "model_version": "1.0", 
                               "data": "test_data", 
                               "model_id": "507f191e810c19729de860ea"}
    

def test_get_model_metadata_when_model_not_found(client, test_full_model):
    response = client.get("/model/meta", params={"model_name": "test_model", "model_version": "1.0"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Model does not exist in the repository."}