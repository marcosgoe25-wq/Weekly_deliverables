def add_product(inventory, name, price, quantity):
    """
    """
    if price <= 0 or quantity <= 0:
        print("Error: Price and quantity must be positive.")
        return False
    product = {"name": name, "price": price, "quantity": quantity}
    inventory.append(product)
    print(f"Product '{name}' added.")
    return True

def show_inventory(inventory):
    """
    """
    print("\n--- Inventory ---")
    if not inventory:
        print("Inventory empty.")
        return
    for p in inventory:
        print(f"Product: {p['name']} | Price: {p['price']} | Quantity: {p['quantity']}")

def search_product(inventory, name):
    """
    """
    for p in inventory:
        if p['name'].lower() == name.lower():
            return p
    print(f"Product '{name}' not found.")
    return None

def update_product(inventory, name, new_price=None, new_quantity=None):
    """
    """
    p = search_product(inventory, name)
    if not p:
        return False
    if new_price is not None and new_price > 0:
        p['price'] = new_price
    if new_quantity is not None and new_quantity > 0:
        p['quantity'] = new_quantity
    print(f"Product '{name}' updated.")
    return True

def delete_product(inventory, name):
    """
    """
    for i, p in enumerate(inventory):
        if p['name'].lower() == name.lower():
            deleted = inventory.pop(i)
            print(f"Product '{deleted['name']}' deleted.")
            return True
    print(f"Product '{name}' not found.")
    return False

def calculate_statistics(inventory):
    """
    """
    if not inventory:
        return {}
    total_units = 0
    total_value = 0
    most_expensive = {'name': '', 'price': 0}
    highest_stock = {'name': '', 'quantity': 0}
    for p in inventory:
        total_units += p['quantity']
        subtotal = p['price'] * p['quantity']
        total_value += subtotal
        if p['price'] > most_expensive['price']:
            most_expensive = {'name': p['name'], 'price': p['price']}
        if p['quantity'] > highest_stock['quantity']:
            highest_stock = {'name': p['name'], 'quantity': p['quantity']}
    return {
        'total_units': total_units,
        'total_value': total_value,
        'most_expensive_product': most_expensive,
        'highest_stock_product': highest_stock
    }
