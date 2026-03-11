from fastapi import FastAPI
from adapters.api.dosis_controller import router

app = FastAPI()

app.include_router(router)