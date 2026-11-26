items = ["Shoes", "Clothes", "Smartphone", "Smart Watch", "Bluetooth Speaker"]
prices = []

for item in items:
    price = float(input(f"Enter price for {item}: "))
    prices.append(price)

total = sum(prices)

print("\n--- Purchase Summary ---")
for item, price in zip(items, prices):
    print(f"{item}: Rs. {price}")
print("Total Purchase Amount: Rs.", total)
