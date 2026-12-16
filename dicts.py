products = {
    1001: {"name": "Keyboard", "category": "Electronics", "price": 25.99, "stock": 45},
    1002: {"name": "Mouse", "category": "Electronics", "price": 12.50, "stock": 12},
    1003: {"name": "Monitor", "category": "Electronics", "price": 149.99, "stock": 0},
    1004: {"name": "Laptop", "category": "Electronics", "price": 799.99, "stock": 8},
    1005: {"name": "Desk Mat", "category": "Accessories", "price": 14.99, "stock": 32},
    1006: {"name": "Webcam", "category": "Electronics", "price": 39.99, "stock": 6},
    1007: {"name": "Notebook", "category": "Stationery", "price": 4.99, "stock": 120},
    1008: {"name": "Office Chair", "category": "Furniture", "price": 189.99, "stock": 4},
    1009: {"name": "USB Cable", "category": "Accessories", "price": 6.99, "stock": 0},
    1010: {"name": "Standing Desk", "category": "Furniture", "price": 349.99, "stock": 3}
}

# def below_ten(products):
#     under_ten = {}
#     for key, product in products.items():
#         if product["stock"] < 10:
#             under_ten[key] = product

#     return under_ten

def below_ten(products):
    return {
        key: value for key, value in products.items() if value["stock"] < 10
    }

def get_category(products, category):
    return{
        key: value for key, value in products.items() if value["category"] == category
    }

def percent_increase(products, percent):
    return {
        key: value["price"] * percent for key, value in products.items()
    }

print(percent_increase(products, 0.95))

# print(products)