def pedir_nombre():
    # pide el nombre de la película y valida que no esté vacío
    nombre = input("Nombre de la película: ")
    while nombre == "":
        print("El nombre no puede estar vacío.")
        nombre = input("Nombre de la película: ")
    return nombre

def pedir_genero():
    # pide el género de la película y valida que no esté vacío
    genero = input("Género: ")
    while genero == "":
        print("El género no puede estar vacío.")
        genero = input("Género: ")
    return genero

def pedir_puntaje():
    # pide el puntaje de la película entre 0 y 10
    puntaje = float(input("Puntaje (0 a 10): "))
    while puntaje < 0 or puntaje > 10:
        print("Puntaje inválido.")
        puntaje = float(input("Puntaje (0 a 10): "))
    return puntaje

def pedir_año():
    # pide el año de estreno y valida que esté dentro de los años posibles
    año = int(input("Año de estreno: "))
    while año < 1895 or año > 2025:
        print("Año fuera de rango.")
        año = int(input("Año de estreno: "))
    return año

def existe_pelicula(nombre, peliculas):
    # revisa si la película ya existe en la lista
    i = 0
    existe = 0
    while i < len(peliculas):
        if peliculas[i] == nombre:
            existe = 1
        i += 1
    return existe

def agregar_pelicula(peliculas, generos, puntajes, años):
    # agrega una película nueva a las listas
    nombre = pedir_nombre()
    if existe_pelicula(nombre, peliculas) == 1:
        print("Esa película ya fue cargada.\n")
        return
    genero = pedir_genero()
    puntaje = pedir_puntaje()
    año = pedir_año()

    peliculas.append(nombre)
    generos.append(genero)
    puntajes.append(puntaje)
    años.append(año)
    print("Película agregada.\n")

def mostrar_peliculas(peliculas, generos, puntajes, años):
    # muestra todas las películas con sus datos
    if len(peliculas) == 0:
        print("No hay películas cargadas.\n")
    else:
        print("=== LISTA DE PELÍCULAS ===")
        i = 0
        while i < len(peliculas):
            print("Película:", peliculas[i])
            print("Género:", generos[i])
            print("Puntaje:", puntajes[i])
            print("Año:", años[i])
            if puntajes[i] >= 8:
                print("→ Calificación destacada")
            print("---------------------------")
            i += 1

def actualizar_pelicula(peliculas, generos, puntajes):
    # permite actualizar el género o puntaje de una película
    if len(peliculas) == 0:
        print("No hay películas para actualizar.\n")
        return

    nombre = input("Nombre de la película a actualizar: ")

    pos = -1
    i = 0
    while i < len(peliculas):
        if peliculas[i] == nombre:
            pos = i
        i += 1

    if pos == -1:
        print("Esa película no está en la lista.\n")
        return

    print("1. Cambiar género")
    print("2. Cambiar puntaje")
    opcion = input("Opción: ")

    if opcion == "1":
        # cambiar el género
        nuevo_genero = input("Nuevo género: ")
        while nuevo_genero == "":
            print("Error: no puede estar vacío.")
            nuevo_genero = input("Nuevo género: ")
        generos[pos] = nuevo_genero
        print("Género actualizado.\n")

    elif opcion == "2":
        # cambiar el puntaje
        nuevo_puntaje = float(input("Nuevo puntaje (0 a 10): "))
        while nuevo_puntaje < 0 or nuevo_puntaje > 10:
            print("Puntaje inválido.")
            nuevo_puntaje = float(input("Nuevo puntaje (0 a 10): "))
        puntajes[pos] = nuevo_puntaje
        print("Puntaje actualizado.\n")

    else:
        print("Opción inválida.\n")

def promedio_puntajes(puntajes):
    # calcula y muestra el promedio de todos los puntajes
    if len(puntajes) == 0:
        print("No hay películas cargadas.\n")
        return
    total = 0
    i = 0
    while i < len(puntajes):
        total = total + puntajes[i]
        i = i + 1
    promedio = total / len(puntajes)
    promedio = int(promedio * 100)
    promedio = promedio / 100
    print("Puntaje promedio general:", promedio, "\n")

def ordenar_por_puntaje(peliculas, generos, puntajes, años):
    # ordena las películas de mayor a menor puntaje
    n = len(puntajes)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if puntajes[j] < puntajes[j + 1]:
                aux = puntajes[j]
                puntajes[j] = puntajes[j + 1]
                puntajes[j + 1] = aux

                aux = peliculas[j]
                peliculas[j] = peliculas[j + 1]
                peliculas[j + 1] = aux

                aux = generos[j]
                generos[j] = generos[j + 1]
                generos[j + 1] = aux

                aux = años[j]
                años[j] = años[j + 1]
                años[j + 1] = aux
            j = j + 1
        i = i + 1
    print("Películas ordenadas por puntaje (mayor a menor).\n")

def buscar_pelicula(peliculas, generos, puntajes, años):
    # busca una película por nombre y muestra sus datos
    nombre = input("Ingrese el nombre de la película a buscar: ")
    i = 0
    encontrada = 0
    while i < len(peliculas):
        if peliculas[i] == nombre:
            print("Película encontrada:")
            print("Película:", peliculas[i])
            print("Género:", generos[i])
            print("Puntaje:", puntajes[i])
            print("Año:", años[i])
            encontrada = 1
        i = i + 1

    if encontrada == 0:
        print("No se encontró la película.\n")

def estadisticas(puntajes):
    # muestra puntaje máximo, mínimo y promedio de todas las películas
    if len(puntajes) == 0:
        print("No hay películas cargadas.\n")
        return

    maximo = puntajes[0]
    minimo = puntajes[0]
    total = 0
    i = 0
    while i < len(puntajes):
        if puntajes[i] > maximo:
            maximo = puntajes[i]
        if puntajes[i] < minimo:
            minimo = puntajes[i]
        total = total + puntajes[i]
        i = i + 1

    promedio = total / len(puntajes)
    promedio = int(promedio * 100)
    promedio = promedio / 100

    print("Puntaje máximo:", maximo)
    print("Puntaje mínimo:", minimo)
    print("Promedio general:", promedio, "\n")

def menu():
    # muestra el menú sin usar 'not in'
    print("=== MENÚ CINEFIND ===")
    print("1. Agregar película")
    print("2. Mostrar películas")
    print("3. Actualizar película")
    print("4. Calcular promedio")
    print("5. Ordenar por puntaje")
    print("6. Buscar película")
    print("7. Ver estadísticas")
    print("0. Salir")

    opcion = input("Opción: ")

    while opcion != "0" and opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5" and opcion != "6" and opcion != "7":
        print("Opción inválida.")
        opcion = input("Opción: ")
    return opcion

def main():
    # programa principal
    peliculas = []
    generos = []
    puntajes = []
    años = []

    print("=== CINEFIND ===\n")

    opcion = ""
    while opcion != "0":
        opcion = menu()
        if opcion == "1":
            agregar_pelicula(peliculas, generos, puntajes, años)
        elif opcion == "2":
            mostrar_peliculas(peliculas, generos, puntajes, años)
        elif opcion == "3":
            actualizar_pelicula(peliculas, generos, puntajes)
        elif opcion == "4":
            promedio_puntajes(puntajes)
        elif opcion == "5":
            ordenar_por_puntaje(peliculas, generos, puntajes, años)
            mostrar_peliculas(peliculas, generos, puntajes, años)
        elif opcion == "6":
            buscar_pelicula(peliculas, generos, puntajes, años)
        elif opcion == "7":
            estadisticas(puntajes)
        elif opcion == "0":
            print("Fin del programa.")

main()