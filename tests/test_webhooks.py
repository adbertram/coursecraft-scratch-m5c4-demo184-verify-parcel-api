from parcel.webhooks import sign


def test_sign_returns_sha256_hex_digest():
    signature = sign(b'{"shipment_id": "PCL-1001", "status": "delivered"}')
    assert len(signature) == 64
