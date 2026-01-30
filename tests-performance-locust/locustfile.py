"""Locusti skript, mis simuleerib 20–50 kasutajad backend API-le."""

from locust import HttpUser, between, task
from unittest.mock import patch
import requests

# Import URLs from backend.main to ensure correct patching target
from backend.main import JSONPLACEHOLDER_URL, RICK_MORTY_URL


class KoondApiUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        # Mock external API calls for stable performance testing
        self.mock_get_patcher = patch('backend.main.requests.get')
        self.mock_get = self.mock_get_patcher.start()

        def mocked_requests_get(url, *args, **kwargs):
            if url == JSONPLACEHOLDER_URL:
                mock_response = requests.Response()
                mock_response.status_code = 200
                mock_response._content = b'{"id": 1, "title": "Mocked Post", "body": "This is a mocked post."}'
                return mock_response
            elif url == RICK_MORTY_URL:
                mock_response = requests.Response()
                mock_response.status_code = 200
                mock_response._content = b'{"id": 1, "name": "Mocked Rick", "status": "Alive"}'
                return mock_response
            else:
                # Fallback for un-mocked requests if any
                return requests.get(url, *args, **kwargs)

        self.mock_get.side_effect = mocked_requests_get

    def on_stop(self):
        # Clean up the patch after the test
        self.mock_get_patcher.stop()

    @task(3)
    def lae_koond(self) -> None:
        vastus = self.client.get("/api/koond")
        vastus.raise_for_status()

    @task(1)
    def tervise_kontroll(self) -> None:
        self.client.get("/status")


# Käivitussoovitused:
# locust -f tests-performance-locust/locustfile.py --headless -u 20 -r 2 --run-time 3m --host http://localhost:8000 --csv docs/results/locust/koormus

