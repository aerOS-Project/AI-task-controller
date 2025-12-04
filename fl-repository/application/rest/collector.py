import logging

from fastapi import APIRouter, Response, status

from application.datamodels.models import MLCollector
from application.service.database import MongoDb

router = APIRouter(
    prefix="/collector",
    tags=["training-collector-operations"],
)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_collector(collector: MLCollector):
    MongoDb.add_new_collector(collector)

    logging.info(f'Collector with name {collector.name} and version {collector.version} was created successfully.')
    return Response(status_code=201)