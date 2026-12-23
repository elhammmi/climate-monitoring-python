from unittest import TestCase
from pydantic import ValidationError
from backend.models.measurement import Measurement
from backend.repositories.measurement_repository import MeasurementRepository
from backend.services.measurement_service import MeasurementService


class OutsideTemperatureServiceTest(TestCase):
    def setUp(self) -> None:
        self.repository = MeasurementRepository()
        self.service = MeasurementService(self.repository)

    def test_should_add_valid_outside_temperature(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="temperature",
            location="outside",
            value=22.5,
            unit="°C",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        # Act
        response = self.service.add_measurement(expected)
        # assert
        self.assertEqual(response, expected)

    def test_should_raise_error_when_outside_temperature_is_invalid(self):
        # Act and assert
        with self.assertRaises(ValidationError):
            Measurement(
                deviceId="test-device",
                type="temperature",
                location="outside",
                value=22.5,
                unit="°C",
                timestamp="",
            )

    def test_should_add_negative_outside_temperature(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="temperature",
            location="outside",
            value=-22.5,
            unit="°C",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        # Act
        response = self.service.add_measurement(expected)
        # assert
        self.assertEqual(response, expected)

    def test_should_raise_error_when_outside_temperature_unit_is_invalid(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="temperature",
            location="outside",
            value=22.5,
            unit="hPa",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(str(context.exception), "Temperature unit must be °C.")

    
