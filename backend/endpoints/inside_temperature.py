from fastapi import FastAPI, Response, status, HTTPException
from backend.models.measurement import Measurement
from backend.services.measurement_service import MeasurementService


def map_inside_temperature_endpoints(app: FastAPI, service: MeasurementService) -> None:
    @app.post(
        "/api/temperature/inside",
        status_code=status.HTTP_201_CREATED,
        response_model=Measurement,
    )
    def add_inside_temperature(measurement: Measurement, response: Response):
        if measurement.type != "temperature":
            raise HTTPException(status_code=422, detail="Invalid measurement type.")

        if measurement.location != "inside":
            raise HTTPException(status_code=422, detail="Invalid measurement location.")

        try:
            created = service.add_measurement(measurement)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error))
        if created is None:
            return Response(status_code=status.HTTP_409_CONFLICT)
        response.headers["Location"] = "/api/temperature/inside/latest"
        return created

    @app.get("/api/temperature/inside/latest", response_model=Measurement)
    def get_inside_temperature():
        measurement = service.get_measurement("temperature", "inside")
        if measurement is None:
            return Response(status_code=status.HTTP_404_NOT_FOUND)
        return measurement
