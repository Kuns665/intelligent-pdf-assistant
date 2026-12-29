
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router

app = FastAPI(
    title="Intelligent PDF Assistant",
    description="Assistant IA capable de répondre aux questions à partir de documents PDF.",
    version="1.0.0"
)

# Configuration CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.get("/")
def accueil():
    return {
        "message": "Bienvenue dans Intelligent PDF Assistant",
        "status": "Backend opérationnel"
    }


@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "message": "Le serveur fonctionne correctement"
    }
