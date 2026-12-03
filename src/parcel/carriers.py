import os
import urllib.request


def book_pickup(shipment_id: str, timeout: float = 5.0) -> str:
    """Book a carrier pickup through the carrier's sandbox API and return its confirmation."""
    url = os.environ.get("CARRIER_SANDBOX_URL", "https://carrier-sandbox.invalid")
    with urllib.request.urlopen(f"{url}/pickups/{shipment_id}", timeout=timeout) as response:
        return response.read().decode()
