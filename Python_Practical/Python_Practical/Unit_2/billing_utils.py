"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 2 - Python Collections, Modules & Functions
Module: billing_utils.py (Helper module for Q2.1)
"""

import math


def calculate_discount(subtotal: float) -> float:
    if subtotal >= 5000:
        return round(subtotal * 0.15, 2)
    elif subtotal >= 2000:
        return round(subtotal * 0.10, 2)
    elif subtotal >= 1000:
        return round(subtotal * 0.05, 2)
    return 0.0


def calculate_gst(amount_after_discount: float, rate: float = 0.18) -> float:
    return round(amount_after_discount * rate, 2)


def compute_final_total(subtotal: float) -> dict:
    discount = calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = calculate_gst(taxable)
    grand_total = math.ceil(taxable + gst)
    return {
        "subtotal": round(subtotal, 2),
        "discount": discount,
        "taxable": round(taxable, 2),
        "gst": gst,
        "grand_total": grand_total,
    }
