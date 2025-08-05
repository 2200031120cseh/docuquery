from fastapi import FastAPI
from .routes import router  # relative import

app = FastAPI(title="DocuQuery API")

app.include_router(router)
