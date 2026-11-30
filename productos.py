# ---------------------------------------------------------------
# DATOS
# ---------------------------------------------------------------
productos = []
pedidos = []
existencias = {
    "Cafe americano": 50,
    "Capuchino": 30,
    "Croissant": 20,
}


# ---------------------------------------------------------------
# HU01 y HU02: GESTIÓN DE PRODUCTOS
# ---------------------------------------------------------------
def registrar_producto(nombre, precio, categoria):
    """HU01: registra un producto con nombre, precio y categoría."""
    producto = {"nombre": nombre, "precio": precio, "categoria": categoria}
    productos.append(producto)
    print(f"Producto registrado: {nombre}")
    return producto


def consultar_productos():
    """HU02: muestra el catálogo de productos registrados."""
    if not productos:
        print("No hay productos registrados.")
        return
    print("\n--- Catálogo de productos ---")
    for p in productos:
        print(f"{p['nombre']} | ${p['precio']} | {p['categoria']}")


# ---------------------------------------------------------------
# HU03: GESTIÓN DE PEDIDOS
# ---------------------------------------------------------------
def registrar_pedido(cliente, producto, cantidad):
    """HU03: registra un pedido y lo guarda en la lista."""
    pedido = {
        "id": len(pedidos) + 1,
        "cliente": cliente,
        "producto": producto,
        "cantidad": cantidad,
    }
    pedidos.append(pedido)
    print(f"Pedido #{pedido['id']} registrado para {cliente}")
    return pedido


def consultar_pedidos():
    """HU03: muestra los pedidos registrados."""
    if not pedidos:
        print("No hay pedidos registrados.")
        return
    print("\n--- Pedidos ---")
    for p in pedidos:
        print(f"#{p['id']} | {p['cliente']} | {p['producto']} x{p['cantidad']}")


# ---------------------------------------------------------------
# HU04 y HU05: CONTROL DE INVENTARIO
# ---------------------------------------------------------------
def consultar_inventario():
    """HU04: muestra las existencias de cada producto."""
    if not existencias:
        print("El inventario está vacío.")
        return
    print("\n--- Inventario ---")
    for producto, cantidad in existencias.items():
        print(f"{producto}: {cantidad} unidades")


def actualizar_inventario(producto, cantidad):
    """HU05: suma (entrada) o resta (salida) existencias.
    Cantidad positiva = entrada, cantidad negativa = salida."""
    actual = existencias.get(producto, 0)
    nuevo = actual + cantidad
    if nuevo < 0:
        print(f"No hay suficientes existencias de {producto} (disponibles: {actual}).")
        return False
    existencias[producto] = nuevo
    print(f"{producto} actualizado: {actual} -> {nuevo}")
    return True

def leer_numero(mensaje, tipo=float):
    while True:
        try:
            return tipo(input(mensaje))
        except ValueError:
            print("Valor no válido, intenta de nuevo.")


def menu():
    while True:
        print("\n===== GESTIÓN CAFETERÍA =====")
        print("1. Registrar producto")
        print("2. Consultar productos")
        print("3. Registrar pedido")
        print("4. Consultar pedidos")
        print("5. Consultar inventario")
        print("6. Actualizar inventario")
        print("0. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            precio = leer_numero("Precio: ")
            categoria = input("Categoría: ")
            registrar_producto(nombre, precio, categoria)
        elif opcion == "2":
            consultar_productos()
        elif opcion == "3":
            cliente = input("Cliente: ")
            producto = input("Producto: ")
            cantidad = leer_numero("Cantidad: ", int)
            registrar_pedido(cliente, producto, cantidad)
        elif opcion == "4":
            consultar_pedidos()
        elif opcion == "5":
            consultar_inventario()
        elif opcion == "6":
            producto = input("Producto: ")
            cantidad = leer_numero("Cantidad (positiva entrada, negativa salida): ", int)
            actualizar_inventario(producto, cantidad)
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()
