from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_transformation_2, test_transformation, test_full_transformation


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


def test_get_transformation_list(client, test_transformation, test_transformation_2):
    MongoDb.client.repository.transformations.insert_one(test_transformation)
    MongoDb.client.repository.transformations.insert_one(test_transformation_2)

    response = client.get("/transformation")

    assert response.status_code == 200
    assert {"id": "test_transformation_id"} in response.json()
    assert {"id": "test_transformation_id_2"} in response.json()


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_transformation(mock_gridfs_bucket, client, test_full_transformation):
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    mock_file_handler = MagicMock()
    mock_file_handler.readline.side_effect = [b"test data\n", b""]
    mock_gridfs_bucket.return_value.open_download_stream.return_value = mock_file_handler

    response = client.get("/transformation/test_transformation_id")
    response_content = b"".join([chunk for chunk in response.iter_bytes()])

    assert response.status_code == 200
    assert response_content == b"test data\n"


def test_get_transformation_when_not_found(client):
    response = client.get("/transformation/test_transformation_id")

    assert response.status_code == 404
    assert response.json() == {"detail": "Transformation does not exist in the repository."}


def test_get_transformation_when_storage_id_missing(client, test_transformation):
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    response = client.get("/transformation/test_transformation_id")

    assert response.status_code == 404
    assert response.json() == {"detail": "Storage identifier is missing."}


@patch("gridfs.GridFSBucket", return_value=MagicMock())
@patch("gridfs.GridFSBucket.open_download_stream", side_effect=Exception("Error opening file"))
def test_get_transformation_when_database_error(_g, _m, client, test_full_transformation):
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    with pytest.raises(Exception):
        response = client.get("/transformation/test_transformation_id")

        assert response.status_code == 500
        assert response.json() == {"detail": "Internal Server Error"}

    