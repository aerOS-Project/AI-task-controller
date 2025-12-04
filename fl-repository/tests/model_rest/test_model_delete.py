from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_full_model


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
def test_delete_model(_, client, test_full_model):
    MongoDb.client.repository.models.insert_one(test_full_model)

    response = client.delete("/model/test_model/1.0")
    
    assert response.status_code == 204


def test_delete_model_when_model_not_found(client):
    response = client.delete("/model/test_model/1.0")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Model does not exist in the repository."}


def test_delete_model_when_unexpected_error(client, test_full_model):
    MongoDb.client.repository.models.insert_one(test_full_model)

    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Unexpected error")):
            response = client.delete("/model/test_model/1.0")
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while deleting the model."}


