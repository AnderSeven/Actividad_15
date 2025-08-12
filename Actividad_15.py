#codigo de la actividad 14
def quick_sort(lista, key):
    if len(lista) <= 1:
        return lista
    pivote = lista[0]
    mayores = [x for x in lista[1:] if x[1][key] > pivote[1][key]]
    iguales = [x for x in lista if x[1][key] == pivote[1][key]]
    menores = [x for x in lista[1:] if x[1][key] < pivote[1][key]]
    return quick_sort(mayores, key) + iguales + quick_sort(menores, key)

def agregar_participantes():
    print("---Registro de Usuario---")
    s = False
    while s == False:
        cantidad = int(input("Cuantos participantes desea registrar (debe de ser un numero entero positivo): "))
        if cantidad > 0:
            s = True
        else:
            print("Error. La cantidad debe de ser un numero entero mayor a 0")
    for i in range(cantidad):
        s = False
        while s == False:
            dorsal = int(input("Ingrese el dorsal (debe de ser un numero entero): "))
            if dorsal in participantes:
                print("Este dorsal ya esta en uso, ingrese otro")
            else:
                s = True
        nombre = input("Ingrese el nombre: ")
        s = False
        while s == False:
            edad = int(input("Ingrese la edad (debe de ser un numero entero en el rango de 0 a 100): "))
            if edad > 0 and edad < 100:
                s = True
            else:
                print("Edad invalida")
        categoria = input("Ingrese la categoria (juvenil, adulto, master): ")
        participantes[dorsal] = {
            "nombre": nombre,
            "edad": edad,
            "categoria": categoria
        }
        print("Se ha registrado al participante con exito!")

def mostrar_orden_nombre():
    if len(participantes) > 0:
        lista = list(participantes.items())
        ordenados = quick_sort(lista, "nombre")
        print("\n---Participantes ordenados por nombre---")
        for dorsal, datos in ordenados:
            print(f"- {datos['nombre']} (Dorsal {dorsal}, Edad {datos['edad']}, Categoria: {datos['categoria']})")
    else:
        print("No hay participantes registrados")

def mostrar_orden_edad():
    if len(participantes) > 0:
        lista = list(participantes.items())
        ordenados = quick_sort(lista, "edad")
        print("\n---Participantes ordenados por edad---")
        for dorsal, datos in ordenados:
            print(f"- {datos['nombre']} (Dorsal {dorsal}, Edad {datos['edad']}, Categoria: {datos['categoria']})")
    else:
        print("No hay participantes registrados")

participantes = {}
opciones = 0
a = False
while a == False:
    print("---Menu---")
    print("1. Agregar participantes")
    print("2. Mostrar participantes ordenados por nombre")
    print("3. Mostrar participantes ordenados por edad")
    print("4. salir")
    opciones = int(input("Elija una opcion: "))
    match opciones:
        case 1:
            agregar_participantes()
        case 2:
            mostrar_orden_nombre()
        case 3:
            mostrar_orden_edad()
        case 4:
            print("Gracias por usar el sistema")
            a = True
        case _:
            print("Opcion invalida")