# Reflection 1: I would use .get() when a field might be missing, such as an optional customer email.
# I would use brackets when the key is required and a missing key should be treated as an error.
# My rule is to use .get() for optional information and brackets for required information.

# Reflection 2: The summary dictionary reminds me of grouping sales by region with a PivotTable in Excel.
# Python can process many transactions in a repeatable script without manually updating a spreadsheet.

#Exercise 1: One customer
print("\nExercise 1")
customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1450.00,
}
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

#Exercise 2: Update and add
print("\nExercise 2")
customer["phone"] = "555-0100"
print(customer)
customer["tier"] = "platinum"
print(customer)
del customer["email"]
print(customer)

#Exercise 3: Safe lookup
print("\nExercise 3")
print(customer.get("email", "no email on file"))
try:
    print(customer["email"])
except KeyError:
    print("KeyError caught: email is not in the customer dictionary.")

#Exercise 4: Iterate
print("\nExercise 4")
for key, value in customer.items():
    print(f"{key}: {value}")

# Without .items(), a dictionary loop returns keys only, not key/value pairs.
for key in customer:
    print(key)

#Exercise 5: Lookup table
print("\nExercise 5")
tier_discounts = {"bronze": 0, "silver": 0.05, "gold": 0.10, "platinum": 0.15}
tier = customer["tier"]
discount = tier_discounts.get(tier, 0)
price = 200
final_price = price * (1 - discount)
print(f"Tier: {tier}")
print(f"Discount: {discount * 100:.0f}%")
print(f"Final price: ${final_price:.2f}")

#Exercise 6: List of dicts
print("\nExercise 6")
customers = [
    customer,
    {"name": "Bob", "tier": "gold", "ytd_spend": 850.00},
    {"name": "Cara", "tier": "silver", "ytd_spend": 420.00},
]
for person in customers:
    tier = person["tier"]
    discount_rate = tier_discounts.get(tier, 0)
    discount_amount = 300 * discount_rate
    print(f"{person['name']} | Tier: {tier} | Discount on $300: ${discount_amount:.2f}")

#Exercise 7: Nested catalog
print("\nExercise 7")
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}
for product, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {product} ({details['stock']} remaining)")

#Exercise 8: Sales by region
print("\nExercise 8")
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]
region_totals = {}
for transaction in transactions:
    region = transaction["region"]
    amount = transaction["amount"]
    region_totals[region] = region_totals.get(region, 0) + amount

for region in sorted(region_totals):
    print(f"{region}: {region_totals[region]}")