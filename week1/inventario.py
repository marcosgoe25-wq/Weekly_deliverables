# Program: Product Inventory Registration
# Input data

# Request product name
nombre = input("Enter product name: ")

# Validate price
while True:
    try:
        precio = float(input("Enter product price: "))
        if precio < 0:
            print("Error: Price cannot be negative.")
            continue
        break
    except ValueError:
        print("Error: Enter valid number for price.")

# Validate quantity
while True:
    try:
        cantidad = int(input("Enter product quantity: "))
        if cantidad < 0:
            print("Error: Quantity cannot be negative.")
            continue
        break
    except ValueError:
        print("Error: Enter valid integer for quantity.")

# Calculate total cost
costo_total = precio * cantidad

# Show results in console
print("--- Product Summary ---")
print(f"Product: {nombre} | Price: {precio} | Quantity: {cantidad} | Total: {costo_total}")
