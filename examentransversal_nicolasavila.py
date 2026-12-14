def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
            if opcion <= 0:
                print("Debe ingresar un numero entero positivo")
            elif opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opcion valida entre (1 al 6)")
        except ValueError:
            print("Debe ingresar un numero entero positivo no letras")

def mostrar_menu():
    print("======= MENU PRINCIPAL =======")
    print("1.- Copias por genero")
    print("2.- Busqueda de albumes por rango de precio")
    print("3.- Actualizar precio del album")
    print("4.- Agregar album")
    print("5.- Eliminar album")
    print("6.- Salir")
    print("==============================")

def copias_genero(albumes,catalogo,genero):
    total = 0
    for clave,datos in albumes.items():
        if albumes[clave][2] == genero:
            total = total + catalogo[clave][1]
            catalogo[clave][1] = total
            print(f"{catalogo[clave][1]}")
            break
        else:
            continue

def busqueda_precio(albumes,catalogo,p_min,p_max):
    lista_albumes = []
    for clave,datos in catalogo.items():
        lista_albumes.append(albumes[clave][0])
        print(f"{lista_albumes}")

def buscar_codigo(diccionario,codigo):
    for clave,datos in diccionario.items():
        if codigo == clave:
            return True
        else:
            return False

def actualizar_precio(catalogo,codigo,nuevo_precio):
    codigo = buscar_codigo(catalogo,codigo)
    if codigo == True:
        for clave,datos in catalogo.items(): 
            catalogo[clave][1] = nuevo_precio
            return True
    else:
        return False

def validar_texto(texto):
        while True:
            if texto == texto.strip().lower():
                return True
            else:
                return False

def validar_titulo(titulo):
    if titulo == titulo.strip().upper():
        return True
    else:
        return False

def validar_entero(entero):
    while True:
        try:
            entero = int(entero)
            return True
        except ValueError:
            return False

def agregar_album(albumes,catalogo,codigo,titulo,artista,genero,anio_lanzamiento,sello_discografico,es_nacional,precio,copias):
    for clave,datos in albumes.items():
        print("")



def eliminar_album(albumes,catalogo,codigo):
    codigo = buscar_codigo(albumes,codigo)
    if codigo == True:
        for clave,posicion in albumes.items():
            albumes.pop(posicion)
            catalogo.pop(posicion)
            return True
    else:
        return False

def programa():
    albumes = {
        'AL001': ['tierra y mar','los porteños','rock',2018,'sonidosur',True],
        'AL002': ['noche eterna','dark room','metal',2020,'nightlabel',False],
        'AL003': ['pop hits 2022','varios','pop',2022,'globalbeats',False],
        'AL004': ['Tierra y Mar','Los Porteños','rock',2018,'SonidoSur',True],
        'AL005': ['jazz en casa','the blue trio','jazz',2021,'bluenote',False],
        'AL006': ['electronica 5.0','dj phantom','electronica',2023,'wavesound',False]
        
        }
    catalogo = {
        'AL001': [9990, 8],
        'AL002': [9990, 0],
        'AL003': [9990, 15],
        'AL004': [9990, 4],
        'AL005': [9990, 2],
        'AL006': [9990, 7]
        }
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            genero = input("Ingrese el nombre del genero musical: ").strip().lower()
            copias_genero(albumes,catalogo,genero)
        elif opcion == 2:
            while True:
                try:
                    p_max= int(input("Ingrese el precio maximo: "))
                    p_min = int(input("Ingrese el precio minimo: "))
                    if p_max <= 0 or p_min <= 0:
                        print("El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo")
                        continue
                    elif p_min > p_max:
                        print("El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo")   
                        continue
                    else:
                        break
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
            busqueda_precio(albumes,catalogo,p_min,p_max)
        elif opcion == 3:
            while True:
                codigo = input("Ingrese el codigo del album: ").strip().upper()
                try:
                    nuevo_precio = int(input("Ingrese el nuevo precio que desea asignar: "))
                    if nuevo_precio <= 0:
                        print("El precio debe ser mayor a cero")
                        continue
                    else:
                        break
                except ValueError:
                    print("Debe ingresar un numero entero positivo")
                    continue
            actualizar_precio(catalogo,codigo,nuevo_precio)
            if actualizar_precio == True:
                print("Precio actualizado")
            else:
                print("El codigo no existe")

        elif opcion == 4:
            while True:
                codigo = input("Ingrese el codigo del album: ").strip().upper()
                titulo = input("Ingrese el titulo del album: ").strip().lower()
                artista = input("Ingrese el nombre de artista: ").strip().lower()
                genero = input("Ingrese el genero musical del album: ").strip().lower()
                anio_lanzamiento = input("Ingrese el año en el que se la lanzo el album: ")
                sello_discografico = input("Ingrese el sello discografico: ").strip().lower()
                es_nacional = input("Es nacional (s/n)").srip().lower()
                precio = input("Ingrese el precio del album: ")
                copias = input("Ingrese las copias del album: ")
                agregar_album(albumes,catalogo,codigo,titulo,artista,genero,anio_lanzamiento,sello_discografico,es_nacional,precio,copias)
                if validar_titulo(titulo) == True:
                        if validar_texto(artista,genero,sello_discografico) == True:
                            if validar_entero(anio_lanzamiento,precio,copias) == True:
                                return True
                else:
                    print("Intente otravez")
                    continue
        elif opcion == 5:
            eliminar_album(albumes,catalogo,codigo)
            if eliminar_album == True:
                print("Album eliminado")
            else:
                print("Album")
        elif opcion == 6:
            print("Programa finalizado")
            break


programa()
