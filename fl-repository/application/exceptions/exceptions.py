import logging

from fastapi import HTTPException


class ModelNotFound(HTTPException):
    """
    Exception thrown when model of given name and version is not present in the database.
    """
    def __init__(self, model_name: str, model_version: str):
        logging.error(f"Model with name {model_name} and version {model_version} does not exist in the repository.")
        super().__init__(status_code=404, detail="Model does not exist in the repository.")


class ModelNotFound(HTTPException):
    """
    Exception thrown when model of given name and version is not present in the database.
    """
    def __init__(self, model_name: str, model_version: str):
        logging.error(f"Model with name {model_name} and version {model_version} does not exist in the repository.")
        super().__init__(status_code=404, detail="Model does not exist in the repository.")


class ModelDataNotFound(HTTPException):
    """
    Exception thrown when the model object's data is not found in GridFS.
    """
    def __init__(self, model_name: str, model_version: str):
        logging.error(f"Model with name {model_name} and version {model_version} does not have object's data in repository "
                      "(Note: Possibly, only model's metadata was introduced).")
        super().__init__(status_code=404, detail="Model does not have object's data in the repository.")


class ModelAlreadyExists(HTTPException):
    """
    Exception thrown when model of given name and version already exists in the database.
    """
    def __init__(self, model_name: str, model_version: str):
        logging.error(f"Model with name {model_name} and version {model_version} already exists in the repository.")
        super().__init__(status_code=400, detail="Model already exists in the repository.")


class TrainingResultsNotFound(HTTPException):
    """
    Exception thrown when the results of a training for a model with model name and version do not exist in the database.
    """
    def __init__(self, model_name: str, model_version: str, training_id: str):
        logging.error(f"Training results (training id = {training_id}) for model " +
                       f"with name {model_name} and version {model_version} do not exist in the repository.")
        super().__init__(status_code=404, detail="Training results do not exist in the repository.")


class MissingWeights(HTTPException):
    """
    Exception thrown when the weights of the training are missing.
    """
    def __init__(self, model_name: str, model_version: str, training_id: str):
        logging.error(f"Training results (training id = {training_id}) for model " +
                       f"with name {model_name} and version {model_version} do not have weights in the repository.")
        super().__init__(status_code=404, detail="Weights do not exist in the repository.")


class TrainingResultsAlreadyExist(HTTPException):
    """
    Exception thrown when the results of a training for a model with model name and version already exist in the database.
    """
    def __init__(self, model_name: str, model_version: str, training_id: str):
        logging.error(f"Training results (training id = {training_id}) for model " +
                       f"with name {model_name} and version {model_version} already exist in the repository.")
        super().__init__(status_code=400, detail="Training results already exist in the repository.")


class StrategyNotFound(HTTPException):
    """
    Exception thrown when strategy of given name is not present in the database.
    """
    def __init__(self, strategy_name: str):
        logging.error(f"Strategy with name {strategy_name} does not exist in the repository.")
        super().__init__(status_code=404, detail="Strategy does not exist in the repository.")


class StrategyAlreadyExists(HTTPException):
    """
    Exception thrown when strategy of given name already exists in the database.
    """
    def __init__(self, strategy_name: str):
        logging.error(f"Strategy with name {strategy_name} already exists in the repository.")
        super().__init__(status_code=400, detail="Strategy already exists in the repository.")


class MissingStrategyIdentifier(HTTPException):
    """
    Exception thrown when the strategy identifier is missing.
    """
    def __init__(self, strategy_name: str):
        logging.error(f"Strategy {strategy_name} is missing an identifier.")
        super().__init__(status_code=404, detail="Strategy identifier is missing.")


class CollectorAlreadyExists(HTTPException):
    """
    Exception thrown when the training collector with a given name and version 
    already exists in the database.
    """
    def __init__(self, collector_name: str, collector_version: int):
        logging.error(f"Collector with name {collector_name} and version {collector_version} "+
                      "already exists in the repository.")
        super().__init__(status_code=400, detail="Collector already exists in the repository.")


class TransformationNotFound(HTTPException):
    """
    Exception thrown when transformation with a given id is not present in the database.
    """
    def __init__(self, transformation_id: str):
        logging.error(f"Transformation with id {transformation_id} does not exist in the repository.")
        super().__init__(status_code=404, detail="Transformation does not exist in the repository.")


class TransformationAlreadyExists(HTTPException):
    """
    Exception thrown when transformation with a given id already exists in the database.
    """
    def __init__(self, transformation_id: str):
        logging.error(f"Transformation with id {transformation_id} already exists in the repository.")
        super().__init__(status_code=400, detail="Transformation already exists in the repository.")


class MissingStorageIdentifier(HTTPException):
    """
    Exception thrown when the storage identifier of a transformation is missing.
    """       
    def __init__(self, transformation_id: str):
        logging.error(f"Transformation with id {transformation_id} is missing a storage identifier.")
        super().__init__(status_code=404, detail="Storage identifier is missing.")


class UnrecognizedInternalError(HTTPException):
    """
    Exception thrown when there is an unrecognized type of error.
    """
    def __init__(self, error: Exception, msg: str):
        logging.error(f'An internal error occurred: {msg}.')
        logging.error(f'Error details: {error}.')
        super().__init__(status_code=500, detail=f'An internal error occurred. Details: {msg}.')

