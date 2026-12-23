from tests.api_test_base import ApiTestBase
from backend.models.measurement import Measurement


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

    def test_should_return_422_when_location_is_invalid(self):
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
        response = self.client.post(
            self.endpoint, json=expected.model_dump(mode="json")
        )
        # Assert
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["detail"], "Invalid measurement location.")

    def test_should_return_422_when_type_is_invalid(self):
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

    def test_should_return_422_when_measurement_is_invalid(self):
        # Arrange
        payload = {
            "deviceId": "test-device",
            "type": "temperature",
            "location": "outside",
            "value": 22.5,
            "unit": "",
            "timestamp": "2026-12-17T18:00:04+01:00",
        }

        # Act
        response = self.client.post(self.endpoint, json=payload)
        # Assert
        self.assertEqual(response.status_code, 422)

    def test_should_return_404_when_no_measurement_exists(self):
        # Act
        response = self.client.get(f"{self.endpoint}/latest")

        # Assert
        self.assertEqual(response.status_code, 404)

    def test_should_return_200_when_measurement_exists(self):
        # Arrange
        expected = Measurement(
            deviceId="test-device",
            type="temperature",
            location="outside",
            value=22.5,
            unit="°C",
            timestamp="2026-12-17T18:00:04+01:00",
        )

        post_response = self.client.post(self.endpoint, json=expected.model_dump(mode="json"))

        self.assertEqual(post_response.status_code, 201)

        # Act
        response = self.client.get(f"{self.endpoint}/latest")

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), expected.model_dump(mode="json"))

    