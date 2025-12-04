from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from application.service.database import MongoDb
from application.main import app
from tests.fixtures import test_strategy, test_strategy_2, test_full_strategy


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


def test_get_strategy_list(client, test_strategy, test_strategy_2):
    MongoDb.client.repository.strategies.insert_one(test_strategy)
    MongoDb.client.repository.strategies.insert_one(test_strategy_2)
    
    response = client.get("/strategy")
        
    assert response.status_code == 200
    assert response.json() == [{"strategy_name": "test_strategy"}, {"strategy_name": "test_strategy_2"}]


def test_get_strategy_list_when_empty(client):
    response = client.get("/strategy")
        
    assert response.status_code == 200
    assert response.json() == []


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_strategy(mock_gridfs, client, test_full_strategy):
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)
    
    mock_file_handler = MagicMock()
    mock_file_handler.readline.side_effect = [b"test data\n", b""]
    mock_gridfs.return_value.open_download_stream.return_value = mock_file_handler
    
    response = client.get("/strategy/test_strategy")
    response_content = b"".join([chunk for chunk in response.iter_bytes()])
    
    assert response.status_code == 200
    assert response.headers['Content-Type'] == "application/octet-stream"
    assert response_content == b"test data\n"


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_strategy_when_strategy_not_found(_, client):
    response = client.get("/strategy/test_strategy")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Strategy does not exist in the repository."}


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_strategy_when_strategy_identifier_missing(_, client, test_strategy):
    MongoDb.client.repository.strategies.insert_one(test_strategy)
    response = client.get("/strategy/test_strategy")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Strategy identifier is missing."}


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_strategy_when_unexpected_error(_, client, test_full_strategy):
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)
    
    with pytest.raises(Exception):
        with mongomock.patch("pymongo.collection.Collection.find_one", side_effect=Exception("Database error")):
            response = client.get("/strategy/test_strategy")
            
            assert response.status_code == 500
            assert response.json() == {"detail": "An unexpected error occurred while fetching the strategy."}


    