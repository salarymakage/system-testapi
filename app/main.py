from fastapi import FastAPI
from app.routes.auth import router as auth_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Auth API")

origins = ["*"]  # Allow all origins for development

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # or ["*"] for dev only
    allow_credentials=True,
    allow_methods=["*"],            # allows OPTIONS, POST, etc.
    allow_headers=["*"],            # allows Content-Type, Authorization, etc.
)

app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "API Running"}