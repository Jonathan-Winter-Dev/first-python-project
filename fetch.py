import requests

api_url = "https://fakestoreapi.com/products"

def get_products():
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    return response.json()

def create_products(data):
    products = []

    for product in data:
        products.append(Product(product["id"], product["title"], product["description"], product["price"]))

    return products

class Product:
    def __init__(self, product_id, title, description, price):
        self.product_id = product_id
        self.title = title
        self.description = description
        self.price = price

data = get_products()

product_list = create_products(data)

print(vars(product_list[0]))


# make api call
# handle bad calls
# parse in to products class
# write to csv