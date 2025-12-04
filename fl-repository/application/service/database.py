import logging

import pymongo
import gridfs

from bson import ObjectId

from application.exceptions.exceptions import *
from application.config.env_config import DB_PORT, DB_ADDRESS
from application.datamodels.models import FLDataTransformation, MLModel, MLModelData, \
    MLTrainingResults, MLStrategy, MLStrategyData, MLCollector

class MongoDb(object):
    """
    Singleton that handles operations performed on the Mongo database.
    """
    client = None


    @classmethod
    def open_connection(cls):
        """
        Methods opens a connection to the database.
        """
        if cls.client is None:
            cls.client = pymongo.MongoClient(DB_ADDRESS, int(DB_PORT))
            logging.info(f"Connection established {DB_ADDRESS}:{DB_PORT}")
        else:
            logging.warning("Connection already open.")
    

    @classmethod
    def close_connection(cls):
        """
        Method closes the connection to the database.
        """
        if cls.client is not None:
            cls.client.close()
            cls.client = None
            logging.info(f"Connection closed {DB_ADDRESS}:{DB_PORT}")
        else:
            logging.warning("No connection to close.")


    @classmethod
    def is_model_in_repository(cls, model_name: str, model_version: str) -> bool:
        """
        Method finds if a model with the given name and version exists in the database.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.
        """
        matching_models = cls.client.repository.models\
                                .find({'model_name': model_name, 'model_version': model_version})\
                                .limit(1)
        return len(list(matching_models)) > 0
    

    @classmethod
    def get_all_models(cls):
        """
        Method retrieves all models from the database.
        """
        return cls.client.repository.models.find({}, {'_id': 0})
    

    @classmethod
    def get_available_models(cls):
        """
        Method retrieves all available models from the database (sorted by their upload date).
        """
        files = cls.client.repository_grid.fs.files
        
        return files.find({}, {'_id': 0}).sort('uploadDate', 1)
    

    @classmethod
    def get_model(cls, model_name: str, model_version: str) -> dict:
        """
        Method retrieves the model with the given name and version.
        
        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.
        """
        return cls.client.repository.models.find_one({'model_name': model_name, 'model_version': model_version})
    

    @classmethod
    def get_trained_model(cls, file_name: str):
        """
        Method retrieves the model with the given name and version that has been trained.

        Attributes:
        file_name (str): The name of the binary file containing model data.
        """
        files = cls.client.repository_grid.fs.files
        
        return files.find({'filename': file_name}, {'_id': 0})\
                    .sort('uploadDate', -1)\
                    .limit(1)


    @classmethod
    def get_model_data(cls, model_name: str, model_version: str):
        """
        Method retrieves the data for the model with the given name and version.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.

        Raises:
        ModelNotFound: If the model does not exist in the database.
        UnrecognizedInternalError: If an internal error occurs while reading model's data.
        """
        model = cls.get_model(model_name, model_version)

        if model is None:
            raise ModelNotFound(model_name, model_version)
        if not cls.is_value_present(model, 'model_id'):
            raise ModelDataNotFound(model_name, model_version)
        
        model_id = model['model_id']
        fs = gridfs.GridFSBucket(cls.client.repository_grid)

        try:
            file_handler = fs.open_download_stream(ObjectId(model_id))
            return file_handler
        except Exception as e:
            print("err")
            raise UnrecognizedInternalError(e, f"An unexpected error occurred while reading model data")
    

    @classmethod
    def get_model_metadata(cls, model_name: str, model_version: str) -> dict:
        """
        Method retrieves the metadata of the model with the given name and version.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.

        Raises:
        ModelNotFound: If the model does not exist in the database.
        """
        if(not cls.is_model_in_repository(model_name, model_version)):
            raise ModelNotFound(model_name, model_version)
        
        return cls.client.repository.models.find_one({'model_name': model_name, 
                                                      'model_version': model_version}, 
                                                      {'_id': 0})
    

    @classmethod
    def add_new_model(cls, model: MLModel) -> None:
        """
        Method adds a new model to the database.

        Attributes:
        model (MLModel): The model to be added.

        Raises:
        ModelAlreadyExists: If the model already exists in the database.
        UnrecognizedInternalError: If an internal error occurs
        """
        if(cls.is_model_in_repository(model.model_name, model.model_version)):
            raise ModelAlreadyExists(model.model_name, model.model_version)
        try:
            cls.client.repository.models.insert_one(model.dict(by_alias=True))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Model with name {model.model_name} and " +
                                            f"version {model.model_version} could not be added to the database")
        

    @classmethod
    def update_model_with_data(cls, data: bytes, model_name: str, model_version: str) -> None:
        """
        Method updates the model of given name and version with the provided data.

        Attributes:
        data (bytes): The data to store.
        model_name (str): The name of the model.
        model_version (str): The version of the model.

        Raises:
        ModelNotFound: If the model does not exist in the database.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_model_in_repository(model_name, model_version)):
            raise ModelNotFound(model_name, model_version)

        database = cls.client.repository
        data_grid = cls.client.repository_grid
        fs = gridfs.GridFS(data_grid)   
        
        try:
            model_id = fs.put(data, filename=f'model/{model_name}/{model_version}')
            database.models.update_one({'model_name': model_name, 'model_version': model_version},
                                        {"$set": {"model_id": str(model_id)}},
                                        upsert=False)
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Model with name {model_name} and version " +
                                            f"{model_version} could not be updated.")
        

    @classmethod
    def update_model_with_meta_data(cls, metadata: MLModelData, model_name: str, model_version: str) -> None:
        """
        Method updates the model of given name and version with the provided metadata.

        Attributes:
        metadata (MetaData): The metadata to store.
        model_name (str): The name of the model.
        model_version (str): The version of the model.

        Raises:
        ModelNotFound: If the model does not exist in the database.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_model_in_repository(model_name, model_version)):
            raise ModelNotFound(model_name, model_version)
        
        try:
            cls.client.repository.models.update_one({'model_name': model_name, 
                                                     'model_version': model_version},
                                                    {"$set": {"meta": dict(metadata)}},
                                                    upsert=False)
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Metadata of the model with name {model_name} " +
                                            f"and version {model_version} could not be updated.")
        
    
    @classmethod
    def delete_model_data(cls, model_name: str, model_version: str) -> None:
        """
        Method deletes the model of given name and version from the database.
        
        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.

        Raises:
        ModelNotFound: If the model does not exist in the database.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_model_in_repository(model_name, model_version)):
            raise ModelNotFound(model_name, model_version)
        
        database = cls.client.repository
        data_grid = cls.client.repository_grid
        fs = gridfs.GridFS(data_grid)

        model = cls.get_model(model_name, model_version)
        model_id = model['model_id']

        try:
            database.models.delete_many({'model_name': model_name, 
                                         'model_version': model_version, 
                                         'model_id': model_id})
            fs.delete(ObjectId(model_id))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Data of the model with name {model_name} and version " +
                                            f"{model_version} could not be deleted.")
        

    @classmethod
    def are_training_results_available(cls, model_name: str, model_version: str, training_id: str) -> bool:
        """
        Method verifies if training results are available for a given model an training identifier.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.
        training_id (str): The identifier of the training. 
        """
        matching_training = cls.client.repository.results\
                            .find({'model_name': model_name, 'model_version': model_version, 'training_id': training_id})\
                            .limit(1)
        return len(list(matching_training)) > 0


    @classmethod
    def get_training_results(cls):
        """
        Method returns all available results of models' training.

        Raises:
        UnrecognizedInternalError: If an internal error occurs.
        """
        try:
            return cls.client.repository.results.find({}, {'_id': 0})
        except Exception as e:
            raise UnrecognizedInternalError(e, "Couldn't fetch training results")


    @classmethod
    def get_training_results_for_model(cls, model_name: str, model_version: str) -> dict:
        """
        Method returns the results of training a model with specific name and version.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.

        Raises:
        UnrecognizedInternalError: If an internal error occurs.
        """
        try:
            return cls.client.repository.results.find({'model_name': model_name, 
                                                       'model_version': model_version}, 
                                                       {'_id': 0})
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't fetch training results for model " +
                                            f"{model_name}, version {model_version}")


    @classmethod
    def get_training_results_for_training(cls, model_name: str, model_version: str, training_id: str) -> dict:
        """
        Method returns the results of training a model with specific name and version.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.
        training_id (str): The identifier of the training.
        """
        return cls.client.repository.results.find_one({'model_name': model_name, 
                                                       'model_version': model_version,
                                                       'training_id': training_id})
        
        
    @classmethod
    def get_training_weights(cls, model_name: str, model_version: str, training_id: str):
        """
        Method returns weights corresponding to a given training.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.
        training_id (str): The identifier of the training.

        Raises:
        TrainingResultsNotFound: If training results are not present.
        MissingWeights: If the weights are missing.
        """
        if(not cls.are_training_results_available(model_name, model_version, training_id)):
            raise TrainingResultsNotFound(model_name, model_version, training_id)

        training_results = cls.get_training_results_for_training(model_name, model_version, training_id)

        if(not cls.is_value_present(training_results, 'weights_id')):
            raise MissingWeights(model_name, model_version, training_id)

        model_id = training_results["weights_id"]
        fs = gridfs.GridFS(cls.client.repository_grid)

        return fs.get(ObjectId(model_id)).read()


    @classmethod    
    def add_new_training_results(cls, training: MLTrainingResults):
        """
        Method creates and stores training results in the repository.

        Attributes:
        training (MLTrainingResults): The results of a given training.

        Raises:
        TrainingResultsAlreadyExist: If the training results are already inside the repository.
        UnrecognizedInternalError: If an internal error occurs.

        Note: It is assumed that training with a given id for a given model and its version is unique.
        """
        if(cls.are_training_results_available(training.model_name, training.model_version, training.training_id)):
            raise TrainingResultsAlreadyExist(training.model_name, training.model_version, training.training_id)
        
        try:
            cls.client.repository.results.insert_one(training.dict(by_alias=True))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't create results for training {training.training_id}")


    @classmethod
    def update_training_results(cls, model_name: str, model_version: str, training_id: str, 
                                configuration_id: str, data: bytes):
        """
        Method updates the results of a given training.

        Attributes:
        model_name (str): The name of the model.
        model_version (str): The version of the model.
        training_id (str): The identifier of the training.
        configuration_id (str): The identifier of the configuration.
        data (bytes): The data to store.

        Raises:
        TrainingResultsNotFound: If training results are not present.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.are_training_results_available(model_name, model_version, training_id)):
            raise TrainingResultsNotFound(model_name, model_version, training_id)
    
        fs = gridfs.GridFS(cls.client.repository_grid)
    
        try:
            weights_id = fs.put(data, filename=f'weights/{model_name}/{model_version}/{configuration_id}',
                                            training_id=f'{training_id}')
            cls.client.repository.results.update_one({'model_name': model_name, 
                                                    'model_version': model_version, 
                                                    'training_id': training_id},
                                                    {"$set": {"weights_id": str(weights_id)}},
                                                    upsert=False)
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't update results for training {training_id}")
    
    
    @classmethod
    def delete_training_results(cls, model_name: str, model_version: str, training_id: str):
        """
        Method removes existing training results from the database.

        
        Raises:
        TrainingResultsNotFound: If training results are not present.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.are_training_results_available(model_name, model_version, training_id)):
            raise TrainingResultsNotFound(model_name, model_version, training_id)
        
        fs = gridfs.GridFS(cls.client.repository_grid)
        weights_id = cls.get_training_results_for_training(model_name, model_version, training_id)['weights_id']
        
        try:
            cls.client.repository.results.delete_many({'model_name': model_name, 
                                                        'model_version': model_version, 
                                                        'training_id': training_id})
            fs.delete(ObjectId(weights_id))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't remove results for training {training_id}")
        
    @classmethod
    def is_strategy_available(cls, strategy_name: str) -> bool:
        """
        Method verifies if a strategy with a given name exists in the database.

        Attributes:
        strategy_name (str): The name of the strategy.
        """
        strategies = cls.client.repository.strategies\
                            .find({'strategy_name': strategy_name})\
                            .limit(1)
        return len(list(strategies)) > 0
    
    @classmethod
    def get_all_strategies(cls):
        """
        Method returns all strategies from the database.
        """
        return cls.client.repository.strategies.find({}, {'_id': 0})
    

    @classmethod
    def get_strategy_data_by_name(cls, strategy_name: str):
        """
        Method returns the data for a strategy with a given name.

        Attributes:
        strategy_name (str): The name of the strategy.

        Raises:
        StrategyNotFound: If the strategy does not exist.
        MissingStrategyIdentifier: If the strategy identifier is missing.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_strategy_available(strategy_name)):
            raise StrategyNotFound(strategy_name)
        
        strategy = cls.client.repository.strategies.find_one({'strategy_name': strategy_name}, {'_id': 0})

        if(not cls.is_value_present(strategy, 'strategy_id')):
            raise MissingStrategyIdentifier(strategy_name)
        
        strategy_id = strategy['strategy_id']
        fs = gridfs.GridFSBucket(cls.client.repository_grid)

        try:
            file_handler = fs.open_download_stream(ObjectId(strategy_id))
            return file_handler
        except Exception as e:
            raise UnrecognizedInternalError(e, f"An unexpected error occurred while reading strategy data")
        
    
    @classmethod
    def add_new_strategy(cls, strategy: MLStrategy):
        """
        Method adds a new strategy to the database.

        Attributes:
        strategy (MLStrategy): The strategy to add.

        Raises:
        StrategyAlreadyExists: If the strategy already exists.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(cls.is_strategy_available(strategy.strategy_name)):
            raise StrategyAlreadyExists(strategy.strategy_name)
        
        try:
            cls.client.repository.strategies.insert_one(strategy.dict(by_alias=True))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't add strategy {strategy.strategy_name} to the database")
        

    @classmethod
    def update_strategy_with_data(cls, data: bytes, strategy_name: str):
        """
        Method updates the strategy with the given name with the provided data.

        Attributes:
        data (bytes): The data to store.
        strategy_name (str): The name of the strategy.

        Raises:
        StrategyNotFound: If the strategy does not exist.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_strategy_available(strategy_name)):
            raise StrategyNotFound(strategy_name)
        
        database = cls.client.repository
        fs = gridfs.GridFS(cls.client.repository_grid)

        try:
            strategy_id = fs.put(data, filename=f'strategy/{strategy_name}')
            database.strategies.update_one({'strategy_name': strategy_name},
                                            {"$set": {"strategy_id": str(strategy_id)}},
                                            upsert=False)
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't update strategy {strategy_name}")
        

    @classmethod
    def update_strategy_with_meta_data(cls, metadata: MLStrategyData, strategy_name: str):
        """
        Method updates the strategy with the given name with the provided metadata.

        Attributes:
        metadata (MetaData): The metadata to store.
        strategy_name (str): The name of the strategy.

        Raises:
        StrategyNotFound: If the strategy does not exist.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_strategy_available(strategy_name)):
            raise StrategyNotFound(strategy_name)
        
        try:
            cls.client.repository.strategies.update_one({'strategy_name': strategy_name},
                                                        {"$set": {"meta": dict(metadata.meta)}},
                                                        upsert=False)
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't update metadata for strategy {strategy_name}")
        

    @classmethod
    def delete_strategy_with_name(cls, strategy_name: str):
        """
        Method removes the strategy with the given name from the database.
        
        Attributes:
        strategy_name (str): The name of the strategy.
        
        Raises:
        StrategyNotFound: If the strategy does not exist.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_strategy_available(strategy_name)):
            raise StrategyNotFound(strategy_name)
        
        database = cls.client.repository
        fs = gridfs.GridFS(cls.client.repository_grid)

        strategy = cls.client.repository.strategies.find_one({'strategy_name': strategy_name})

        if(not cls.is_value_present(strategy, 'strategy_id')):
            raise MissingStrategyIdentifier(strategy_name)

        strategy_id = strategy['strategy_id']

        try:
            database.strategies.delete_many({'strategy_name': strategy_name})
            fs.delete(ObjectId(strategy_id))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't delete strategy {strategy_name}")
        

    @classmethod
    def is_collector_available(cls, collector_name: str, collector_version: int) -> bool:
        """
        Method verifies if a collector with a given name and version exists in the database.

        Attributes:
        collector_name (str): The name of the collector.
        collector_version (int): The version of the collector.
        """
        collectors = cls.client.repository.collectors\
                        .find({'name': collector_name, 'version': collector_version})\
                        .limit(1)
        return len(list(collectors)) > 0


    @classmethod
    def add_new_collector(cls, collector: MLCollector):
        """
        Method adds a new collector to the database.

        Attributes:
        collector (MLCollector): The collector to add.

        Raises:
        CollectorAlreadyExists: If the collector already exists.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(cls.is_collector_available(collector.name, collector.version)):
            raise CollectorAlreadyExists(collector.name, collector.version)
        
        try:
            print("te")
            cls.client.repository.collectors.insert_one(collector.dict(by_alias=True))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't add collector {collector.name} {collector.version} to the database")
        
    
    @classmethod
    def is_transformation_available(cls, id: str):
        """
        Method verifies if a transformation with a given id exists in the database.

        Attributes:
        id (str): The identifier of the transformation.
        """
        transformations = cls.client.repository.transformations\
                            .find({'id': id})\
                            .limit(1)
        return len(list(transformations)) > 0


    @classmethod
    def get_all_transformations(cls):
        """
        Method returns all transformations from the database.
        """
        return cls.client.repository.transformations.find({}, {'_id': 0, 'storage_id': 0})
    

    @classmethod
    def get_transformation_data_by_id(cls, transformation_id: str):
        """
        Method returns the data for a transformation with a given id.

        Attributes:
        transformation_id (str): The identifier of the transformation.

        Raises:
        TransformationNotFound: If the transformation does not exist.
        """
        if(not cls.is_transformation_available(transformation_id)):
            raise TransformationNotFound(transformation_id)
        
        transformation = cls.client.repository.transformations.find_one({'id': transformation_id}, {'_id': 0})

        if(not cls.is_value_present(transformation, 'storage_id')):
            raise MissingStorageIdentifier(transformation_id)
        
        fs = gridfs.GridFSBucket(cls.client.repository_grid)
        storage_id = transformation['storage_id']

        try:
            file_handler = fs.open_download_stream(ObjectId(storage_id))
            return file_handler
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't read transformation {transformation_id} data.")


    @classmethod
    def add_new_transformation(cls, transformation: FLDataTransformation):
        """
        Method adds a new transformation to the database.

        Attributes:
        transformation (FLDataTransformation): The transformation to add.

        Raises:
        TransformationAlreadyExists: If the transformation already exists.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(cls.is_transformation_available(transformation.id)):
            raise TransformationAlreadyExists(transformation.id)
        
        try:
            cls.client.repository.transformations.insert_one(transformation.dict(by_alias=True))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't add transformation {transformation.id} to the database")
        

    @classmethod
    def update_transformation_with_data(cls, data: bytes, transformation_id: str):
        """
        Method updates the transformation with the given id with the provided data.

        Attributes:
        data (bytes): The data to store.
        transformation_id (str): The identifier of the transformation.

        Raises:
        TransformationNotFound: If the transformation does not exist.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_transformation_available(transformation_id)):
            raise TransformationNotFound(transformation_id)
        
        database = cls.client.repository
        fs = gridfs.GridFS(cls.client.repository_grid)

        try:
            storage_id = fs.put(data, filename = f'transformation/{transformation_id}')
            database.transformations.update_one({'id': transformation_id},
                                                {"$set": {"storage_id": str(storage_id)}},
                                                upsert=False) 
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't update transformation {transformation_id}")
        

    @classmethod
    def update_transformation_meta_data(cls, meta: FLDataTransformation):
        """
        Method updates the metadata of a transformation with the given id.

        Attributes:
        meta (FLDataTransformation): The metadata to store.

        Raises:
        TransformationNotFound: If the transformation does not exist.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_transformation_available(meta.id)):
            raise TransformationNotFound(meta.id)
        
        try:
            cls.client.repository.transformations.update_one({'id': meta.id},
                                                            {"$set": meta.dict(by_alias=True)},
                                                            upsert=False)
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't update metadata for transformation {meta.id}")
        

    @classmethod
    def delete_transformation_by_id(cls, transformation_id: str):
        """
        Method removes a transformation with a given id from the database.

        Attributes:
        transformation_id (str): The identifier of the transformation.

        Raises:
        TransformationNotFound: If the transformation does not exist.
        UnrecognizedInternalError: If an internal error occurs.
        """
        if(not cls.is_transformation_available(transformation_id)):
            raise TransformationNotFound(transformation_id)
        
        database = cls.client.repository
        fs = gridfs.GridFS(cls.client.repository_grid)

        transformation = cls.client.repository.transformations.find_one({'id': transformation_id})

        if(not cls.is_value_present(transformation, 'storage_id')):
            raise MissingStorageIdentifier(transformation_id)

        storage_id = transformation['storage_id']

        try:
            database.transformations.delete_many({'id': transformation_id})
            fs.delete(ObjectId(storage_id))
        except Exception as e:
            raise UnrecognizedInternalError(e, f"Couldn't delete transformation {transformation_id}")
            

    def is_value_present(object: dict, key_name: str):
        """
        Method verifies if a given key is present in the dictionary and confirms 
        that its value is not None.

        Attributes:
        object (dict): The dictionary to check.
        key_name (str): The name of the key to verify.
        """
        return key_name in object and object[key_name] is not None


    @staticmethod
    def read_gridfs(file_handler):
        """
        Method reads the model data from the file handler.
        
        Attributes:
        file_handler: The file handler to read the data from.
        """
        eachline = file_handler.readline()
        while eachline:
            yield eachline
            eachline = file_handler.readline()
