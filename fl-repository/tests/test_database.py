from dotenv import load_dotenv
load_dotenv()

import pytest
import mongomock

from bson import ObjectId

from tests.fixtures import *
from application.datamodels.models import *
from application.service.database import MongoDb
from unittest.mock import patch, MagicMock


@pytest.fixture(autouse=True)
def mongo_mock():
    MongoDb.client = None
    with patch('application.service.database.pymongo.MongoClient', new=mongomock.MongoClient):
        yield 


@patch("logging.warning")
def test_mongo_open_connection_when_closed(mock_warning):
    MongoDb.open_connection()

    assert MongoDb.client is not None
    mock_warning.assert_not_called()


@patch("logging.warning")
def test_mongo_open_connection_when_open(mock_warning):
    MongoDb.open_connection()
    MongoDb.open_connection()
    
    assert MongoDb.client is not None   
    mock_warning.assert_called_once_with("Connection already open.")


@patch("logging.warning")
def test_mongo_close_connection_when_open(mock_warning):
    MongoDb.open_connection()
    MongoDb.close_connection()

    assert MongoDb.client is None
    mock_warning.assert_not_called()


@patch("logging.warning")
def test_mongo_close_connection_when_closed(mock_warning):
    MongoDb.open_connection()
    MongoDb.close_connection()
    MongoDb.close_connection()

    assert MongoDb.client is None
    mock_warning.assert_called_once_with("No connection to close.")


def test_is_model_in_repository_when_model_exists(test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    assert MongoDb.is_model_in_repository("test_model", "1.0")


def test_is_model_in_repository_when_model_does_not_exist():
    MongoDb.open_connection()

    assert not MongoDb.is_model_in_repository("test_model", "1.0")


def test_get_all_models(test_simple_model, test_simple_model_2):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)
    MongoDb.client.repository.models.insert_one(test_simple_model_2)

    result = list(MongoDb.get_all_models())

    assert len(result) == 2
    assert {"model_name": "test_model", "model_version": "1.0"} in result
    assert {"model_name": "test_model", "model_version": "2.0"} in result


def test_get_available_models(test_model_file, test_model_file_2):
    MongoDb.open_connection()
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file)
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file_2)

    result = list(MongoDb.get_available_models())

    assert len(result) == 2
    assert result == [{
            "filename": "test_model.pth",
            "model_name": "test_model", 
            "model_version": "1.0", 
            "uploadDate": "2021-01-01T00:00:00Z"
        }, {
            "filename": "test_model_2.pth", 
            "model_name": "test_model", 
            "model_version": "2.0", 
            "uploadDate": "2021-01-10T00:00:00Z"
        }]


def test_get_all_models_when_empty():
    MongoDb.open_connection()
    result = list(MongoDb.get_all_models())

    assert len(result) == 0


