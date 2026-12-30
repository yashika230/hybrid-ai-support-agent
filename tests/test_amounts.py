import pytest

from support.agent import extract_amount


@pytest.mark.parametrize("message, expected", [
    ("Refund INR 200 for BL-10001", 200.0),
    ("Refund ₹500 for BL-10001", 500.0),
    ("Refund Rs. 100 for BL-10001", 100.0),
    ("Refund 250 rupees", 250.0),
    ("Refund 100.50", 100.50),
    ("Refund INR 1,500", 1500.0),
    ("Refund BL-10001", None),
    ("I received 2 damaged items. Refund BL-10001", None),
    ("Refund BL-10001 after 3 days", None),
    ("Refund me 300", 300.0)
])
def test_valid_amounts(message, expected):

    assert extract_amount(message) == expected


@pytest.mark.parametrize("message", [
    "Refund INR -100",
    "Refund INR 0",
    "Refund INR NaN",
    "Refund INR Infinity",
    "Refund INR 1e5",
    "Refund INR 100.999",
    "Refund INR 100 or 200",
    "Refund 50%",
    "Refund half the amount",
    "Refund five hundred rupees",
    "Refund INR 100 and INR 200",
    "I want a partial refund",
    "Refund INR 100 to 200"
])
def test_invalid_amounts(message):

    with pytest.raises(ValueError):
        extract_amount(message)