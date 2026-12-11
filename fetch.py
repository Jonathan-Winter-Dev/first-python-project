import requests
import csv

api_url = "https://fakestoreapi.com/products"

def get_products():
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    return response.json()

def create_products(data):
    products = []

    for product in data:
        products.append({"product_id": product["id"], "title": product["title"], "description": product["description"], "price": product["price"]})

    return products

def write_csv(data):
    with open("output.csv", "w", newline="") as csvfile:
        fieldnames = ["product_id", "title", "description", "price"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for product in data:
            writer.writerow(product)

def read_csv(file_path):
    data = []
    with open(file_path) as csvfile:
        reader = csv.DictReader(csvfile, )
        for row in reader:
            data.append(row)
    return data

def main():
    data = get_products()

    product_list = create_products(data)

    write_csv(product_list)

    data = read_csv("./comparison.csv")
    print(data)

main()

# make api call
# handle bad calls
# parse in to products class
# write to csv
# read a different csv
# compare the two and find differences