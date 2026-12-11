import csv
import sys

def read_csv(file_path):
    data = []
    with open(file_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data



    
def main():
    if sys.argv[1] != "products.csv" or sys.argv[2] != "sales.csv":
        raise Exception("Correct arguments: products.csv sales.csv")
    products = read_csv(sys.argv[1])
    sales = read_csv(sys.argv[2])



    print(sales)

main()