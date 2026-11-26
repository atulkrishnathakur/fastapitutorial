from contextlib import asynccontextmanager
from fastapi import FastAPI


def app_start_msg():
    return "Application: Started"

ml_models = {}
@asynccontextmanager
async def lifespan_check(app: FastAPI):
    ml_models["answer_to_everything"] = app_start_msg()
    print(ml_models['answer_to_everything'])
    yield # most required in lifespan
    print("App shutdown: cleaning up")
    ml_models.clear()