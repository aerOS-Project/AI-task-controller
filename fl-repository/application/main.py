import uvicorn

from fastapi import FastAPI
from contextlib import asynccontextmanager

import application.rest.model as model
import application.rest.models as models
import application.rest.training as training
import application.rest.strategy as strategy
import application.rest.collector as collector
import application.rest.transformation as transformation

from application.service.database import MongoDb

from application.config.logger_config import set_up_logger
from application.config.env_config import HOST, PORT

set_up_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("test")
    MongoDb.open_connection()
    yield
    MongoDb.close_connection()


app = FastAPI(lifespan=lifespan)

app.include_router(model.router)
app.include_router(models.router)
app.include_router(training.router)
app.include_router(strategy.router)
app.include_router(collector.router)
app.include_router(transformation.router)


if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=int(PORT))
