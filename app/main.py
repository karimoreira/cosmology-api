from fastapi import FastAPI, Depends, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.models.schemas import CosmologyParams, CosmologyResponse
from app.services.cosmology_service import ICosmologyModel, AstropyCosmologyService

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Astronomy Cosmology BaaS (Backend as a Service)",
    description="Motor abstrato de cálculos cosmológicos com base no astropy com injeção de dependências e proteção contra abuso."
)

import os
static_dir = os.path.join(os.path.dirname(__file__), "static")
if not os.path.exists(static_dir):
    os.makedirs(static_dir)

app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
def read_index():
    return FileResponse(os.path.join(static_dir, "index.html"))

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

def get_cosmology_service() -> ICosmologyModel:
    return AstropyCosmologyService()

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "API está online"}

@app.post("/api/v1/calculate", response_model=CosmologyResponse)
@limiter.limit("5/minute")
def calculate_cosmology(
    request: Request,
    params: CosmologyParams, 
    service: ICosmologyModel = Depends(get_cosmology_service)
):
    result = service.calculate(params)
    return result
