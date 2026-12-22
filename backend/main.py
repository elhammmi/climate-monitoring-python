from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from backend.repositories.measurement_repository import MeasurementRepository
from backend.services.measurement_service import MeasurementService
from backend.endpoints.outside_temperature import map_outside_temperature_endpoints
from backend.endpoints.inside_temperature import map_inside_temperature_endpoints
from backend.endpoints.humidity import map_inside_humidity_endpoints
from backend.endpoints.pressure import map_inside_pressure_endpoints

def create_app() -> FastAPI:
    app = FastAPI(title="Climate Monitoring API")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"]
    )

    repository = MeasurementRepository()
    service = MeasurementService(repository)

    map_outside_temperature_endpoints(app, service)
    map_inside_temperature_endpoints(app, service)
    map_inside_humidity_endpoints(app, service)
    map_inside_pressure_endpoints(app, service)

    frontend_path = Path(__file__).resolve().parent.parent / "frontend"

    app.mount(
        "/",
        StaticFiles(directory=frontend_path, html=True),
        name="frontend"
    )

    return app


app = create_app()
