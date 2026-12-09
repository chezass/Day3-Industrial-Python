import requests


def fetch_users(url: str) -> list[dict]:
    """Учебный HTTP-парсер (мокается в тестах)."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
