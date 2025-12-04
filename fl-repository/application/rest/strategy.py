import logging

from fastapi import APIRouter, Response, UploadFile, File, status
from fastapi.responses import StreamingResponse

from application.datamodels.models import MLStrategy, MLStrategyData
from application.service.database import MongoDb


router = APIRouter(
    prefix="/strategy",
    tags=["strategy-related-operations"],
)


@router.get("/")
async def get_strategy_list():
    strategies = MongoDb.get_all_strategies()

    logging.info("Available strategies retrieved successfully")
    return list(strategies)


@router.get("/{name}")
async def get_strategy(name: str):
    file_handler = MongoDb.get_strategy_data_by_name(name)

    logging.info(f"Data for strategy {name} was prepared and is ready for parsing.")
    return StreamingResponse(MongoDb.read_gridfs(file_handler), media_type="application/octet-stream")


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_strategy(strategy: MLStrategy):
    MongoDb.add_new_strategy(strategy)

    logging.info(f"Strategy {strategy.strategy_name} stored successfully")
    return Response(status_code=201)


@router.put("/{name}", status_code=status.HTTP_204_NO_CONTENT)
async def update_strategy(name: str, file: UploadFile = File(...)):
    data = await file.read()
    MongoDb.update_strategy_with_data(data, name)

    logging.info(f"Strategy {name} updated successfully")
    return Response(status_code=204)


@router.put("/meta/{name}", status_code=status.HTTP_204_NO_CONTENT)
async def update_strategy_meta(name: str, meta: MLStrategyData):
    MongoDb.update_strategy_with_meta_data(meta, name)

    logging.info(f"Metadata of the strategy {name} was updated successfully")
    return Response(status_code=204)


@router.delete("/{name}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_strategy(name: str):
    MongoDb.delete_strategy_with_name(name)

    logging.info(f"Strategy {name} deleted successfully")
    return Response(status_code=204)
