from functions.entrada import pedir_datos, preguntar_sobrescribir  # se obtiene las funciones para pedir los datos al usuario y para preguntar si hay que sobreescribir el archivo resultante
from functions.descarga import descargar_mp3, descargar_mp4  # se obtiene las funciones para descargar el video de Youtube en MP4 y MP3

# función principal del programa
def main():
    url, formato, calidad, carpeta, nombre = pedir_datos() # obtenemos los datos necesarios del usuario
    
    resultado = preguntar_sobrescribir(carpeta, nombre, formato) # se comprueba si ya existe un archivo con ese mismo nombre y si se quiere sobrescribir
    
    if resultado is None: 
        # si el usuario cancela la descarga, se muestra un mensaje y se termina la ejecución del programa
        print("\nOperación cancelada.")
        return
    
    nombre, sobrescribir = resultado # se obtiene el nombre del archivo resultante y si se quiere sobrescribirlo
    
    # comprobamos el formato elegido por el usuario
    if formato == "mp4":
        print("\nDescargando...\n") # se muestra un mensaje indicando que se está descargando el vídeo
        
        # se descarga el video en formato MP4 y se le indica al usuario si la descarga fue existosa
        if descargar_mp4(url, carpeta, nombre, calidad, sobrescribir): print(f"\nListo: {carpeta}\\{nombre}.mp4")
    
    else:
        print("\nDescargando...\n") # se muestra un mensaje indicando que se está descargando el vídeo
                
        # se descarga el video en formato MP3 y se le indica al usuario si la descarga fue existosa
        if descargar_mp3(url, carpeta, nombre, calidad, sobrescribir): print(f"\nListo: {carpeta}\\{nombre}.mp3")