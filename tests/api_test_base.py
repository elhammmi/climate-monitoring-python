from unittest import TestCase
from fastapi.testclient import TestClient
from backend.main import create_app


class ApiTestBase(TestCase):
    def setUp(self) -> None:
        app = create_app()
        self.client = self.enterContext(TestClient(app))
