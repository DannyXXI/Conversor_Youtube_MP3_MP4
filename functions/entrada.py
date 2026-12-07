import os    # libreria para trabajar con rutas y archivos
from functions.validaciones import validar_url, validar_video_disponible, validar_formato, validar_carpeta, validar_nombre, normalizar_calidad, validar_calidad  # se importan las funciones de validación


# funcion para pedir un dato al usuario y validarlo
def pedir(mensaje, validar, limpiar=None) -> str:
    # se repite la pregunta hasta que pase que la validación
    while True:
        valor = input(mensaje).strip()     # se obtiene el valor introducido por el usuario (sin espacios al incio ni al final)
        
        if limpiar: valor = limpiar(valor) # si se ha definido una función de limpieza, se aplica al valor introducido
        
        error = validar(valor)          # se valida el valor introducido
        
        if error is None: return valor  # si cumple la validación, se sale del bucle y se devuelve el valor introducido
        
        print(f"Error: {error}\n")      # si no cumple la validación, se muestra el mensaje de error y se repite la pregunta
    

# función para limpiar la ruta introducida por el usuario
def limpiar_ruta(ruta) -> str:
    return os.path.expanduser(ruta.strip("\"'")) # devuelve la ruta sin comillas y si tiene ~ hace que sea leible (MacOs y Linux)


# función para mostrar las calidades disponibles según el formato escogido
def mostrar_calidades(formato):
    print("\nCalidades disponibles:")
    if formato == "mp4":
        print("  360p | 480p | 720p (HD) | 1080p (Full HD) | 1440p (2K) | 2160p (4K)")
    else:
        print("  96 | 128 | 192 | 256 | 320 (kbps)")
     
        
# función para comprobar la validez de una URL
def comprobar_url(url)-> str | None:
    return validar_url(url) or validar_video_disponible(url)  # se valida es una URL válida y si el vídeo se puede descargar


# función para pedir y validarlos datos necesarios al usuario por consola
def pedir_datos() -> tuple:
    
    url = pedir("Introduce la URL de YouTube: ", comprobar_url) # se pide la URL y se valida
    
    formato = pedir("\nIndica el formato (mp3/mp4): ", validar_formato, limpiar=str.lower) # se pide el formato y se valida
    
    mostrar_calidades(formato) # se muestran las calidades disponibles según el formato escogido
    
    calidad = pedir("Indica la calidad: ", lambda valor: validar_calidad(valor, formato), limpiar=normalizar_calidad) # se pide la calidad y se valida
    
    carpeta = pedir("\nIntroduce la ruta de destino: ", validar_carpeta, limpiar=limpiar_ruta) # se pide la ruta y se valida
    
    nombre = pedir("\nIntroduce el nombre del archivo resultante (sin extensión): ", validar_nombre) # se pide el nombre y se valida
    
    return url, formato, calidad,carpeta, nombre # se devuelve los datos introducidos por el usuario


# función para preguntar al usuario si ya existe un archivo con el mismo nombre con el que se descargará
def preguntar_sobrescribir(carpeta, nombre, formato) -> tuple | None:
    # mientras halla un archivo con el mismo nombre, se pregunta al usuario que quiere hacer
    while os.path.exists(os.path.join(carpeta, f"{nombre}.{formato}")):
        print(f"\nYa existe un archivo llamado {nombre}.{formato} en esa carpeta.") # mensaje informativo al usuario
        
        opcion = input("¿Qué quieres hacer? [S]obrescribir, [N]uevo nombre, [C]ancelar: ").strip().lower() # se pide la opción al usuario
        
        if opcion == "s": 
            return nombre, True # se devuelve el nombre del archivo y True si se quiere sobrescribir    
        elif opcion == "n": 
            nombre = pedir("\nIntroduce el nuevo nombre del archivo resultante: ", validar_nombre) # se pide un nuevo nombre al usuario si se quiere cambiarlo
        elif opcion == "c":
            return None # se devuelve None si el usuario cancela la descarga
        else:
            print("  Error: solo se admiten los valores S, N o C.") # mensaje de error si se introduce un valor no válido

    return nombre, False # se devuelve el nombre del archivo y False si no se quiere sobrescribir