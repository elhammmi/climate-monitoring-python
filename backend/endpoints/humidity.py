from fastapi import FastAPI, Response, status, HTTPException
from backend.models.measurement import Measurement
from backend.services.measurement_service import MeasurementService


def map_inside_humidity_endpoints(app: FastAPI, service: MeasurementService) -> None:
    @app.post("/api/inside/humidity",status_code=status.HTTP_201_CREATED, response_model=Measurement)
    def add_inside_humidity(measurement: Measurement, response: Response):
        if measurement.type != "humidity":
            raise HTTPException(status_code=422, detail="Invalid measurement type.")

        if measurement.location != "inside":
                raise HTTPException(status_code=422, detail="Invalid measurement location.")

        created = service.add(measurement)
        if created is None:
            return Response(status_code= status.HTTP_409_CONFLICT)
        response.headers["Location"] ="/api/inside/humidity"
        return created

    @app.get("/api/inside/humidity", response_model= Measurement)
    def get_inside_humidity():
        measurement = service.get_measurement("humidity", "inside")
        if measurement is None:
            return Response(status_code=status.HTTP_404_NOT_FOUND)
        return measurement
