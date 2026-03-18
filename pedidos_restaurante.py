# ===============================
# PROGRAMA DE GESTIÓN DE PEDIDOS
# ===============================

# Lista de platos
platos = [
    {"nombre": "Paella", "precio": 12},
    {"nombre": "Hamburguesa", "precio": 11},
    {"nombre": "Ensalada", "precio": 9}
]

# Lista de bebidas
bebidas = [
    {"nombre": "Agua", "precio": 2},
    {"nombre": "Refresco", "precio": 2.5},
    {"nombre": "Café", "precio": 1.8}
]

# Lista donde guardaremos los pedidos
pedidos = []

# Mostrar productos disponibles

def mostrar_productos():
    print("\nPLATOS:")
    for p in platos:
        print(p["nombre"], "-", p["precio"], "€")

    print("\nBEBIDAS:")
    for b in bebidas:
        print(b["nombre"], "-", b["precio"], "€")


# ===============================
# Crear un pedido
# ===============================
def crear_pedido():
    pedido = []
    total = 0

    print("\nCrear nuevo pedido")
    print("Escribe 'fin' para terminar")

    while True:
        producto = input("Producto: ")

        if producto == "fin":
            break

        encontrado = False

        for p in platos + bebidas:
            if p["nombre"].lower() == producto.lower():
                pedido.append(p)
                total += p["precio"]
                encontrado = True

        if not encontrado:
            print("Producto no encontrado")

    pedidos.append({
        "productos": pedido,
        "total": total
    })

    print("Pedido creado. Total:", total, "€")


# ===============================
# Mostrar todos los pedidos
# ===============================
def mostrar_pedidos():

    if len(pedidos) == 0:
        print("No hay pedidos.")
        return

    for i, pedido in enumerate(pedidos):

        print("\nPedido", i + 1)

        for producto in pedido["productos"]:
            print("-", producto["nombre"], producto["precio"], "€")

        print("Total:", pedido["total"], "€")


# ===============================
# Mostrar platos caros
# ===============================
def platos_caros():

    precio = float(input("Mostrar platos que cuesten más de: "))

    print("\nPlatos caros:")

    for plato in platos:
        if plato["precio"] > precio:
            print(plato["nombre"], "-", plato["precio"], "€")


# ===============================
# Menú principal
# ===============================
def menu():

    while True:

        print("\n--- RESTAURANTE ---")
        print("1. Ver productos")
        print("2. Crear pedido")
        print("3. Ver pedidos")
        print("4. Mostrar platos caros")
        print("5. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_productos()

        elif opcion == "2":
            crear_pedido()

        elif opcion == "3":
            mostrar_pedidos()

        elif opcion == "4":
            platos_caros()

        elif opcion == "5":
            print("Fin del programa")
            break

        else:
            print("Opción incorrecta")


# Ejecutar programa
menu()