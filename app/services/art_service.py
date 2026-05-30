# app/services/art_service.py
import requests

ART_API_URL = "https://api.artic.edu/api/v1/artworks"


def validate_artwork(external_id: int) -> dict | None:
    try:
        response = requests.get(f"{ART_API_URL}/{external_id}", timeout=5)
        if response.status_code == 200:
            return response.json().get("data")
        return None
    except requests.RequestException:
        return None
