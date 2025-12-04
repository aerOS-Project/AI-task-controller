import logging
import base64

from http import HTTPStatus
from fastapi import APIRouter, Response, UploadFile, File, status

from application.datamodels.models import MLTrainingResults
from application.service.database import MongoDb


router = APIRouter(
    prefix="/training-results",
    tags=["training-operations"],
)


@router.get("/")
async def get_all_training_results():
    results = MongoDb.get_training_results()

    logging.info("Training results were retrieved successfully.")
    return list(results)


@router.get("/{model_name}/{model_version}")
async def get_results_list(model_name: str, model_version: str):
    results = MongoDb.get_training_results_for_model(model_name, model_version)

    logging.info(f"Training results for model {model_name} {model_version} were retrieved successfully.")
    return list(results)


@router.get("/weights/{model_name}/{model_version}/{training_id}")
async def get_results_weights(model_name: str, model_version: str, training_id: str):
    outputdata = MongoDb.get_training_weights(model_name, model_version, training_id)

    logging.info(f"Training weights for model {model_name} {model_version} and training {training_id} " +
                 "were successfully retrieved.")
    return Response(content=base64.b64encode(outputdata))


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_training_results(training: MLTrainingResults):
    MongoDb.add_new_training_results(training)
    logging.info(f"Training results for training with id {training.training_id} stored successfully.")


@router.put("/{model_name}/{model_version}/{training_id}/{configuration_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_results(model_name: str, 
                         model_version: str, 
                         training_id: str, 
                         configuration_id: str, 
                         file: UploadFile = File(...)):
    data = await file.read()
    MongoDb.update_training_results(model_name, model_version, training_id, configuration_id, data)

    logging.info(f"Training results for training with id {training_id} updated successfully.")
    return Response(status_code=204)


@router.delete("/{model_name}/{model_version}/{training_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_training_results(model_name: str, model_version: str, training_id: str):
    MongoDb.delete_training_results(model_name, model_version, training_id)

    logging.info(f"Training results for training with id {training_id} removed successfully.")
    return Response(status_code=HTTPStatus.NO_CONTENT.value)

