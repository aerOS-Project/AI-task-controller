import logging

from fastapi import APIRouter
from application.service.database import MongoDb

router = APIRouter(
    prefix="/models",
    tags=["model-files-operations"],
)


@router.get("/available")
async def get_available_models():
    models = MongoDb.get_available_models()

    logging.info("Available models retrieved successfully.")
    return list(models)


@router.get("/download/shell/{filename}")
async def get_model_trained(filename: str):
    parseFilename = filename.replace("_", "/")
    model = MongoDb.get_trained_model(parseFilename)

    logging.info(f'Model from file {filename} was retrieved successfully.')
    return list(model)

