from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_full_transformation, test_transformation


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


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_transformation(_g, client, test_full_transformation):
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    response = client.delete("/transformation/test_transformation_id")

    assert response.status_code == 204


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_transformation_when_not_found(_g, client):
    response = client.delete("/transformation/test_transformation_id")

    assert response.status_code == 404
    assert response.json() == {"detail": "Transformation does not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_transformation_when_storage_id_missing(_g, client, test_transformation):
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    response = client.delete("/transformation/test_transformation_id")

    assert response.status_code == 404
    assert response.json() == {"detail": "Storage identifier is missing."}


@patch("gridfs.GridFS", return_value=MagicMock())
@patch("gridfs.GridFSBucket.delete", side_effect=Exception("Error deleting file"))
def test_delete_transformation_when_unexpected_error(_g, _m, client, test_full_transformation):
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    with pytest.raises(Exception):
        response = client.delete("/transformation/test_transformation_id")

        assert response.status_code == 500
        assert response.json() == {"detail": "Internal Server Error"}