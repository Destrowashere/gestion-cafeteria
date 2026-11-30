productos = []

# Registrar un nuevo producto
def registrar_producto(nombre, precio, categoria):
    producto = {
        "nombre": nombre,
        "precio": precio,
        "categoria": categoria
    }
    productos.append(producto)
    print("Producto registrado correctamente.")
      
# Mostrar todos los productos
def listar_productos():
    if not productos:
        print("No hay productos registrados.")
        return
    print("\n--- LISTA DE PRODUCTOS ---")
    for producto in productos:
        print(f"Nombre: {producto['nombre']}")
        print(f"Precio: ${producto['precio']}")
        print(f"Categoría: {producto['categoria']}")
        print("-------------------------")   