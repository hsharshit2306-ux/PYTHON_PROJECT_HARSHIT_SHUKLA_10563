# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 2
# Question: 2.1 - helper module (billing_utils.py)

import math
from datetime import datetime

GST_RATE = 0.18


def tiered_discount_rate(subtotal):
    """Tiered discount: >=5000 -> 15%, >=2000 -> 10%, >=1000 -> 5%, else 0."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def promo_extra_discount(item_total):
    """Extra 5% off on promotional category items."""
    return round(item_total * 0.05, 2)


def calculate_gst(amount, rate=GST_RATE):
    return round(amount * rate, 2)


def round_off(amount):
    """Round up to the next rupee using math.ceil."""
    return math.ceil(amount)


def timestamp():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")