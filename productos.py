productos = []

def registrar_producto(nombre, precio, categoria):
    productos.append({"nombre": nombre, "precio": precio, "categoria": categoria})


def consultar_productos():
    for p in productos:
        print(p["nombre"], p["precio"], p["categoria"])