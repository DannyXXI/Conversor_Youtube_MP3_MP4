import os              # librería para trabajar con rutas y archivos
import imageio_ffmpeg  # librería para trabajar con ffmpeg sin tener que instalarlo
import yt_dlp          # librería para descargar videos de YouTube
from functions.errores import traducir_error  # función para traducir los errores de yt-dlp a mensajes para el usuario

DEPURAR = False # variable para mostrar la salida de depuración de yt-dlp (True = mostrar, False = no mostrar)


# acciones de postprocesamiento de yt-dlp y su traducción a un mensaje para el usuario
ACCIONES_POSTPROCESO = {
    "Merger": "Uniendo vídeo y audio",
    "ExtractAudio": "Convirtiendo a MP3",
    "FFmpegExtractAudio": "Convirtiendo a MP3",
}


# clase para silenciar los mensajes de depuración de yt-dlp
class LoggerSilencioso:
    def debug(self, msg): pass
    def info(self, msg): pass
    def warning(self, msg): pass
    def error(self, msg): pass


# función que muestra el porcentaje de descarga en una sola línea
def mostrar_progreso(datos):
    tipo = "audio" if datos["info_dict"].get("vcodec") == "none" else "vídeo" # se indica el tipo de descarga
    
    # si se esta descargando el archivo resultante
    if datos["status"] == "downloading":
        total = datos.get("total_bytes") or datos.get("total_bytes_estimate") # se obtiene el tamaño total del archivo
        
        if total:
            porcentaje = datos["downloaded_bytes"] / total * 100 # se calcula el porcentaje de descarga
            
            print(f"\r  Descargando {tipo}: {porcentaje:5.1f}%", end="", flush=True) # se reescribe la misma línea del mensaje
            
    # se reescribe la misma linea del mensaje indicando que se ha completado la descarga        
    elif datos["status"] == "finished": print(f"\r  Descargando {tipo}: 100.0%") 


# función que avisa cuando empieza el postprocesamiento
def mostrar_postproceso(datos):
    accion = ACCIONES_POSTPROCESO.get(datos["postprocessor"])            # se obtiene la acción de postprocesamiento
    
    if accion and datos["status"] == "started": print(f"  {accion}...")  # se muestra su respectivo mensaje si ya ha empezado el postprocesamiento
    
    
# función que crea un único aviso de postprocesamiento (recuerda las acciones mostradas para no repetirlas)
def crear_aviso_postproceso():
    avisos_mostrados = set()  # conjunto de avisos de postprocesamiento ya mostrados
    
    # función que avisa cuando empieza el postprocesamiento
    def mostrar_postproceso(datos):
        accion = ACCIONES_POSTPROCESO.get(datos["postprocessor"])    # se obtiene la acción de postprocesamiento
    
        # si la acción de postprocesamiento ha empezado y no se ha mostrado antes
        if accion and datos["status"] == "started" and accion not in avisos_mostrados:
            avisos_mostrados.add(accion) # se añade la acción al conjunto de avisos mostrados
            
            print(f"  {accion}...")      # se muestra su respectivo mensaje 
    
    return mostrar_postproceso  # se devuelve la función que muestra el aviso de postprocesamiento


# función para descargar un video de YouTube en formato MP4
def descargar_mp4(url, carpeta, nombre, calidad, sobrescribir = False) -> dict | None:
    nombre_seguro = nombre.replace("%", "%%") # se reemplaza el simbolo % por %% para evitar que yt-dlp lo malinterprete
    
    # se definen las opciones para descargar el video
    opciones = {
        # formato de descarga (calidad de video y audio indicada por el usuario)
        "format": f"bestvideo[height={calidad}][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height={calidad}]+bestaudio/best[height={calidad}]",
        "merge_output_format": "mp4",  # formato de salida del video (MP4)
        "outtmpl": os.path.join(carpeta, nombre_seguro + ".%(ext)s"), # ruta y nombre del archivo de salida
        "ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe(),           # ruta del ejecutable del ffmpeg (para unir video y audio)
        "noplaylist": True,  # indica que no se descargue la playlist completa (solo el vídeo)
    }
    
    if sobrescribir: opciones["overwrites"] = True # si se quiere sobrescribir el archivo resultante, se añade dicha opción

    return descargar(opciones, url) # se descarga el video con las opciones definidas


# función para descargar un video de YouTube en formato MP3
def descargar_mp3(url, carpeta, nombre, calidad, sobrescribir = False) -> dict | None:
    nombre_seguro = nombre.replace("%", "%%") # se reemplaza el simbolo % por %% para evitar que yt-dlp lo malinterprete
    
    # se definen las opciones para descargar el video
    opciones = {
        "format": "bestaudio/best", # formato de descarga (mejor calidad de audio)
        "merge_output_format": "mp3",  # formato de salida del audio (MP3)
        "outtmpl": os.path.join(carpeta, nombre_seguro + ".%(ext)s"), # ruta y nombre del archivo de salida
        "ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe(),           # ruta del ejecutable del ffmpeg (para unir video y audio)
        "noplaylist": True,  # indica que no se descargue la playlist completa (solo el vídeo)
        "postprocessors": [  # indica que se realizará postprocesamiento del archivo descargado
            {
                "key": "FFmpegExtractAudio",        # indica que se va extraer el audio del video descargado
                "preferredcodec": "mp3",            # indica el formato de salida del audio (MP3)
                "preferredquality": str(calidad),   # indica la calidad del audio (en kbps)
            }
        ],
    }
    
    if sobrescribir: opciones["overwrites"] = True # si se quiere sobrescribir el archivo resultante, se añade dicha opción

    return descargar(opciones, url) # se descarga el video con las opciones definidas


# función para descargar un video de Youtube con las opciones definidas
def descargar(opciones, url) -> dict | None:
    
    # si no se quiere depurar
    if not DEPURAR:
        opciones = {
            **opciones,
            "quiet": True,                                # se silencia la salida de yt-dlp
            "no_warnings": True,                          # se silencia los avisos de yt-dlp
            "noprogress": True,                           # se silencia la barra de progreso de yt-dlp (se mostrará la propia)
            "logger": LoggerSilencioso(),                 # se silencia la salida de depuración de yt-dlp
            "progress_hooks": [mostrar_progreso],         # se muestra el porcentaje de descarga en una sola línea
            "postprocessor_hooks": [crear_aviso_postproceso()], # se avisa cuando empieza el postprocesamiento (conversión a MP3 o unión de vídeo y audio)
        }
    
    
    try:
        with yt_dlp.YoutubeDL(opciones) as ydl: return ydl.extract_info(url, download=True) # se obtiene la información del archivo descargado
        
    except yt_dlp.utils.DownloadError as error:
        
        print(f"\nError: {traducir_error(error)}") # mensaje de error de yt-dlp traducido a un mensaje claro para el usuario
        
    except OSError as error:
        
        print(f"\nError al guardar el archivo: {error}") # mensaje de error si hay un problema al guardar el archivo
        
    except KeyboardInterrupt:
        
        print("\nDescarga cancelada.") # mensaje de error si el usuario cancela la descarga con Ctrl+C

    return None # si ha habido un error, se devuelve None