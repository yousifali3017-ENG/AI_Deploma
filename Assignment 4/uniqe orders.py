orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]

customers = {order["customer"] for order in orders}
cities = {order["city"] for order in orders}

products = {
    item["name"]
    for order in orders
    for item in order["items"]
}

print("Unique Customers:", customers)
print("Unique Cities:", cities)
print("Unique Products:", products)

print("Number of Customers:", len(customers))
print("Number of Cities:", len(cities))
print("Number of Products:", len(products))

order_summary = [
    (order["id"], order["customer"], order["city"])
    for order in orders
]

for order_id, customer, city in order_summary:
    print(order_id, "-", customer, "-", city)

order_prices = {}

for order in orders:
    total = 0

    for item in order["items"]:
        total += item["quantity"] * item["price"]

    order_prices[order["id"]] = total

total_revenue = sum(order_prices.values())

print("Order Prices:", order_prices)
print("Total Revenue:", total_revenue, "EGP")

customer_spending = {}

for order in orders:
    customer = order["customer"]

    customer_spending[customer] = (
        customer_spending.get(customer, 0)
        + order_prices[order["id"]]
    )

for customer, spending in customer_spending.items():
    print(customer, ":", spending, "EGP")

expensive_orders = [
    order_id
    for order_id, total in order_prices.items()
    if total > 1000
]

cairo_orders = [
    order["id"]
    for order in orders
    if order["city"] == "Cairo"
]

high_spending_customers = {
    customer: spending
    for customer, spending in customer_spending.items()
    if spending > 1000
}

print("Expensive Orders:", expensive_orders)
print("Cairo Orders:", cairo_orders)
print("High Spending Customers:", high_spending_customers)

sorted_customers = sorted(
    customer_spending.items(),
    key=lambda x: x[1],
    reverse=True
)

print("========== CUSTOMER RANKING ==========")
print("Rank Customer Total Spending")
print("--------------------------------------")



for rank, (customer, spending) in enumerate(sorted_customers, start=1):
    print(rank, customer, spending, "EGP")