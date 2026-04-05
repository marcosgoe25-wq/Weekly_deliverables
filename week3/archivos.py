import csv

def guardar_csv(inventario, ruta, incluir_header=True):
    """
    """
    if not inventario:
        print("Error: Inventory empty, cannot save.")
        return False
    try:
        with open(ruta, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if incluir_header:
                writer.writerow(['name', 'price', 'quantity'])
            for p in inventario:
                writer.writerow([p['name'], p['price'], p['quantity']])
        print(f"Inventory saved to: {ruta}")
        return True
    except PermissionError:
        print(f"Error: No permission to write to {ruta}")
        return False
    except Exception as e:
        print(f"Save error: {e}")
        return False

def cargar_csv(ruta):
    """
    """
    productos = []
    errores = 0
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            rows = list(reader)
            if not rows or rows[0] != ['nombre', 'precio', 'cantidad']:
                print("Error: Header inválido.")
                return [], 1
            for row_num, row in enumerate(rows[1:], 2):
                if len(row) != 3:
                    errores += 1
                    continue
                try:
                    nombre = row[0]
                    precio = float(row[1])
                    cantidad = int(row[2])
                    if precio <= 0 or cantidad <= 0:
                        errores += 1
                        continue
                    productos.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
                except ValueError:
                    errores += 1
        print(f"Resumen: {len(productos)} productos válidos, {errores} filas inválidas omitidas.")
        return productos, errores
    except FileNotFoundError:
        print(f"Error: Archivo {ruta} no encontrado.")
        return [], 1
    except UnicodeDecodeError:
        print(f"Error: Problema de codificación en {ruta}.")
        return [], 1
    except Exception as e:
        print(f"Error al cargar: {e}")
        return [], 1

