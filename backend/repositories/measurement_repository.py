from backend.models.measurement import Measurement


class MeasurementRepository:
    def __init__(self):
        #
        self._measurement: dict[tuple[str, str], Measurement] = {}

    def add_measurement(self, measurement: Measurement) -> Measurement:
        key = (measurement.type, measurement.location)
        self._measurement[key] = measurement
        return measurement

    def get_measurement(
        self, measurement_type: str, measurement_location: str
    ) -> Measurement | None:
        key = (measurement_type, measurement_location)
        return self._measurement.get(key)
