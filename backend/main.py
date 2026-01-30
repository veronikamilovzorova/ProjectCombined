"""FastAPI rakendus avalike API-de koondamiseks ja testimiseks."""
import os
from datetime import datetime, timezone
import logging
from typing import Any, Dict

import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

RAKENDUSE_NIMI = "Kvaliteedijälg API"
JSONPLACEHOLDER_URL = "https://jsonplaceholder.typicode.com/posts/1"
RICK_MORTY_URL = "https://rickandmortyapi.com/api/character/1"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kvaliteedijalg.backend")

rakendus = FastAPI(title=RAKENDUSE_NIMI, version="0.1.0")

rakendus.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- External API Mocking Setup ---
MOCK_EXTERNAL_APIS = os.getenv("MOCK_EXTERNAL_APIS", "false").lower() == "true"

class MockRequestsResponse:
    """A simple mock to simulate requests.Response behavior."""
    def __init__(self, json_data: Dict[str, Any], status_code: int = 200):
        self._json_data = json_data
        self.status_code = status_code
        self._content = str(json_data).encode('utf-8') # Needed for raise_for_status to potentially use it

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise requests.exceptions.HTTPError(f"Mocked HTTP {self.status_code}")

    def json(self) -> Dict[str, Any]:
        return self._json_data

def _mocked_requests_get(url: str, *args: Any, **kwargs: Any) -> MockRequestsResponse:
    """Returns a mocked response for known external API URLs."""
    if url == JSONPLACEHOLDER_URL:
        return MockRequestsResponse(
            {"userId": 1, "id": 1, "title": "Mocked Post Title", "body": "Mocked post body content."},
            status_code=200
        )
    elif url == RICK_MORTY_URL:
        return MockRequestsResponse(
            {"id": 1, "name": "Mocked Rick", "status": "Alive", "species": "Human"},
            status_code=200
        )
    # If an unexpected URL is requested, raise an error or return a default mock
    logger.warning(f"Unexpected external API call during mocking: {url}")
    return MockRequestsResponse({"detail": "Not Found"}, status_code=404)

# --- End External API Mocking Setup ---


def hanki_andmed(url: str) -> Dict[str, Any]:
    """Pärib välise API ja tagastab JSON andmed tõrke korral HTTP veana."""
    try:
        logger.info("Pärin välise API", extra={"siht": url})
        if MOCK_EXTERNAL_APIS:
            vastus = _mocked_requests_get(url)
        else:
            vastus = requests.get(url, timeout=5)
        vastus.raise_for_status()
        return vastus.json()
    except requests.RequestException as viga:
        logger.error("Välise API tõrge", exc_info=viga, extra={"siht": url})
        raise HTTPException(
            status_code=502,
            detail={
                "sonum": "Välise teenuse tõrge",
                "siht": url,
                "pohjus": str(viga),
            },
        ) from viga


@rakendus.get("/status")
def tervise_kontroll() -> Dict[str, str]:
    """Lihtne töökindluse kontroll, mida saab monitoringus pingida."""
    return {"olek": "aktiivne", "allikas": RAKENDUSE_NIMI}


@rakendus.get("/api/koond")
def koonda_andmed() -> Dict[str, Any]:
    """Kombineerib JSONPlaceholderi ja Rick & Morty andmed testitavasse struktuuri."""
    postitus = hanki_andmed(JSONPLACEHOLDER_URL)
    tegelane = hanki_andmed(RICK_MORTY_URL)

    logger.info(
        "Koondan API vastuseid",
        extra={"allikad": [JSONPLACEHOLDER_URL, RICK_MORTY_URL]},
    )

    koond = {
        "postitus": {
            "id": postitus.get("id"),
            "pealkiri": postitus.get("title"),
            "katkend": postitus.get("body", "")[:80],
        },
        "tegelane": {
            "id": tegelane.get("id"),
            "nimi": tegelane.get("name"),
            "staatuse": tegelane.get("status"),
        },
        "allikad": [JSONPLACEHOLDER_URL, RICK_MORTY_URL],
        "paastikuAeg": datetime.now(timezone.utc).isoformat(),
    }

    return koond
