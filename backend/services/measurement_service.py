from backend.repositories.measurement_repository import MeasurementRepository
from backend.models.measurement import Measurement
from datetime import datetime


class MeasurementService:
    def __init__(self, repository: MeasurementRepository):
        self._repository = repository

    def add_measurement(self, measurement: Measurement) -> None | Measurement:
        self._validate_measurement(measurement)

        timestamp = self._parse_timestamp(measurement.timestamp)
        latest = self._repository.get_measurement(
            measurement.type, measurement.location
        )
        if latest is not None:
            latest_timestamp = self._parse_timestamp(latest.timestamp)
            if timestamp <= latest_timestamp:
                return None
        return self._repository.add_measurement(measurement)

    def get_measurement(
        self, measurement_type: str, measuremet_location: str
    ) -> None | Measurement:
        return self._repository.get_measurement(measurement_type, measuremet_location)

    def _validate_measurement(self, measurement: Measurement) -> None:
        match measurement.type:
            case "temperature":
                if measurement.unit != "°C":
                    raise ValueError("Temperature unit must be °C.")

                if measurement.location == "inside" and measurement.value < 0:
                    raise ValueError("Inside temperature cannot be negative.")

            case "humidity":
                if measurement.location != "inside":
                    raise ValueError("Humidity location must be inside.")
                if measurement.unit != "%":
                    raise ValueError("Humidity unit must be %.")
                if not 0 <= measurement.value <= 100:
                    raise ValueError("Humidity must be between 0 and 100.")

            case "pressure":
                if measurement.location != "inside":
                    raise ValueError("Pressure location must be inside.")
                if measurement.unit != "hPa":
                    raise ValueError("Pressure unit must be hPa.")
                if measurement.value <= 0:
                    raise ValueError("Pressure must be greater than zero.")

            case _:
                raise ValueError("Unsupported measurement type.")

    def _parse_timestamp(self, timestamp: str) -> datetime:
        normalized = timestamp.replace(" +", "+").replace(" -", "-")

        parsed = datetime.fromisoformat(normalized)

        if parsed.utcoffset() is None:
            raise ValueError("Timestamp must contain timezone information.")

        return parsed
