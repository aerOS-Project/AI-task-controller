import logging

from fastapi import APIRouter, Response, status, UploadFile, File
from fastapi.responses import StreamingResponse

from application.datamodels.models import FLDataTransformation
from application.service.database import MongoDb


router = APIRouter(
    prefix="/transformation",
    tags=["transformation-operations"],
)


@router.get("/")
async def get_transformation_list():
    transformations = MongoDb.get_all_transformations()

    logging.info("Available transformations retrieved successfully.")
    return list(transformations)


@router.get("/{id}")
async def get_transformation(id: str):
    file_handler = MongoDb.get_transformation_data_by_id(id)

    logging.info(f"Data for transformation {id} was prepared and is ready for parsing.")
    return StreamingResponse(MongoDb.read_gridfs(file_handler), media_type="application/octet-stream")


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_transformation(transformation: FLDataTransformation):
    MongoDb.add_new_transformation(transformation)

    logging.info(f'Transformation with id {transformation.id} was created successfully.')
    return Response(status_code=201)


@router.put("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_transformation(id: str, file: UploadFile = File(...)):
    data = await file.read()
    MongoDb.update_transformation_with_data(data, id)

    logging.info(f'Transformation with id {id} was updated successfully.')
    return Response(status_code=204)


@router.put("/meta/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_transformation_meta(meta: FLDataTransformation):
    MongoDb.update_transformation_meta_data(meta)

    logging.info(f'Metadata of the transformation with id {meta.id} was updated successfully')
    return Response(status_code=204)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_transformation(id: str):
    MongoDb.delete_transformation_by_id(id)

    logging.info(f'Transformation with id {id} was deleted successfully.')
    return Response(status_code=204)
