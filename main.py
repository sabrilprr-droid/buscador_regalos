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

def menu():
    print("\nREGALO IDEAL\n")
    print("1. Encontrar el regalo ideal")
    print("2. Explorar catálogo")
    print("3. Guardar regalo favorito")
    print("4. Consultar favoritos")
    print("5. Salir\n")

while True:
    menu()
    opcion = input("Seleccione una opción: ")
 
    match opcion:
        case "1":
            print("buscar regalos")
        case "2":
            print("ver regalos")
        case "3":
            print("guargar regalos")
        case "4":
            print("ver favoritas")
        case "5":
            print("Gracias por visitar Regalo Ideal.")
            break
        case _:
            print("Opción no válida.")