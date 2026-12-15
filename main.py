regalos = [
    {"nombre": "Kit de maquillaje", "categoria": "Belleza", "precio": 50000},
    {"nombre": "Perfume", "categoria": "Belleza", "precio": 70000},
    {"nombre": "Kit de cuidado facial", "categoria": "Belleza", "precio": 60000},
    {"nombre": "Audífonos", "categoria": "Tecnología", "precio": 80000},
    {"nombre": "Parlante Bluetooth", "categoria": "Tecnología", "precio": 120000},
    {"nombre": "Reloj digital", "categoria": "Tecnología", "precio": 90000},
    {"nombre": "Caja de chocolates", "categoria": "Dulces", "precio": 25000},
    {"nombre": "Caja de gomitas", "categoria": "Dulces", "precio": 20000},
    {"nombre": "Desayuno sorpresa", "categoria": "Dulces", "precio": 75000},
    {"nombre": "Pulsera", "categoria": "Accesorios", "precio": 35000},
    {"nombre": "Collar", "categoria": "Accesorios", "precio": 45000},
    {"nombre": "Billetera", "categoria": "Accesorios", "precio": 55000}
]

regalos_favoritos = []
 
 
def menu():
    print("\nREGALO IDEAL\n")
    print("1. Encontrar el regalo ideal")
    print("2. Explorar catálogo")
    print("3. Guardar regalo favorito")
    print("4. Consultar favoritos")
    print("5. Salir\n")
 
 
def mostrar_regalo(regalo):
    print(f"Nombre: {regalo['nombre']}")
    print(f"Categoría: {regalo['categoria']}")
    print(f"Precio: ${regalo['precio']}")
 
 
def buscar_regalos():
    try:
        presupuesto = int(input("Ingrese su presupuesto: $"))
    except ValueError:
        print("Ingrese un número entero.")
        return
 
    if presupuesto <= 0:
        print("El presupuesto debe ser mayor a cero.")
        return
 
    print("\n1. Belleza")
    print("2. Tecnología")
    print("3. Dulces")
    print("4. Accesorios")
    print("5. Todas")
 
    opcion = input("Seleccione una categoría: ")
 
    match opcion:
        case "1":
            categoria = "Belleza"
        case "2":
            categoria = "Tecnología"
        case "3":
            categoria = "Dulces"
        case "4":
            categoria = "Accesorios"
        case "5":
            categoria = "Todas"
        case _:
            print("Categoría no válida.")
            return
 
    encontrados = 0
 
    print("\nREGALOS RECOMENDADOS\n")
 
    for regalo in regalos:
        if regalo["precio"] <= presupuesto and (regalo["categoria"] == categoria or categoria == "Todas"):
            mostrar_regalo(regalo)
            print(f"Dinero restante: ${presupuesto - regalo['precio']}")
            print("-----------------------------")
            encontrados += 1
 
    if encontrados == 0:
        print("No se encontraron regalos.")
    else:
        print(f"Regalos encontrados: {encontrados}")
 
 
def ver_regalos():
    print("\nCATÁLOGO DE REGALOS\n")
 
    numero = 1
 
    for regalo in regalos:
        print(f"Regalo número: {numero}")
        mostrar_regalo(regalo)
        print("-----------------------------")
        numero += 1
 
 
def guardar_favorito():
    ver_regalos()
 
    try:
        numero = int(input("Seleccione su regalo favorito: "))
    except ValueError:
        print("Ingrese un número válido.")
        return
 
    if numero < 1 or numero > len(regalos):
        print("El regalo seleccionado no existe.")
        return
 
    regalo = regalos[numero - 1]
 
    if regalo in regalos_favoritos:
        print("El regalo ya está en favoritos.")
        return
 
    regalos_favoritos.append(regalo)
    print(f"{regalo['nombre']} guardado correctamente.")
 
 
def ver_favoritos():
    if len(regalos_favoritos) == 0:
        print("No tienes regalos favoritos.")
        return
 
    total = 0
 
    print("\nMIS FAVORITOS\n")
 
    for regalo in regalos_favoritos:
        mostrar_regalo(regalo)
        print("-----------------------------")
        total += regalo["precio"]
 
    print(f"Cantidad de favoritos: {len(regalos_favoritos)}")
    print(f"Valor total: ${total}")

while True:
    menu()
    opcion = input("Seleccione una opción: ")
 
    match opcion:
        case "1":
            buscar_regalos()
        case "2":
            ver_regalos()
        case "3":
            guardar_favorito()
        case "4":
            ver_favoritos()
        case "5":
            print("Gracias por visitar Regalo Ideal.")
            break
        case _:
            print("Opción no válida.")