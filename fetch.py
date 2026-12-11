import requests
import csv

api_url = "https://fakestoreapi.com/products"

def get_products():
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    return response.json()

def create_products(data):
    products = {}

    for product in data:
        products.update({str(product["id"]): {"title": product["title"], "description": product["description"], "price": product["price"]}})

    return products

def write_csv(data, file_name):
    with open(file_name, "w", newline="") as csvfile:
        fieldnames = ["product_id",  *next(iter(data.values())).keys()]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for id, product in data.items():
            writer.writerow({
                "product_id": id,
                **product
            })

def read_csv(file_path):
    data = {}
    with open(file_path) as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data[row["product_id"]] = row["price"]
    return data

def find_id_match(list_one, list_two):
    matches = {}
    for key, item in list_one.items():
        if key in list_two:
            matches[key] = item
    return matches

def find_price_diffs(list_one, list_two):
    matches = {}
    for key, item in list_one.items():
        if key in list_two and float(list_one[key]["price"]) != float(list_two[key]):
            matches[key] = item.copy()
            matches[key]["new_price"] = list_two[key]
    return matches

def main():
    data = get_products()

    product_list = create_products(data)

    write_csv(product_list, "./output.csv")

    data = read_csv("./comparison.csv")

    # matches = find_id_match(product_list, data)

    matches = find_price_diffs(product_list, data)

    write_csv(matches, "./comparison-result.csv")

main()

# make api call
# handle bad calls
# parse in to products class
# write to csv
# read a different csv
# compare the two and find differences