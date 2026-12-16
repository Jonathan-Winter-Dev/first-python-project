products = [
    ("Keyboard", 25.99),
    ("Mouse", 12.50),
    ("Monitor", 149.99),
    ("Laptop", 799.99),
    ("USB Cable", 4.99),
    ("Webcam", 39.99),
    ("Headphones", 59.99),
    ("Desk Mat", 14.99)
]

for product in products:
    print(product)

print(f"Total: {sum([price[1] for price in products])}")

long_tuple = ("apple", "orange", "egg", "potato", "salmon")

(apple, *the_rest, salmon) = long_tuple

print(the_rest)

def unpack(x):
    a,b = x
    return a,b

one, two = (1,2)

print(one, two)

stock = {
    (12, 1001): 45,
    (12, 1002): 12,
    (12, 1003): 0,
    (12, 1004): 87,
    (34, 1001): 23,
    (34, 1002): 0,
    (34, 1003): 56,
    (34, 1004): 9,
    (56, 1001): 102,
    (56, 1002): 34,
    (56, 1003): 17,
    (56, 1004): 0
}

def find_wh_stock(wh_id):
    count = 0
    for key, qty in stock.items():
        if key[0] == wh_id:
            count += qty
    return count

print(find_wh_stock(12))

def get_product_qty(prod_id, stock):
    return sum(
        qty for (_, product_id), qty in stock.items()
        if prod_id == product_id
    )

def get_products_stock(stock):
    products = {}
    for key, qty in stock.items():
        products[key[1]] = products.get(key[1], 0) + qty
    return products

def get_highest_product_stock(stock):
    products = get_products_stock(stock)
    return max(products.items(), key=lambda item: item[1])


print(get_product_qty(1002, stock))

print(get_products_stock(stock))

print(get_highest_product_stock(stock))