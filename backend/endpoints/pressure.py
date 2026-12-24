from fastapi import FastAPI, Response, status, HTTPException
from backend.models.measurement import Measurement
from backend.services.measurement_service import MeasurementService


def map_inside_pressure_endpoints(app: FastAPI, service: MeasurementService) -> None:
    @app.post(
        "/api/pressure/inside",
        status_code=status.HTTP_201_CREATED,
        response_model=Measurement,
    )
    def add_inside_pressure(measurement: Measurement, response: Response):
        if measurement.type != "pressure":
            raise HTTPException(status_code=422, detail="Invalid measurement type.")

        if measurement.location != "inside":
            raise HTTPException(status_code=422, detail="Invalid measurement location.")

        created = service.add_measurement(measurement)
        if created is None:
            return Response(status_code=status.HTTP_409_CONFLICT)
        response.headers["Location"] = "/api/pressure/inside/latest"
        return created

    @app.get("/api/pressure/inside/latest", response_model=Measurement)
    def get_inside_pressure():
        measurement = service.get_measurement("pressure", "inside")
        if measurement is None:
            return Response(status_code=status.HTTP_404_NOT_FOUND)
        return measurement
