import csv
import sys
import copy

def read_csv(file_path):
    data = {}
    with open(file_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data[list(row.values())[0]] = row.copy()
    return data

def get_product_sales(products, sales):
    sales_report = copy.deepcopy(products)
    for sale in sales.values():
        price_of_sale = float(products[sale["product_id"]]["price"]) * int(sale["quantity"])
        sales_report[sale["product_id"]].setdefault("total_revenue", 0)
        sales_report[sale["product_id"]]["total_revenue"] += price_of_sale  

        sales_report[sale["product_id"]].setdefault("quantity_sold", 0)
        sales_report[sale["product_id"]]["quantity_sold"] +=  int(sale["quantity"])

    return sales_report

def sorted_by_sales(sale_data):
    sorted_data = sorted(sale_data.items(), key=lambda x: x[1]["total_revenue"], reverse=True)
    return sorted_data

def get_low_stock(stock_data):
    low_stock = {}
    for product_id, stock in stock_data.items():
        if int(stock["stock"]) <= 3:
            low_stock[product_id] = stock
    return low_stock

def main():
    if sys.argv[1] != "products.csv" or sys.argv[2] != "sales.csv":
        raise Exception("Correct arguments: products.csv sales.csv")
    products = read_csv(sys.argv[1])
    sales = read_csv(sys.argv[2])

    sales_report = get_product_sales(products, sales)

    sorted_sales = sorted_by_sales(sales_report)

    low_stock = get_low_stock(products)

    # for product_id, product in sorted_sales:
        # print(product_id, product["name"], product["total_revenue"])

    for product_id, product in low_stock.items():
        print(product_id, product["name"], product["stock"])

main()