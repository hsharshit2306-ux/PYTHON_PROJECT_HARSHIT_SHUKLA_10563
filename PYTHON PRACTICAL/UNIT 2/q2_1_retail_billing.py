# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 2
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime
import billing_utils as bu

PROMO_CATEGORIES = {"Snacks", "Beverages"}

inventory = {
    "P101": {"name": "Rice 5kg",     "price": 450.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Cooking Oil",  "price": 180.0, "stock": 15, "category": "Grocery"},
    "P103": {"name": "Chips",        "price": 30.0,  "stock": 100, "category": "Snacks"},
    "P104": {"name": "Cola 1L",      "price": 60.0,  "stock": 50, "category": "Beverages"},
    "P105": {"name": "Headphones",   "price": 999.0, "stock": 8,  "category": "Electronics"},
    "P106": {"name": "Notebook",     "price": 45.0,  "stock": 60, "category": "Stationery"},
}


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<14}{'Price':>8}{'Stock':>7}  Category")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<14}{d['price']:>8.2f}{d['stock']:>7}  {d['category']}")


def build_cart():
    cart = []  # list of (code, qty)
    while True:
        code = input("\nEnter product code (or 'done'): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("  Unknown product code.")
            continue
        try:
            qty = int(input("  Quantity: "))
        except ValueError:
            print("  Quantity must be a number.")
            continue
        if qty <= 0 or qty > inventory[code]["stock"]:
            print(f"  Invalid quantity (stock available: {inventory[code]['stock']}).")
            continue
        inventory[code]["stock"] -= qty
        cart.append((code, qty))
        print(f"  Added {qty} x {inventory[code]['name']}")
    return cart


def print_invoice(cart):
    if not cart:
        print("Cart is empty.")
        return
    print("\n" + "=" * 58)
    print(f"{'INVOICE':^58}")
    print(f"Date/Time: {bu.timestamp()}")
    print("=" * 58)
    print(f"{'Item':<16}{'Qty':>4}{'Price':>10}{'Total':>12}")
    subtotal, promo_discount = 0.0, 0.0
    purchased_categories = set()
    for code, qty in cart:
        item = inventory[code]
        line = item["price"] * qty
        subtotal += line
        purchased_categories.add(item["category"])
        if item["category"] in PROMO_CATEGORIES:
            promo_discount += bu.promo_extra_discount(line)
        print(f"{item['name']:<16}{qty:>4}{item['price']:>10.2f}{line:>12.2f}")

    rate = bu.tiered_discount_rate(subtotal)
    tier_discount = round(subtotal * rate, 2)
    taxable = subtotal - tier_discount - promo_discount
    gst = bu.calculate_gst(taxable)
    grand = bu.round_off(taxable + gst)

    print("-" * 58)
    print(f"{'Subtotal':<42}{subtotal:>16.2f}")
    print(f"{f'Tier discount ({rate:.0%})':<42}{-tier_discount:>16.2f}")
    print(f"{'Promo discount (5%)':<42}{-promo_discount:>16.2f}")
    print(f"{'GST (18%)':<42}{gst:>16.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<42}{grand:>16}")
    print("=" * 58)

    # Set operations
    print("Unique categories purchased :", sorted(purchased_categories))
    print("Promotional categories bought:", sorted(purchased_categories & PROMO_CATEGORIES))
    print("Promotional NOT bought       :", sorted(PROMO_CATEGORIES - purchased_categories))
    print("Math demo: sqrt(grand total) =", round(math.sqrt(grand), 2))


def main():
    print("Welcome to the Retail Store!", datetime.now().strftime("%A"))
    show_inventory()
    cart = build_cart()
    print_invoice(cart)


if __name__ == "__main__":
    main()