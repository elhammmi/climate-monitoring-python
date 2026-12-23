from unittest import TestCase
from pydantic import ValidationError
from backend.models.measurement import Measurement
from backend.repositories.measurement_repository import MeasurementRepository
from backend.services.measurement_service import MeasurementService


class InsideHumidityServiceTest(TestCase):
    def setUp(self) -> None:
        self.repository = MeasurementRepository()
        self.service = MeasurementService(self.repository)

    def test_should_return_201_when_measurement_is_valid(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="humidity",
            location="inside",
            value=10,
            unit="%",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        # Act
        response = self.service.add_measurement(expected)
        # assert
        self.assertEqual(response, expected)

    def test_should_raise_error_when_measurement_is_invalid(self):
        # Act and assert
        with self.assertRaises(ValidationError):
            Measurement(
                deviceId="test-device",
                type="humidity",
                location="inside",
                value=10,
                unit="%",
                timestamp="",
            )

    def test_should_raise_error_when_humidity_location_is_invalid(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="humidity",
            location="outside",
            value=22.5,
            unit="%",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(str(context.exception), "Humidity location must be inside.")

    def test_should_raise_error_when_humidity_unit_is_invalid(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="humidity",
            location="inside",
            value=22.5,
            unit="hPa",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(str(context.exception), "Humidity unit must be %.")

    def test_should_raise_error_when_humidity_is_above_100(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="humidity",
            location="inside",
            value=105,
            unit="%",
            timestamp="2026-12-17T18:00:04+01:00",
        )

        # Act and Assert
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)

        self.assertEqual(str(context.exception), "Humidity must be between 0 and 100.")

    def test_should_raise_error_when_humidity_is_negative(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="humidity",
            location="inside",
            value=-10,
            unit="%",
            timestamp="2026-12-17T18:00:04+01:00",
        )

        # Act and Assert
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)

        self.assertEqual(str(context.exception), "Humidity must be between 0 and 100.")
