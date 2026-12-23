from unittest import TestCase
from pydantic import ValidationError
from backend.models.measurement import Measurement
from backend.repositories.measurement_repository import MeasurementRepository
from backend.services.measurement_service import MeasurementService


class InsideTemperatureServiceTest(TestCase):
    def setUp(self) -> None:
        self.repository = MeasurementRepository()
        self.service = MeasurementService(self.repository)

    def test_should_add_valid_inside_temperature(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="temperature",
            location="inside",
            value=22.5,
            unit="°C",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        # Act
        response = self.service.add_measurement(expected)
        # assert
        self.assertEqual(response, expected)

    def test_should_raise_validation_error_when_timestamp_is_empty(self):
        # Act and assert
        with self.assertRaises(ValidationError):
            Measurement(
                deviceId="test-device",
                type="temperature",
                location="inside",
                value=22.5,
                unit="°C",
                timestamp="",
            )

    def test_should_raise_error_when_inside_temperature_is_negative(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="temperature",
            location="inside",
            value=-22.5,
            unit="°C",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(
            str(context.exception), "Inside temperature cannot be negative."
        )

    def test_should_raise_error_when_inside_temperature_unit_is_invalid(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="temperature",
            location="inside",
            value=22.5,
            unit="hPa",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(str(context.exception), "Temperature unit must be °C.")
