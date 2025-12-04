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
    app.client = MongoDb.client
    return TestClient(app)


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_strategy(_, client, test_strategy):
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    test_file = {"file": ("strategy.pth", b"test strategy data", "application/octet-stream")}
    response = client.put("/strategy/test_strategy", files=test_file)
    result = MongoDb.client.repository.strategies.find_one(test_strategy)
    
    assert response.status_code == 204
    assert "strategy_id" in result


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_strategy_when_strategy_not_found(_, client):
    test_file = {"file": ("strategy.pth", b"test strategy data", "application/octet-stream")}
    response = client.put("/strategy/test_strategy", files=test_file)
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Strategy does not exist in the repository."}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_strategy_when_unexpected_error(_, client, test_full_strategy):
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)
    
    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Database error")):
            test_file = {"file": ("strategy.pth", b"test strategy data", "application/octet-stream")}
            response = client.put("/strategy/test_strategy", files=test_file)
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while updating the strategy."}


def test_update_strategy_meta(client, test_strategy):
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    test_metadata = {"meta": {"description": "test description"}}
    response = client.put("/strategy/meta/test_strategy", json=test_metadata)

    assert response.status_code == 204


def test_update_strategy_meta_when_strategy_not_found(client):
    test_metadata = {"meta": {"description": "test description"}}

    response = client.put("/strategy/meta/test_strategy", json=test_metadata)

    assert response.status_code == 404
    assert response.json() == {"detail": "Strategy does not exist in the repository."}


def test_update_strategy_meta_when_unexpected_error(client, test_strategy):
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Database error")):
            test_metadata = {"meta": {"description": "test description"}}
            response = client.put("/strategy/meta/test_strategy", json=test_metadata)
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while updating the strategy."}