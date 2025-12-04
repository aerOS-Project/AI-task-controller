from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_transformation_rest, test_transformation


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
def test_update_transformation(_, client, test_transformation_rest):
    MongoDb.client.repository.transformations.insert_one(test_transformation_rest)

    test_file = {"file": ("transformation.pth", b"test transformation data", "application/octet-stream")}

    response = client.put("/transformation/test_transformation_id", files=test_file)
    result = MongoDb.client.repository.transformations.find_one({"id": "test_transformation_id"})

    assert response.status_code == 204
    assert "storage_id" in result


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_transformation_when_transformation_not_found(_, client):
    test_file = {"file": ("transformation.pth", b"test transformation data", "application/octet-stream")}

    response = client.put("/transformation/test_transformation_id", files=test_file)

    assert response.status_code == 404
    assert response.json() == {"detail": "Transformation does not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_transformation_when_database_error(_, client, test_transformation_rest):
    MongoDb.client.repository.transformations.insert_one(test_transformation_rest)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.update_one", side_effect=Exception("Database failure")):
            test_file = {"file": ("transformation.pth", b"test transformation data", "application/octet-stream")}

            response = client.put("/transformation/test_transformation_id", files=test_file)

            assert response.status_code == 500
            assert response.json() == {"detail": "Internal Server Error"}


def test_update_transformation_meta(client, test_transformation_rest, test_transformation):
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    response = client.put("/transformation/meta/test_transformation", json=test_transformation_rest)

    assert response.status_code == 204    
    

def test_update_transformation_meta_when_transformation_not_found(client, test_transformation_rest):
    response = client.put("/transformation/meta/test_transformation", json=test_transformation_rest)

    assert response.status_code == 404
    assert response.json() == {"detail": "Transformation does not exist in the repository."}


def test_update_transformation_meta_when_database_error(client, test_transformation_rest, test_transformation):
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.update_one", side_effect=Exception("Database failure")):
            response = client.put("/transformation/meta/test_transformation", json=test_transformation_rest)

            assert response.status_code == 500
            assert response.json() == {"detail": "Internal Server Error"}

