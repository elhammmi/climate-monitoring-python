from tests.api_test_base import ApiTestBase
from backend.models.measurement import Measurement
from datetime import datetime, UTC


class AddOutsideTemperatureTest(ApiTestBase):
    endpoint = "/api/temperature/outside"

    def test_should_return_201_when_measurement_is_valid(self):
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
        response = self.client.post(
            self.endpoint, json=expected.model_dump(mode="json")
        )

        # Assert
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), expected.model_dump(mode="json"))

    def test_should_return_422_when_temperature_unit_is_incorrect(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="temperature",
            location="outside",
            value=22.5,
            unit="hPa",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        # Act
        response = self.client.post(
            self.endpoint, json=expected.model_dump(mode="json")
        )
        # Assert
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["detail"], "Temperature unit must be °C.")

    def test_should_return_422_when_temperature_type_is_incorrect(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="pressure",
            location="outside",
            value=22.5,
            unit="°C",
            timestamp="2026-12-17T18:00:04+01:00",
        )
        # Act
        response = self.client.post(
            self.endpoint, json=expected.model_dump(mode="json")
        )
        # Assert
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["detail"], "Invalid measurement type.")
