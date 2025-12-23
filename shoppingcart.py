def calculate_total_cost(total_cost):
    total_cost = 0

    for item in cart:
        total_cost+= item['price']*item['quantity']

    return total_cost    

cart = [
    {'name':'Orange', 'price': 50, 'quantity': 10},
    {'name': 'Apple', 'price': 20, 'quantity': 10},
    {'name': 'Banana', 'price': 10, 'quantity': 10}
]

## calling the function

total_cost = calculate_total_cost(cart)
print(total_cost)
