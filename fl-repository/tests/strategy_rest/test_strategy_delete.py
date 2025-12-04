from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_strategy, test_full_strategy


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
def test_delete_strategy(_, client, test_full_strategy):
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)

    response = client.delete("/strategy/test_strategy")

    assert response.status_code == 204


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_strategy_when_strategy_not_found(_, client):
    response = client.delete("/strategy/test_strategy")

    assert response.status_code == 404
    assert response.json() == {"detail": "Strategy does not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_strategy_when_strategy_identifier_missing(_, client, test_strategy):
    MongoDb.client.repository.strategies.insert_one(test_strategy)
    response = client.delete("/strategy/test_strategy")

    assert response.status_code == 404
    assert response.json() == {"detail": "Strategy identifier is missing."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_strategy_when_unexpected_error(_, client, test_full_strategy):
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)

    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Unexpected error")):
            response = client.delete("/strategy/test_strategy")

            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while deleting the strategy."}