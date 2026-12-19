from datetime import date                                # librería para trabajar con fechas
from yt_dlp.version import __version__ as VERSION_YTDLP  # se importa la versión de yt-dlp instalada


DIAS_MAXIMOS = 90                                                       # días que consideramos que una versión de yt_dlp es reciente
COMANDO_ACTUALIZAR = 'python -m pip install -U "yt-dlp[default,deno]"'  # comando para actualizar yt-dlp (con sus extras)


# función para obtener la fecha de una versión de yt-dlp
def fecha_de_version(version) -> date | None:
    try:
        year, mes, dia = (int(parte) for parte in version.split(".")[:3]) # se obtienen el años, mes y día de la versión
        
        return date(year, mes, dia) # se devuelve la fecha de la versión
    
    except ValueError: return None # si la versión no tiene el formato esperado o la fecha no existe se devuelve None


# función para calcular los días transcurridos desde la fecha de la versión
def dias_de_antiguedad(version, hoy = None) -> int | None:
    fecha = fecha_de_version(version) # se obtiene la fecha de la versión
    
    if fecha is None: return None     # si no se puede interpretar la fecha de la versión, se devuelve None
    
    hoy = hoy or date.today()         # se indica la fecha de hoy (si no esta indicada, se toma la actual)
    
    return (hoy - fecha).days         # se devuelve el número de días transcurridos entre ambas fechas


# función para obtener el mensaje de aviso si la versión es antigua
def mensaje_de_aviso(version = VERSION_YTDLP, hoy = None) -> str | None:
    dias = dias_de_antiguedad(version, hoy)              # se obtiene el número de días transcurridos desde la fecha de la versión
    
    if dias is None or dias <= DIAS_MAXIMOS: return None # si la versión es reciente o no se puede interpretar, se devuelve None
    
    # se devuelve un mensaje de aviso indicando la versión, los días transcurridos y el comando para actualizar
    return (
        f"Aviso: tu versión de yt-dlp ({version}) tiene {dias} días. "
        "YouTube cambia a menudo y las versiones antiguas pueden dejar de funcionar.\n"
        f"        Actualízala con: {COMANDO_ACTUALIZAR}"
    )


# función para avisar al usuario si la versión de yt-dlp es antigua
def avisar_si_desactualizado():
    mensaje = mensaje_de_aviso()
    
    if mensaje: print(f"\n{mensaje}")