from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from repositories.measurement_repository import MeasurementRepository
from services.measurement_service import MeasurementService
from endpoints.outside_temperature import map_outside_temperature_endpoints
from endpoints.inside_temperature import map_inside_temperature_endpoints
from endpoints.humidity import map_inside_humidity_endpoints
from endpoints.pressure import map_inside_pressure_endpoints

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins= ["*"],
    allow_methods= ["*"],
    allow_headers= ["*"]
)

repository = MeasurementRepository()
service = MeasurementService(repository)

map_outside_temperature_endpoints(app, service)
map_inside_temperature_endpoints(app, service)
map_inside_humidity_endpoints(app, service)
map_inside_pressure_endpoints(app, service)