def test_get_model(test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    result = MongoDb.get_model("test_model", "1.0")

    assert result is not None
    assert result["model_name"] == "test_model"
    assert result["model_version"] == "1.0"


def test_get_model_when_empty():
    MongoDb.open_connection()

    result = MongoDb.get_model("test_model", "1.0")

    assert result is None


def test_get_trained_model(test_model_file):
    MongoDb.open_connection()
    MongoDb.client.repository_grid.fs.files.insert_one(test_model_file)

    result = list(MongoDb.get_trained_model("test_model.pth"))

    assert result is not None
    assert len(result) == 1
    assert result[0]["model_name"] == "test_model"
    assert result[0]["model_version"] == "1.0"
    assert result[0]["uploadDate"] == "2021-01-01T00:00:00Z"



@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_model_data(mock_gridfs_bucket, test_full_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_full_model)

    mock_file_handler = MagicMock()
    mock_file_handler.read.return_value = b"test_data"
    mock_gridfs_bucket.return_value.open_download_stream.return_value = mock_file_handler
    
    result = MongoDb.get_model_data("test_model", "1.0")

    assert result is not None
    assert result.read() == b"test_data"


@patch("logging.error")
def test_get_model_data_when_model_not_found(mock_error, test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    with pytest.raises(Exception):
        MongoDb.get_model_data("test_model", "1.0")

        mock_error.assert_called_once_with("Model with name test_model and \
                                           version 1.0 does not exist in the repository.")


@patch("logging.error")
@patch("gridfs.GridFSBucket", return_value=MagicMock())
@patch("gridfs.GridFSBucket.open_download_stream", side_effect=Exception("Error opening file"))
def test_get_model_data_when_unexpected_error(mock_error, _g, _m, test_full_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_full_model)
    
    with pytest.raises(Exception):  
        MongoDb.get_model_data("test_model", "1.0")

        mock_error.assert_called_once_with("An internal error occurred: An unexpected \
                                           error occurred while reading model data.")
                    

def test_get_model_metadata(test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    result = MongoDb.get_model_metadata("test_model", "1.0")

    assert result is not None
    assert result["model_name"] == "test_model"
    assert result["model_version"] == "1.0"


@patch("logging.error")
def test_get_model_metadata_when_model_not_found(mock_error, test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    with pytest.raises(Exception):
        MongoDb.get_model_metadata("test_model", "2.0")

        mock_error.assert_called_once_with("Model with name test_model and \
                                           version 2.0 does not exist in the repository.")


def test_add_new_model(test_simple_model):
    MongoDb.open_connection()
    model = MLModel(model_name="test_model", model_version="1.0")
    
    MongoDb.add_new_model(model)
    result = MongoDb.client.repository.models.find_one(test_simple_model)

    assert result is not None
    assert result["model_name"] == "test_model"
    assert result["model_version"] == "1.0"


@patch("logging.error")
def test_add_new_model_when_model_already_exists(mock_error):
    MongoDb.open_connection()
    model = MLModel(model_name="test_model", model_version="1.0")
    MongoDb.client.repository.models.insert_one(model.dict(by_alias=True))

    with pytest.raises(Exception):
        MongoDb.add_new_model(model)

        mock_error.assert_called_once_with("Model with name test_model and \
                                           version 1.0 already exists in the repository.")


@patch("logging.error")
def test_add_new_model_when_unexpected_error(mock_error):
    MongoDb.open_connection()
    model = MLModel(model_name="test_model", model_version="1.0")

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.models.insert_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.add_new_model(model)

            mock_error.assert_called_once_with("An internal error occurred: \
                                               Model with name test_model and \
                                               could not be added to the database.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_model_with_data(mock_gridfs, test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    mock_file_handler = MagicMock()
    mock_gridfs.return_value.open_upload_stream.return_value = mock_file_handler

    MongoDb.update_model_with_data(b"test_data", "test_model", "1.0")
    result = MongoDb.client.repository.models.find_one(test_simple_model)
    
    assert result is not None
    assert 'model_id' in result


@patch("logging.error")
def test_update_model_with_data_when_model_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.update_model_with_data(b"test_data", "test_model", "1.0")

        mock_error.assert_called_once_with("Model with name test_model and version 1.0 \
                                           does not exist in the repository.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
@patch("gridfs.GridFS.put", side_effect=Exception("Error opening file"))
def test_update_model_with_data_when_unexpected_error(mock_error, _g, _m, test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    with pytest.raises(Exception):
        MongoDb.update_model_with_data(b"test_data", "test_model", "1.0")

        mock_error.assert_called_once_with("An internal error occurred: An unexpected \
                                           error occurred while updating model data.")


def test_update_model_with_meta_data(test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_simple_model)

    test_metadata = MLModelData(library="test_library", description="test description")
    MongoDb.update_model_with_meta_data(test_metadata, "test_model", "1.0")

    result = MongoDb.client.repository.models.find_one(test_simple_model)
    assert result is not None
    assert result["meta"] == {"library": "test_library", "description": "test description"}


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_model_data(_, test_full_model, test_simple_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_full_model)

    MongoDb.delete_model_data("test_model", "1.0")
    result = MongoDb.client.repository.models.find_one(test_simple_model)

    assert result is None


def test_delete_model_data_when_model_not_found():
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.delete_model_data("test_model", "1.0")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
@patch("gridfs.GridFS.delete", side_effect=Exception("Error deleting file"))
def test_delete_model_data_when_unexpected_error(mock_error, _g, _m, test_full_model):
    MongoDb.open_connection()
    MongoDb.client.repository.models.insert_one(test_full_model)

    with pytest.raises(Exception):
        MongoDb.delete_model_data("test_model", "1.0")

        mock_error.assert_called_once_with("An internal error occurred: An unexpected \
                                           error occurred while deleting model data.")
        

def test_are_training_results_available_when_available(test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    assert MongoDb.are_training_results_available("test_model", "1.0", "507f191e810c19729de860ea")


def test_is_model_in_repository_when_model_does_not_exist():
    MongoDb.open_connection()

    assert not MongoDb.are_training_results_available("test_model", "1.0", "507f191e810c19729de860ea")


def test_get_training_results(test_training_results, test_training_results_2):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)
    MongoDb.client.repository.results.insert_one(test_training_results_2)

    result = list(MongoDb.get_training_results())

    assert result is not None
    assert len(result) == 2
    assert {"model_name": "test_model", 
            "model_version": "1.0", 
            "training_id": "507f191e810c19729de860ea"} in result
    assert {"model_name": "test_model", 
            "model_version": "2.0", 
            "training_id": "78hw23132313123232323j21"} in result


def test_get_training_results_when_empty():
    MongoDb.open_connection()

    result = list(MongoDb.get_training_results())

    assert len(result) == 0


@patch("logging.error")
def test_get_training_results_when_unexpected_error(mock_error, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.results.find_one", 
                   side_effect=Exception("Error fetching results")):
            MongoDb.get_training_results()

            mock_error.assert_called_once_with("An internal error occurred: Couldn't fetch training results.")


def test_get_training_results_for_model(test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    result = list(MongoDb.get_training_results_for_model("test_model", "1.0"))

    assert result is not None
    assert len(result) == 1
    assert {"model_name": "test_model", "model_version": "1.0", "training_id": "507f191e810c19729de860ea"} in result


def test_get_training_results_for_model_when_empty():
    MongoDb.open_connection()

    result = list(MongoDb.get_training_results_for_model("test_model", "1.0"))

    assert len(result) == 0


@patch("logging.error")
def test_get_training_results_for_model_when_unexpected_error(mock_error, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.results.find_one", 
                   side_effect=Exception("Error fetching results")):
            MongoDb.get_training_results_for_model("test_model", "1.0")

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't fetch training results for model test_model, version 1.0")


def test_get_training_results_for_training(test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    result = MongoDb.get_training_results_for_training("test_model", "1.0", "507f191e810c19729de860ea")

    assert result is not None
    assert result["model_name"] == "test_model"
    assert result["model_version"] == "1.0"
    assert result["training_id"] == "507f191e810c19729de860ea"


def test_get_training_results_for_training_when_empty():
    MongoDb.open_connection()
    
    result = MongoDb.get_training_results_for_training("test_model", "1.0", "507f191e810c19729de860ea")

    assert result is None


@patch("gridfs.GridFS", return_value=MagicMock())
def test_get_training_weights(mock_grid, test_full_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    mock_file = MagicMock()
    mock_file.read.return_value = b"test_weights"
    mock_grid.return_value.get.return_value = mock_file
    
    result = MongoDb.get_training_weights("test_model", "1.0", "507f191e810c19729de860ea")

    assert result is not None
    assert result == b"test_weights"


@patch("logging.error")
def test_get_training_weights_when_model_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.get_training_weights("test_model", "1.0", "507f191e810c19729de860ea")

        mock_error.assert_called_once_with("Training results (training id = 507f191e810c19729de860ea) "
        "for model with name test_model and version 1.0 do not exist in the repository")

@patch("logging.error")
def test_get_training_weights_when_weights_not_found(mock_error, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    with pytest.raises(Exception):
        MongoDb.get_training_weights("test_model", "1.0", "507f191e810c19729de860ea")

        mock_error.assert_called_once_with("Training results (training id = 507f191e810c19729de860ea) "
        "for model with name test_model and version 1.0 do not have weights in the repository")


def test_add_new_training_results(test_training_results):
    MongoDb.open_connection()
    training_results = MLTrainingResults(model_name="test_model", model_version="1.0", training_id="507f191e810c19729de860ea")
    
    MongoDb.add_new_training_results(training_results)
    result = MongoDb.client.repository.results.find_one(test_training_results)

    assert result is not None
    assert result["model_name"] == "test_model"
    assert result["model_version"] == "1.0"
    assert result["training_id"] == "507f191e810c19729de860ea"


@patch("logging.error")
def test_add_new_training_results_when_already_exists(mock_error, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    with pytest.raises(Exception):
        MongoDb.add_new_training_results(MLTrainingResults(model_name="test_model", 
                                                           model_version="1.0", 
                                                           training_id="507f191e810c19729de860ea"))

        mock_error.assert_called_once_with("Training results (training id = 507f191e810c19729de860ea) "
        "for model with name test_model and version 1.0 already exist in the repository")


@patch("logging.error")
def test_add_new_training_results_when_unexpected_error(mock_error):
    MongoDb.open_connection()
    training_results = MLTrainingResults(model_name="test_model", 
                                         model_version="1.0", 
                                         training_id="507f191e810c19729de860ea")

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.results.insert_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.add_new_training_results(training_results)

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't create results for training 507f191e810c19729de860ea.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_training_results(mock_gridfs, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    MongoDb.update_training_results("test_model", "1.0", "507f191e810c19729de860ea", 
                                    "507f191e810c19729de860ec", b"test_weights")
    result = MongoDb.client.repository.results.find_one(test_training_results)

   
    mock_gridfs.return_value.put.assert_called_once_with(b"test_weights",
                                                         filename="weights/test_model/1.0/507f191e810c19729de860ec", 
                                                         training_id="507f191e810c19729de860ea")
    assert result is not None
    assert result["weights_id"] is not None


@patch("logging.error")
def test_update_training_results_when_model_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.update_training_results("test_model", "1.0", "507f191e810c19729de860ea", 
                                        "507f191e810c19729de860ec", b"test_weights")

        mock_error.assert_called_once_with("Training results (training id = 507f191e810c19729de860ea) "
        "for model with name test_model and version 1.0 do not exist in the repository")


@patch("logging.error")
def test_update_training_results_when_unexpected_error(mock_error, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_training_results)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.results.update_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.update_training_results("test_model", "1.0", "507f191e810c19729de860ea", 
                                            "507f191e810c19729de860ec", b"test_weights")

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't update results for training 507f191e810c19729de860ea.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_training_results(mock_gridfs, test_full_training_results, test_training_results):
    MongoDb.open_connection()
    MongoDb.client.repository.results.insert_one(test_full_training_results)

    MongoDb.delete_training_results("test_model", "1.0", "507f191e810c19729de860ea")
    result = MongoDb.client.repository.results.find_one(test_training_results)

    mock_gridfs.return_value.delete.assert_called_once_with(ObjectId("507f191e810c19729de860eb"))
    assert result is None


def test_is_strategy_available_when_present(test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    assert MongoDb.is_strategy_available("test_strategy")


def test_is_strategy_available_when_not_present():
    MongoDb.open_connection()

    assert not MongoDb.is_strategy_available("test_strategy")


def test_get_all_strategies(test_strategy, test_strategy_2):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)
    MongoDb.client.repository.strategies.insert_one(test_strategy_2)

    result = list(MongoDb.get_all_strategies())

    assert len(result) == 2
    assert {"strategy_name": "test_strategy"} in result
    assert {"strategy_name": "test_strategy_2"} in result


def test_get_all_strategies_when_empty():
    MongoDb.open_connection()
    result = list(MongoDb.get_all_strategies())

    assert len(result) == 0


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_strategy_data_by_name(mock_gridfs_bucket, test_full_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)

    mock_file_handler = MagicMock()
    mock_file_handler.read.return_value = b"test_strategy_data"
    mock_gridfs_bucket.return_value.open_download_stream.return_value = mock_file_handler


    result = MongoDb.get_strategy_data_by_name("test_strategy")

    assert result is not None
    assert result.read() == b"test_strategy_data"


@patch("logging.error")
def test_get_strategy_data_by_name_when_strategy_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.get_strategy_data_by_name("test_strategy")

        mock_error.assert_called_once_with("Strategy with name test_strategy does not exist in the repository.")


@patch("logging.error")
def test_get_strategy_data_by_name_when_strategy_id_missing(mock_error, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    with pytest.raises(Exception):
        MongoDb.get_strategy_data_by_name("test_strategy")

        mock_error.assert_called_once_with("Strategy test_strategy is missing an identifier.")


@patch("logging.error")
def test_get_strategy_data_by_name_when_unexpected_error(mock_error, test_full_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.strategies.find_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.get_strategy_data_by_name("test_strategy")

            mock_error.assert_called_once_with("An internal error occurred: "
            "An unexpected error occurred while reading strategy data.")


def test_add_new_strategy(test_strategy):
    MongoDb.open_connection()
    strategy = MLStrategy(strategy_name="test_strategy")
    MongoDb.add_new_strategy(strategy)

    result = MongoDb.client.repository.strategies.find_one(test_strategy)

    assert result is not None
    assert result["strategy_name"] == "test_strategy"


@patch("logging.error")
def test_add_new_strategy_when_already_exists(mock_error, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    with pytest.raises(Exception):
        MongoDb.add_new_strategy(MLStrategy(strategy_name="test_strategy"))

        mock_error.assert_called_once_with("Strategy with name test_strategy already exists in the repository.")


@patch("logging.error")
def test_add_new_strategy_when_unexpected_error(mock_error):
    MongoDb.open_connection()
    strategy = MLStrategy(strategy_name="test_strategy")

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.strategies.insert_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.add_new_strategy(strategy)

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't add strategy test_strategy to the database.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_strategy_with_data(mock_gridfs, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    MongoDb.update_strategy_with_data(b"test_strategy_data", "test_strategy")

    result = MongoDb.client.repository.strategies.find_one(test_strategy)

    mock_gridfs.return_value.put.assert_called_once_with(b"test_strategy_data", filename="strategy/test_strategy")
    assert result is not None
    assert 'strategy_id' in result


@patch("logging.error")
def test_update_strategy_with_data_when_strategy_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.update_strategy_with_data(b"test_strategy_data", "test_strategy")

        mock_error.assert_called_once_with("Strategy with name test_strategy does not exist in the repository.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_strategy_with_data_when_unexpected_error(mock_error, _g, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.strategies.update_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.update_strategy_with_data(b"test_strategy_data", "test_strategy")

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't update strategy test_strategy.")


def test_update_strategy_with_meta_data(test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    test_metadata = MLStrategyData(meta={"description": "test description"})
    MongoDb.update_strategy_with_meta_data(test_metadata, "test_strategy")

    result = MongoDb.client.repository.strategies.find_one(test_strategy)
    assert result is not None
    assert result["meta"] == {"description": "test description"}


@patch("logging.error")
def test_update_strategy_with_meta_data_when_strategy_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.update_strategy_with_meta_data(
            MLStrategyData(meta={"description": "test description"}), "test_strategy")

        mock_error.assert_called_once_with("Strategy with name test_strategy does not exist in the repository.")


@patch("logging.error")
def test_update_strategy_with_meta_data_when_unexpected_error(mock_error, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.strategies.update_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.update_strategy_with_meta_data(
                MLStrategyData(meta={"description": "test description"}), "test_strategy")

            mock_error.assert_called_once_with("An internal error occurred: Couldn't update strategy test_strategy.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_strategy_with_name(_, test_full_strategy, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)

    MongoDb.delete_strategy_with_name("test_strategy")
    result = MongoDb.client.repository.strategies.find_one(test_strategy)

    assert result is None


@patch("logging.error")
def test_delete_strategy_with_name_when_strategy_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.delete_strategy_with_name("test_strategy")

        mock_error.assert_called_once_with("Strategy with name test_strategy does not exist in the repository.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_strategy_with_name_when_strategy_if_missing(mock_error, _, test_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_strategy)

    with pytest.raises(Exception):
        MongoDb.delete_strategy_with_name("test_strategy")
        
        mock_error.assert_called_once_with("Strategy test_strategy is missing an identifier.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_strategy_with_name_when_unexpected_error(mock_error, _g, test_full_strategy):
    MongoDb.open_connection()
    MongoDb.client.repository.strategies.insert_one(test_full_strategy)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.strategies.delete_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.delete_strategy_with_name("test_strategy")

            mock_error.assert_called_once_with("An internal error occurred: Couldn't delete strategy test_strategy.")


def test_is_collector_available_when_present(test_collector):
    MongoDb.open_connection()
    MongoDb.client.repository.collectors.insert_one(test_collector)

    assert MongoDb.is_collector_available("test_collector", 1)


def test_is_collector_available_when_not_present():
    MongoDb.open_connection()

    assert not MongoDb.is_collector_available("test_collector", "1.0")


def test_add_new_collector(test_collector):
    MongoDb.open_connection()
    collector = MLCollector(name="test_collector", version=1)
    MongoDb.add_new_collector(collector)

    result = MongoDb.client.repository.collectors.find_one(test_collector)

    assert result is not None
    assert result["name"] == "test_collector"
    assert result["version"] == 1


@patch("logging.error")
def test_add_new_collector_when_already_exists(mock_error, test_collector):
    MongoDb.open_connection()
    MongoDb.client.repository.collectors.insert_one(test_collector)

    with pytest.raises(Exception):
        MongoDb.add_new_collector(MLCollector(name="test_collector", version=1))

        mock_error.assert_called_once_with(
            "Collector with name test_collector and version 1 already exists in the repository.")


def test_is_transformation_available_when_present(test_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    assert MongoDb.is_transformation_available("test_transformation_id")


def test_is_transformation_available_when_not_present():
    MongoDb.open_connection()

    assert not MongoDb.is_transformation_available("test_transformation_id")


def test_get_all_transformations(test_transformation, test_transformation_2):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation)
    MongoDb.client.repository.transformations.insert_one(test_transformation_2)

    result = list(MongoDb.get_all_transformations())

    assert len(result) == 2
    assert {"id": "test_transformation_id"} in result
    assert {"id": "test_transformation_id_2"} in result


def test_get_all_transformations_when_empty():
    MongoDb.open_connection()
    result = list(MongoDb.get_all_transformations())

    assert len(result) == 0


@patch("gridfs.GridFSBucket", return_value=MagicMock())
def test_get_transformation_data_by_id(mock_gridfs_bucket, test_full_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    mock_file_handler = MagicMock()
    mock_file_handler.read.return_value = b"test_transformation_data"
    mock_gridfs_bucket.return_value.open_download_stream.return_value = mock_file_handler
    
    result = MongoDb.get_transformation_data_by_id("test_transformation_id")

    assert result is not None
    assert result.read() == b"test_transformation_data"


@patch("logging.error")
def test_get_transformation_data_by_id_when_transformation_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.get_transformation_data_by_id("test_transformation_id")

        mock_error.assert_called_once_with(
            "Transformation with id test_transformation_id does not exist in the repository.")


@patch("logging.error")
def test_get_transformation_data_by_id_when_transformation_id_missing(mock_error, test_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    with pytest.raises(Exception):
        MongoDb.get_transformation_data_by_id("test_transformation_id")

        mock_error.assert_called_once_with(
            "Transformation with if test_transformation_id is missing a storage identifier.")


@patch("logging.error")
def test_get_transformation_data_by_id_when_unexpected_error(mock_error, test_full_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.find_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.get_transformation_data_by_id("test_transformation_id")

            mock_error.assert_called_once_with(
                "An internal error occurred: Couldn't read transformation test_transformation_id data.")


def test_add_new_transformation(test_transformation_obj):
    MongoDb.open_connection()
    MongoDb.add_new_transformation(test_transformation_obj)

    result = MongoDb.client.repository.transformations.find_one({"id": "test_transformation_id"})

    assert result is not None
    assert result["id"] == "test_transformation_id"
    assert result["parameter_types"] == {"categories": "int"}
    assert result["default_values"] == {"categories": 10}
    assert result["outputs"] == ["np.ndarray", "np.ndarray"]
    assert result["needs"] == {
        "storage": 0,
        "RAM": 0,
        "GPU": False,
        "preinstalled_libraries": {},
        "available_models": {}
    }


@patch("logging.error")
def test_add_new_transformation_when_already_exists(mock_error, test_transformation_obj):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation_obj.dict(by_alias=True))

    with pytest.raises(Exception):
        MongoDb.add_new_transformation(test_transformation_obj)

        mock_error.assert_called_once_with(
            "Transformation with id test_transformation_id already exists in the repository.")


@patch("logging.error")
def test_add_new_transformation_when_unexpected_error(mock_error, test_transformation_obj):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.insert_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.add_new_transformation(test_transformation_obj)

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't add transformation test_transformation_id to the database.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_transformation_with_data(mock_gridf, test_full_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    MongoDb.update_transformation_with_data(b"test_transformation_data", "test_transformation_id")

    result = MongoDb.client.repository.transformations.find_one({"id": "test_transformation_id"})

    mock_gridf.return_value.put.assert_called_once_with(b"test_transformation_data", 
                                                        filename="transformation/test_transformation_id")
    assert result is not None
    assert result['id'] == "test_transformation_id"
    assert "storage_id" in result


@patch("logging.error")
def test_update_transformation_with_data_when_transformation_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.update_transformation_with_data(b"test_transformation_data", "test_transformation_id")

        mock_error.assert_called_once_with("Transformation with id test_transformation_id does not exist in the repository.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
def test_update_transformation_with_data_when_unexpected_error(mock_error, _g, test_full_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.update_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.update_transformation_with_data(b"test_transformation_data", "test_transformation_id")

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't update transformation test_transformation_id.")


def test_update_transformation_meta_data(test_transformation_obj, test_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    MongoDb.update_transformation_meta_data(test_transformation_obj)

    result = MongoDb.client.repository.transformations.find_one(test_transformation)

    assert result is not None
    assert result["parameter_types"] == {"categories": "int"}


@patch("logging.error")
def test_update_transformation_meta_data_when_transformation_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.update_transformation_meta_data(test_transformation_obj)

        mock_error.assert_called_once_with(
            "Transformation with id test_transformation_id does not exist in the repository.")


@patch("logging.error")
def test_update_transformation_meta_data_when_unexpected_error(mock_error, test_transformation_obj, test_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.update_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.update_transformation_meta_data(test_transformation_obj)

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't update metadata for transformation test_transformation_id.")


@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_transformation_by_id(mock_gridfs, test_full_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    MongoDb.delete_transformation_by_id("test_transformation_id")
    result = MongoDb.client.repository.transformations.find_one(test_full_transformation)

    mock_gridfs.return_value.delete.assert_called_once_with(ObjectId("507f191e810c19729de860eb"))
    assert result is None


@patch("logging.error")
def test_delete_transformation_by_id_when_transformation_not_found(mock_error):
    MongoDb.open_connection()

    with pytest.raises(Exception):
        MongoDb.delete_transformation_by_id("test_transformation_id")

        mock_error.assert_called_once_with(
            "Transformation with id test_transformation_id does not exist in the repository.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_transformation_by_id_when_storage_id_missing(mock_error, _, test_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_transformation)

    with pytest.raises(Exception):
        MongoDb.delete_transformation_by_id("test_transformation_id")

        mock_error.assert_called_once_with(
            "Transformation with id test_transformation_id is missing a storage identifier.")


@patch("logging.error")
@patch("gridfs.GridFS", return_value=MagicMock())
def test_delete_transformation_by_id_when_unexpected_error(mock_error, _, test_full_transformation):
    MongoDb.open_connection()
    MongoDb.client.repository.transformations.insert_one(test_full_transformation)

    with pytest.raises(Exception):
        with patch("application.service.database.MongoDb.client.repository.transformations.delete_one", 
                   side_effect=Exception("Database failure")):
            MongoDb.delete_transformation_by_id("test_transformation_id")

            mock_error.assert_called_once_with("An internal error occurred: "
            "Couldn't delete transformation test_transformation_id.")

