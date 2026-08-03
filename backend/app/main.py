from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.task_router import router as task_router
from app.database import init_db

app = FastAPI()

GLOBAL_PREFIX = "/api"
origins = ["http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router, prefix=GLOBAL_PREFIX)

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/api")
async def api_healthy_check():
    return {"message": "Healthy"}
