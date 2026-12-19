import pytest  # libreria para ejecutar las pruebas
import yt_dlp  # librería para descargar videos de YouTube

import functions.validaciones as validaciones   # módulo completo (necesario para sustituir yt_dlp.YoutubeDL en las pruebas)
from functions.validaciones import (
    DOMINIOS_YOUTUBE,
    CALIDADES_MP4,
    CALIDADES_MP3,
    MAX_NOMBRE,
    CARACTERES_PROHIBIDOS,
    validar_url,
    validar_video_disponible,
    validar_formato,
    validar_carpeta,
    validar_nombre,
    normalizar_calidad,
    validar_calidad,
)

# ---------------------
# PRUEBA DE URL
# ---------------------

# se valida la URL con cada dominio empezado por https://
@pytest.mark.parametrize("dominio", sorted(DOMINIOS_YOUTUBE))
def test_url_valida_con_cada_dominio(dominio): assert validar_url(f"https://{dominio}/watch?v=abc123") is None


# se valida una dos URLs empezando por http:// y en mayúsculas 
@pytest.mark.parametrize("url", ["http://youtube.com/watch?v=abc123", "HTTPS://WWW.YOUTUBE.COM/watch?v=abc123",])
def test_url_valida_con_http_o_mayusculas(url): assert validar_url(url) is None

# se valida que las URLs no cumplan los requisitos y se rechacen correctamente
@pytest.mark.parametrize("url", [
    "",                                         # vacía
    "hola",                                     # no es una URL
    "https://google.com",                       # otro dominio
    "https://evil.com/youtube.com",             # youtube.com solo aparece en la ruta, el dominio real es otro
    "https://youtube.com.evil.com/watch?v=x",   # truco habitual: dominio que empieza por youtube.com
    "https://notyoutube.com/watch?v=x",         # dominio parecido pero distinto
    "ftp://youtube.com/watch?v=x",              # protocolo no permitido
    "www.youtube.com/watch?v=abc123",           # falta el protocolo (https://)
])
def test_url_invalida(url): assert validar_url(url) is not None


# ---------------------------------------------------------------------------
# COMPROBACIÓN DEL VÍDEO (con un YouTube falso, sin conectarse a internet)
# ---------------------------------------------------------------------------

# crea una clase que imita a yt_dlp.YoutubeDL (devuelve la información indicada o lanza el error indicado)
def crear_youtubedl_falso(info=None, error=None):
    class YoutubeDLFalso:
        def __init__(self, opciones): pass                  # recibe las opciones pero las ignora
        def __enter__(self): return self                    # permite usarla con "with"
        def __exit__(self, *args): return False             # permite usarla con "with" (no oculta errores)
        def extract_info(self, url, download=False):
            if error: raise error                           # si se ha indicado un error, se lanza
            return info                                     # si no, se devuelve la información del vídeo
    return YoutubeDLFalso

# casos de prueba para los videos no descargables de prueba
CASOS_NO_DESCARGABLES = [
    ({"live_status": "is_live"}, "directo en curso"),
    ({"live_status": "is_upcoming"}, "estreno"),
    ({"live_status": "post_live"}, "procesando"),
    ({"availability": "private"}, "privado"),
    ({"availability": "subscriber_only"}, "miembros"),
    ({"availability": "premium_only"}, "premium"),
    ({"availability": "needs_auth"}, "iniciar sesión"),
]

# se valida que los videos no descargables devuelvan su correspondiente mensaje de error
@pytest.mark.parametrize("info, fragmento", CASOS_NO_DESCARGABLES)
def test_video_no_descargable(monkeypatch, info, fragmento):
    # monkeypatch sustituye yt_dlp.YoutubeDL por el falso solo durante esta prueba
    monkeypatch.setattr(validaciones.yt_dlp, "YoutubeDL", crear_youtubedl_falso(info=info))

    resultado = validar_video_disponible("https://youtu.be/abc123")

    assert fragmento in resultado.lower()


# se valida los videos descargables
@pytest.mark.parametrize("info", [
    {"live_status": "not_live", "availability": "public"},     # vídeo normal
    {"live_status": "was_live", "availability": "public"},     # directo que ya terminó (se puede descargar)
    {"live_status": "not_live", "availability": "unlisted"},   # vídeo no listado (se puede descargar)
    {},                                                        # sin datos de estado
])
def test_video_descargable(monkeypatch, info):
    monkeypatch.setattr(validaciones.yt_dlp, "YoutubeDL", crear_youtubedl_falso(info=info))

    assert validar_video_disponible("https://youtu.be/abc123") is None


