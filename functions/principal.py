from functions.entrada import pedir_datos, preguntar_sobrescribir  # se obtiene las funciones para pedir los datos al usuario y para preguntar si hay que sobreescribir el archivo resultante
from functions.descarga import descargar_mp3, descargar_mp4   # se obtiene las funciones para descargar el video de Youtube en MP4 y MP3
from functions.resumen import mostrar_resumen                 # se obtiene la función para mostrar el resumen del archivo descargado
from functions.actualizacion import avisar_si_desactualizado  # se obtiene la función para avisar al usuario si la versión de yt-dlp es antigua

# función principal del programa
def main():
    avisar_si_desactualizado() # se avisa al usuario si la versión de yt-dlp es antigua
    
    url, formato, calidad, carpeta, nombre = pedir_datos() # obtenemos los datos necesarios del usuario
    
    resultado = preguntar_sobrescribir(carpeta, nombre, formato) # se comprueba si ya existe un archivo con ese mismo nombre y si se quiere sobrescribir
    
    if resultado is None: 
        # si el usuario cancela la descarga, se muestra un mensaje y se termina la ejecución del programa
        print("\nOperación cancelada.")
        return
    
    nombre, sobrescribir = resultado # se obtiene el nombre del archivo resultante y si se quiere sobrescribirlo
    
    print()
    
    # comprobamos el formato elegido por el usuario
    if formato == "mp4":
        # se descarga el video en formato MP4 y se obtiene la información del archivo descargado
        archivo_resultante = descargar_mp4(url, carpeta, nombre, calidad, sobrescribir)
    else:
        # se descarga el video en formato MP3 y se obtiene la información del archivo descargado
        archivo_resultante = descargar_mp3(url, carpeta, nombre, calidad, sobrescribir)
        
    # si se completo la descarga, se muestra un resumen del archivo descargado
    if archivo_resultante: mostrar_resumen(archivo_resultante, carpeta, nombre, formato, calidad)