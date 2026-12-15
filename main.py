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