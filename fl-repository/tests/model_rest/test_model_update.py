from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from tests.fixtures import test_simple_model, test_full_model
from application.service.database import MongoDb
from application.datamodels.models import MLModelData
from application.main import app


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
def test_update_model(_, client, test_simple_model):
    MongoDb.client.repository.models.insert_one(test_simple_model)

    test_file = {"file": ("model.pth", b"test model data", "application/octet-stream")}
    response = client.put("/model/test_model/1.0", files=test_file)
    result = MongoDb.client.repository.models.find_one(test_simple_model)
        
    assert response.status_code == 204
    assert "model_id" in result


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_model_when_model_not_found(_, client):
    test_file = {"file": ("model.pth", b"test model data", "application/octet-stream")}
    response = client.put("/model/test_model/1.0", files=test_file)
        
    assert response.status_code == 404
    assert response.json() == {"detail": "Model does not exist in the repository."}


def test_update_model_meta(client, test_full_model):
    MongoDb.client.repository.models.insert_one(test_full_model)

    test_metadata = MLModelData(library="test_library", description="test description")
    response = client.put("/model/meta/test_model/1.0", json=test_metadata.dict())

    assert response.status_code == 204


def test_update_model_meta_when_model_not_found(client):
    test_metadata = MLModelData(library="test_library", description="test description")
    response = client.put("/model/meta/test_model/1.0", json=test_metadata.dict())
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Model does not exist in the repository."}

