"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.1 - Modular Retail Inventory & Billing System
"""

import datetime
import math
import billing_utils


def display_inventory(inventory: dict) -> None:
    print("\n--- Store Inventory ---")
    print(f"{'Code':<8} {'Name':<20} {'Category':<14} {'Price':>8} {'Stock':>6}")
    print("-" * 60)
    for code, item in inventory.items():
        print(f"{code:<8} {item['name']:<20} {item['category']:<14} {item['price']:>8.2f} {item['stock']:>6}")


def main():
    inventory = {
        "P101": {"name": "Wireless Mouse", "category": "Electronics", "price": 650.0, "stock": 20},
        "P102": {"name": "Mechanical Keyboard", "category": "Electronics", "price": 2400.0, "stock": 10},
        "P103": {"name": "Notebook Pack", "category": "Stationery", "price": 220.0, "stock": 50},
        "P104": {"name": "Coffee Mug", "category": "Home", "price": 350.0, "stock": 30},
        "P105": {"name": "USB-C Hub", "category": "Electronics", "price": 1200.0, "stock": 15},
    }
    promo_categories = {"Electronics", "Accessories"}
    cart = []

    while True:
        display_inventory(inventory)
        code = input("\nEnter product code to add to cart (or 'DONE' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Invalid product code!")
            continue
        try:
            qty = int(input(f"Enter quantity for {inventory[code]['name']}: ").strip())
            if qty <= 0 or qty > inventory[code]["stock"]:
                print(f"Invalid quantity! Available stock: {inventory[code]['stock']}")
                continue
        except ValueError:
            print("Please enter a valid numeric quantity.")
            continue

        inventory[code]["stock"] -= qty
        cart.append({
            "code": code,
            "name": inventory[code]["name"],
            "category": inventory[code]["category"],
            "price": inventory[code]["price"],
            "qty": qty,
            "total": inventory[code]["price"] * qty,
        })
        print(f"Added {qty} x {inventory[code]['name']} to cart.")

    if not cart:
        print("Cart is empty. No invoice generated.")
        return

    purchased_categories = {item["category"] for item in cart}
    matched_promos = purchased_categories & promo_categories
    non_promo = purchased_categories - promo_categories

    subtotal = sum(item["total"] for item in cart)
    summary = billing_utils.compute_final_total(subtotal)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 55)
    print(f"{'RETAIL INVOICE':^55}")
    print(f"Timestamp: {now}")
    print("=" * 55)
    print(f"{'Item':<22} {'Qty':>5} {'Price':>10} {'Total':>12}")
    print("-" * 55)
    for item in cart:
        print(f"{item['name']:<22} {item['qty']:>5} {item['price']:>10.2f} {item['total']:>12.2f}")
    print("-" * 55)
    print(f"{'Subtotal':<39} {summary['subtotal']:>12.2f}")
    print(f"{'Discount':<39} -{summary['discount']:>11.2f}")
    print(f"{'Taxable Amount':<39} {summary['taxable']:>12.2f}")
    print(f"{'GST (18%)':<39} {summary['gst']:>12.2f}")
    print(f"{'Grand Total (Rounded up)':<39} {summary['grand_total']:>12.2f}")
    print("=" * 55)
    print(f"Unique Categories Purchased : {purchased_categories}")
    print(f"Matched Promo Categories    : {matched_promos if matched_promos else 'None'}")
    print(f"Non-Promo Categories        : {non_promo if non_promo else 'None'}")


if __name__ == "__main__":
    main()
