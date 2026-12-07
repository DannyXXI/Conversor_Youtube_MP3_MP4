import os                           # libreria para trabajar con rutas y archivos
from urllib.parse import urlparse   # libreria para analizar URLs
import yt_dlp                                      # librería para descargar videos de YouTube
from functions.descarga import LoggerSilencioso    # logger para silenciar los mensajes de yt-dlp
from functions.errores import traducir_error       # función para traducir los errores de yt-dlp a mensajes para el usuario


DOMINIOS_YOUTUBE = {"youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com", "youtu.be",} # dominios válidos
FORMATOS_VALIDOS = {"mp3", "mp4"}      # formatos válidos
MAX_NOMBRE = 20                        # longitud máxima del nombre del archivo resultante
CARACTERES_PROHIBIDOS = '\\/:*?"<>|'   # caracteres prohibidos en los nombres de archivo
CALIDADES_MP4 = (360, 480, 720, 1080, 1440, 2160)  # calidades de vídeo válidas
CALIDADES_MP3 = (96, 128, 192, 256, 320)           # calidades de audio válidas

# estados de los directos en Youtube y su respectivo mensaje de error al usuario
ESTADOS_DIRECTO = {
    "is_live": "Este vídeo es un directo en curso. Espera a que termine o introduce otra URL.",
    "is_upcoming": "Este vídeo es un directo o estreno programado que aún no ha empezado. Introduce otra URL.",
    "post_live": "Este directo acaba de terminar y YouTube aún lo está procesando. Prueba más tarde o introduce otra URL.",
}

# estados de disponibilidad de los vídeos en Youtube y su respectivo mensaje de error al usuario
ESTADOS_NO_DISPONIBLE = {
    "private": "Este vídeo es privado y no se puede descargar. Introduce otra URL.",
    "subscriber_only": "Este vídeo es solo para miembros del canal. Introduce otra URL.",
    "premium_only": "Este vídeo es solo para suscriptores de YouTube Premium. Introduce otra URL.",
    "needs_auth": "Este vídeo requiere iniciar sesión para verlo. Introduce otra URL.",
}


# función para validar la URL de YouTube
def validar_url(url) -> str | None:
    if not url: return "La URL no puede estar vacía." # detecta si la URL está vacía
    
    partes = urlparse(url) # divide la URL en partes (protocolo, dominio, ruta, etc)
    
    # si el protocolo no es HTTP o HTTPS, o el dominio no es uno de los válidos de Youtube, se muestra un mensaje de error
    if partes.scheme not in ("http", "https") or partes.hostname not in DOMINIOS_YOUTUBE: return "Debe ser una URL de YouTube."

    return None # si la URL es válida, devuelve None


# función para comprobar si el video se puede descargar (no es directo y esta disponible)
def validar_video_disponible(url) -> str | None:
    print("\n  Comprobando el vídeo...\n") # mensaje de aviso al usuario
    
    opciones = {
        "quiet": True,                 # se silencian los mensajes de yt-dlp
        "no_warnings": True,           # se silencian los warnings de yt-dlp
        "noplaylist": True,            # solo se consulta el video indicado, no la playlist
        "skip_download": True,         # solo se consulta la información, no se descarga nada
        "logger": LoggerSilencioso(),  # se silencian los mensajes de yt-dlp
    }
    
    try:
        # se obtiene la información del video sin descargarlo
        with yt_dlp.YoutubeDL(opciones) as ydl: info = ydl.extract_info(url, download=False) 
            
    except yt_dlp.utils.DownloadError as error:
        return traducir_error(error)    # se muestra un mensaje de error traducido al usuario
    
    # se devuelve un mensaje si el video no se puede descargar (None si se puede descargar)
    return ESTADOS_DIRECTO.get(info.get("live_status")) or ESTADOS_NO_DISPONIBLE.get(info.get("availability"))


# función para validar el formato escogido para el archivo resultante
def validar_formato(formato) -> str | None:
    # si el formato no es uno de los válidos, se muestra un mensaje de error
    if formato not in FORMATOS_VALIDOS: return "El formato debe ser exactamente mp3 o mp4."
    
    return None # si el formato es válido, devuelve None


# función para validar la ruta de la carpeta donde se guardará el archivo resultante
def validar_carpeta(carpeta) -> str | None:
    if not carpeta: return "La ruta no puede estar vacía." # detecta si la ruta está vacía
    
    if not os.path.isdir(carpeta): return "La carpeta no existe." # detecta si la ruta no es una carpeta válida
    
    # detecta si el usuario tiene permisos de escritura en la carpeta
    if not os.access(carpeta, os.W_OK): return "No tienes permiso de escritura en esa carpeta."
    
    return None # si la ruta es válida, devuelve None


# función para validar el nombre del archivo resultante
def validar_nombre(nombre) -> str | None:
    if not nombre: return "El nombre no puede estar vacío." # detecta si el nombre del archivo está vacío
    
    # detecta si el nombre del archivo supera la longitud máxima permitida
    if len(nombre) > MAX_NOMBRE: return f"Máximo {MAX_NOMBRE} caracteres (has escrito {len(nombre)})."
    
    # detecta si el nombre del archivo contiene puntos y comas
    if "." in nombre or "," in nombre: return "No puede contener puntos ni comas." 
    
    if " " in nombre: return "No puede contener espacios." # detecta si el nombre del archivo contiene espacios
    
    # detecta si el nombre del archivo contiene alguno de los caracteres definidos como prohibidos
    if any(c in CARACTERES_PROHIBIDOS for c in nombre): return f"No puede contener estos caracteres: {CARACTERES_PROHIBIDOS}"
    
    return None # si el nombre es válido, devuelve None


# función para normalizar la calidad del archivo resultante (solo dejar el número)
def normalizar_calidad(texto): return texto.lower().replace("kbps", "").replace("p", "").strip()


# función para validar la calidad del archivo resultante
def validar_calidad(calidad, formato):
    opciones = CALIDADES_MP4 if formato == "mp4" else CALIDADES_MP3  # se escoge una lista de calidades según el formato
    
    # si la calidad no es un número o no está en la lista de cualidades válidas
    if not calidad.isdigit() or int(calidad) not in opciones:
        
        unidad = "p" if formato == "mp4" else " kbps"       # se define la unidad según el formato
        
        lista = ", ".join(f"{c}{unidad}" for c in opciones) # se crea una lista de calidades válidas con la unidad correspondiente
        
        return f"Calidad no válida. Opciones: {lista}."     # se devuelve un mensaje de error con la lista de calidades válidas
    
    return None # si la calidad es válida, devuelve None