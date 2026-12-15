import statistics

list_test = [1,2,3,4,5]

list_test.append(6)

list_test.remove(2)

# -1 indexing for last value
print(list_test[0], list_test[-1])

list_two = [10, 20, 30, 40, 50, 60, 70]

#[2:5] same as JS .slice(2,5)
short_list_two = list_two[2:5]

#reverse has no return value, it reverses in place
short_list_two.reverse()

print(short_list_two)

products = [
    ["Keyboard", 25.99],
    ["Mouse", 12.50],
    ["Monitor", 149.99],
    ["Laptop", 799.99],
    ["USB Cable", 4.99],
    ["Webcam", 39.99],
    ["Headphones", 59.99],
    ["Desk Mat", 14.99]
]

total_price = 0
amount_of_products = 0
over_fifty = []
most_expensive = [None, 0]
cheapest_product = [None, None]

for product in products:
    total_price += product[1]
    amount_of_products += 1
    if product[1] > 50:
        over_fifty.append(product)
    if product[1] > most_expensive[1]:
        most_expensive = product
    if cheapest_product[1] == None or cheapest_product[1] > product[1]:
        cheapest_product = product
        

# print(f"Total Price: £{total_price}")
# print(f"Amount of products: {round(amount_of_products, 2)}")
# print(f"Average product price: £{round(total_price / amount_of_products, 2)}")
# for product in over_fifty:
#     print(f"Product name: {product[0]}, Price: £{product[1]}")
# print(f"Most Expensive Product: {most_expensive}")
# print(f"Cheapest Product: {cheapest_product}")

print(f"Total Product Price: {sum(map(lambda x: x[1], products))}")
print(f"Max Price: {max(products, key=lambda x: x[1])}")
print(f"Min Price: {min(products, key=lambda x: x[1])}")
print(f"Avg Product Price: {round(sum(map(lambda x: x[1], products)) / len(products), 2)}")
print(f"Total Product Count: {len(products)}")
print(f"Products over 50: {list(filter(lambda x: x[1] > 50, products))}")
print(f"List Comprehension Over 50: {[p for p in products if p[1] > 50]}")
