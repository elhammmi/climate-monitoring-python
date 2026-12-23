from unittest import TestCase
from pydantic import ValidationError
from backend.models.measurement import Measurement
from backend.repositories.measurement_repository import MeasurementRepository
from backend.services.measurement_service import MeasurementService


class InsidePressuerServiceTest(TestCase):
    def setUp(self) -> None:
        self.repository = MeasurementRepository()
        self.service = MeasurementService(self.repository)

    def test_should_return_201_when_measurement_is_valid(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="pressure",
            location="inside",
            value=10,
            unit="hPa",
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
                type="pressure",
                location="inside",
                value=10,
                unit="hPa",
                timestamp="",
            )

    def test_should_raise_error_when_pressure_location_is_invalid(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="pressure",
            location="outside",
            value=22,
            unit="hPa",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(str(context.exception), "Pressure location must be inside.")

    def test_should_raise_error_when_pressure_unit_is_invalid(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="pressure",
            location="inside",
            value=22,
            unit="%",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)
        self.assertEqual(str(context.exception), "Pressure unit must be hPa.")

    def test_should_raise_error_when_pressure_is_negative(self):
        # Arrange
        measurement = Measurement(
            deviceId="test-device",
            type="pressure",
            location="inside",
            value=-10,
            unit="hPa",
            timestamp="2026-12-17T18:00:04+01:00",
        )

        # Act and Assert
        with self.assertRaises(ValueError) as context:
            self.service.add_measurement(measurement)

        self.assertEqual(str(context.exception), "Pressure must be greater than zero.")