# se valida si se lanza un error de descarga del video
def test_video_con_error_de_descarga(monkeypatch):
    error = yt_dlp.utils.DownloadError("ERROR: [youtube] abc: Video unavailable")
    monkeypatch.setattr(validaciones.yt_dlp, "YoutubeDL", crear_youtubedl_falso(error=error))

    resultado = validar_video_disponible("https://youtu.be/abc123")

    assert "disponible" in resultado.lower()


# --------------
# FORMATO
# --------------

# se validan los formatos válidos
@pytest.mark.parametrize("formato", ["mp3", "mp4"])
def test_formato_valido(formato): assert validar_formato(formato) is None


# se validan algunos formatos invalidos
@pytest.mark.parametrize("formato", ["", "avi", "mp5", "mp3 ", "wav", "MP3"])
def test_formato_invalido(formato): assert validar_formato(formato) is not None


# --------------
# CALIDAD
# --------------

# se valida si se introduce una calidad válida
@pytest.mark.parametrize("texto, esperado", [
    ("720", "720"),
    ("720p", "720"),
    ("  720P  ", "720"),
    ("192", "192"),
    ("192kbps", "192"),
    ("192 KBPS", "192"),
])
def test_normalizar_calidad(texto, esperado): assert normalizar_calidad(texto) == esperado


# se validan las calidades válidas para MP4
@pytest.mark.parametrize("calidad", CALIDADES_MP4)
def test_calidad_mp4_valida(calidad): assert validar_calidad(str(calidad), "mp4") is None


# se validan las calidades válidas para MP3
@pytest.mark.parametrize("calidad", CALIDADES_MP3)
def test_calidad_mp3_valida(calidad): assert validar_calidad(str(calidad), "mp3") is None


# se validan las calidades inválidas para MP4
@pytest.mark.parametrize("calidad", ["", "abc", "900", "-720", "720.0", "192", "96"])
def test_calidad_mp4_invalida(calidad): assert validar_calidad(calidad, "mp4") is not None


# se validan las calidades inválidas para MP3
@pytest.mark.parametrize("calidad", ["", "abc", "64", "321", "720", "1080"])
def test_calidad_mp3_invalida(calidad): assert validar_calidad(calidad, "mp3") is not None


# se valida que el mensaje de error de calidad muestre las opciones disponibles para cada formato
def test_mensaje_de_calidad_lista_las_opciones():
    assert "360p" in validar_calidad("900", "mp4")
    assert "96 kbps" in validar_calidad("64", "mp3")


# --------------
# CARPETA
# --------------

# se valida que la carpeta temporal que crea pytest exista y sea válida
def test_carpeta_existente(tmp_path): assert validar_carpeta(str(tmp_path)) is None
def test_carpeta_inexistente(tmp_path): assert validar_carpeta(str(tmp_path / "no_existe")) is not None
def test_carpeta_vacia(): assert validar_carpeta("") is not None


# se valida que si se pasa un archivo en lugar de una carpeta devuelva un error
def test_carpeta_que_es_un_archivo(tmp_path):
    archivo = tmp_path / "archivo.txt"
    archivo.write_text("hola")

    assert validar_carpeta(str(archivo)) is not None


# --------------
# NOMBRE
# --------------

# se valida que se halla introducido un nombre válido
@pytest.mark.parametrize("nombre", [
    "cancion01",
    "a",
    "mi_cancion",
    "tema-1",
    "a" * MAX_NOMBRE,    # justo la longitud máxima permitida
])
def test_nombre_valido(nombre): assert validar_nombre(nombre) is None


# se valida que se rechace un nombre inválido
@pytest.mark.parametrize("nombre", [
    "",                         # vacío
    "a" * (MAX_NOMBRE + 1),     # un carácter más del máximo
    "mi video",                 # contiene un espacio
    "cancion.mp3",              # contiene un punto
    "mi,cancion",               # contiene una coma
])
def test_nombre_invalido(nombre): assert validar_nombre(nombre) is not None


# se valida que se rechace un nombre que contenga un caracter prohibido
@pytest.mark.parametrize("caracter", list(CARACTERES_PROHIBIDOS))
def test_nombre_con_caracter_prohibido(caracter):
    assert validar_nombre(f"a{caracter}b") is not None
