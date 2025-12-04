import pytest

from application.datamodels.models import FLDataTransformation

@pytest.fixture()   
def test_simple_model():
    return {"model_name": "test_model", "model_version": "1.0"}


@pytest.fixture()   
def test_simple_model_2():
    return {"model_name": "test_model", "model_version": "2.0"}


@pytest.fixture()   
def test_full_model():
    return {"model_name": "test_model", 
            "model_version": "1.0", 
            "model_id": "507f191e810c19729de860ea", 
            "data": b"test_data"}


@pytest.fixture()   
def test_model_file_rest():
    return {"filename": "testmodel.pth",
            "model_name": "test_model",
            "model_version": "1.0",
            "uploadDate": "2021-01-01T00:00:00Z"}


@pytest.fixture()   
def test_model_file():
    return {"filename": "test_model.pth",
            "model_name": "test_model",
            "model_version": "1.0",
            "uploadDate": "2021-01-01T00:00:00Z"}


@pytest.fixture()   
def test_model_file_2():
    return {"filename": "test_model_2.pth",  
            "model_name": "test_model",
            "model_version": "2.0",
            "uploadDate": "2021-01-10T00:00:00Z"}


@pytest.fixture()
def test_training_results():
    return {"model_name": "test_model",
            "model_version": "1.0",
            "training_id": "507f191e810c19729de860ea"}


@pytest.fixture()
def test_training_results_2():
    return {"model_name": "test_model",
            "model_version": "2.0",
            "training_id": "78hw23132313123232323j21"}


@pytest.fixture()
def test_full_training_results():
    return {"model_name": "test_model",
            "model_version": "1.0",
            "training_id": "507f191e810c19729de860ea",
            "configuration_id": "507f191e810c19729de860ed",
            "weights_id": "507f191e810c19729de860eb"}


@pytest.fixture()
def test_strategy():
    return {"strategy_name": "test_strategy"}


@pytest.fixture()
def test_strategy_2():
    return {"strategy_name": "test_strategy_2"}


@pytest.fixture()
def test_full_strategy():
    return {"strategy_name": "test_strategy",
            "strategy_id": "507f191e810c19729de860eb"}


@pytest.fixture()
def test_collector():
    return {"name": "test_collector", "version": 1}
    

@pytest.fixture()
def test_transformation():
    return {"id": "test_transformation_id"}


@pytest.fixture()
def test_transformation_2():
    return {"id": "test_transformation_id_2"}


@pytest.fixture()
def test_full_transformation():
    return {"id": "test_transformation_id",
            "storage_id": "507f191e810c19729de860eb"}


@pytest.fixture()
def test_transformation_rest():
    return {
        "id": "test_transformation_id",
        "parameter_types": {
            "categories": "int"
            },
        "default_values": {
            "categories": 10
            },
        "outputs": [
            "np.ndarray",
            "np.ndarray"
            ],
        "needs": {
            "storage": 0,
            "RAM": 0,
            "GPU": "false",
            "preinstalled_libraries": {},
            "available_models": {}
        }
  }


@pytest.fixture()
def test_transformation_obj():
    return FLDataTransformation(id="test_transformation_id", 
                                parameter_types={"categories": "int"},
                                default_values={"categories": 10}, 
                                outputs=["np.ndarray", "np.ndarray"],
                                needs={
                                    "storage": 0,
                                    "RAM": 0,
                                    "GPU": "false",
                                    "preinstalled_libraries": {},
                                    "available_models": {}
                                })