SHIPMENTS = {
    "PCL-1001": "in transit",
    "PCL-1002": "delivered",
}


def shipment_status(shipment_id: str) -> str:
    """Return the current status of a shipment."""
    return SHIPMENTS.get(shipment_id, "unknown")
