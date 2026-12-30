from functools import reduce

products = [
    ("Keyboard", 49.99, 3),
    ("Mouse", 19.99, 0),
    ("Monitor", 159.99, 2),
    ("USB Cable", 4.99, 10),
    ("Headphones", 89.99, 1),]


available_products = list(filter(lambda p: p[2] > 0, products))

product_totals = list( map(lambda p: (p[0], round(p[1] * p[2], 2)), available_products))

grand_total = reduce(lambda acc, item: acc + item[1],product_totals,0.0,)

print("1) Available products:")
for item in available_products:
    print(f"  {item}")

print("\n2) Total price per product:")
for name, total in product_totals:
    print(f"  {name}: {total}")

print(f"\n3) Grand total: {round(grand_total, 2)}")