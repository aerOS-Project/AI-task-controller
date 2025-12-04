import logging

from typing import Optional
from fastapi import APIRouter, UploadFile, File, Response, status
from fastapi.responses import StreamingResponse

from application.datamodels.models import MLModel, MLModelData
from application.rest.training import get_results_list
from application.service.database import MongoDb

router = APIRouter(
    prefix="/model",
    tags=["model-operations"],
)

@router.get("/")
async def get_model_list(trained: Optional[bool] = None):
    models = MongoDb.get_all_models()

    if trained:
        models = [m for m in models if await get_results_list(m["model_name"], m["model_version"])]

    logging.info("Available models retrieved successfully.")
    return list(models)


@router.get("/{model_name}/{model_version}")
async def get_model(model_name: str, model_version: str):
    file_handler = MongoDb.get_model_data(model_name, model_version)

    logging.info(f"Data for model {model_name} {model_version} was prepared and is ready for parsing.")
    return StreamingResponse(MongoDb.read_gridfs(file_handler),media_type="application/octet-stream")


@router.get("/meta")
async def get_model_meta(model_name: str, model_version: str):
    metadata = MongoDb.get_model_metadata(model_name, model_version)
    
    logging.info(f'Metadata of the model with name {model_name} and version {model_version} was retrieved successfully')
    return dict(metadata)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_model(model: MLModel):
    MongoDb.add_new_model(model)
    
    logging.info(f'Model with name {model.model_name} and version {model.model_version} was created successfully.')
    return Response(status_code=201)


@router.put("/{model_name}/{model_version}", status_code=status.HTTP_204_NO_CONTENT)
async def update_model(model_name: str, model_version: str, file: UploadFile = File(...)):
    data = await file.read()
    MongoDb.update_model_with_data(data, model_name, model_version)
    
    logging.info(f'Model with name {model_name} and version {model_version} was updated successfully.') 
    return Response(status_code=204)


@router.put("/meta/{model_name}/{model_version}", status_code=status.HTTP_204_NO_CONTENT)
async def update_model_meta(model_name: str, model_version: str, meta: MLModelData):
    MongoDb.update_model_with_meta_data(meta, model_name, model_version)
    
    logging.info(f'Metadata of the model with name {model_name} and version {model_version} was updated successfully')
    return Response(status_code=204)


@router.delete("/{model_name}/{model_version}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_model(model_name: str, model_version: str):
    MongoDb.delete_model_data(model_name, model_version)

    logging.info(f'Model with name {model_name} and version {model_version} was deleted successfully')
    return Response(status_code=204)

