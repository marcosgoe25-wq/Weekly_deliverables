inventario = []

# FUNCTION 1: Add new product 
def agregar_producto():
    print("\n--- Adding new product ---")
    
    # Ask for name (no special validation, just text)
    nombre = input("Enter product name: ")
    if nombre == "": 
        print("Error: Name cannot be empty.")
        return  
    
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
    
    # Create product dict 
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    
    # Add to inventory list
    inventario.append(producto)
    print(f"Product '{nombre}' added successfully!")

# FUNCTION 2: Show all products
def mostrar_inventario():
    print("\n--- Current Inventory ---")
    if len(inventario) == 0:
        print("Inventory is empty. Add products first.")
        return
    
    # For loop to iterate each product in the list
    for producto in inventario:
        print(f"Product: {producto['nombre']} | Price: {producto['precio']} | Quantity: {producto['cantidad']}")

# FUNCTION 3: Calculate statistics
def calcular_estadisticas():
    print("\n--- Inventory Statistics ---")
    
    if len(inventario) == 0:
        print("No products to calculate statistics.")
        return
    
    # Total number of products 
    total_productos = len(inventario)
    
    # Total value: for loop to sum price * quantity each 
    valor_total = 0
    for producto in inventario:
        subtotal = producto['precio'] * producto['cantidad']
        valor_total = valor_total + subtotal  
    
    # Show results
    print(f"Total registered products: {total_productos}")
    print(f"Total inventory value: {valor_total}")

# STEP 2: MAIN MENU with while loop 
while True:
    print("=== INVENTORY MENU ===")
    print("1. Add product")
    print("2. Show inventory")
    print("3. Calculate statistics")
    print("4. Exit")
    
    # Get option with validation
    opcion_valida = False
    while not opcion_valida:
        opcion = input("Choose an option (1-4): ")
        if opcion == '1':
            agregar_producto()
            opcion_valida = True
        elif opcion == '2':
            mostrar_inventario()
            opcion_valida = True
        elif opcion == '3':
            calcular_estadisticas()
            opcion_valida = True
        elif opcion == '4':
            print("Thank you for using the inventory system! Goodbye.")
            opcion_valida = True
            break  # Exit menu while
        else:
            print("Error: Invalid option. Try again (1-4).")
    
    if opcion == '4':
        break 
