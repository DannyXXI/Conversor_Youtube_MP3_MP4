import pytest  # libreria para ejecutar las pruebas
import yt_dlp  # librería para descargar videos de YouTube

from functions.errores import traducir_error # se importa la función que traduce los errores de yt_dlp a mensajes para el usuario

# lista de casos conocidos de errores de yt_dlp con la traducción esperada durante las pruebas
CASOS_CONOCIDOS = [
    ("ERROR: [youtube] abc: Private video. Sign in if you've been granted access", "privado"),
    ("ERROR: [youtube] abc: Video unavailable", "disponible"),
    ("ERROR: [youtube] abc: This video has been removed by the uploader", "disponible"),
    ("ERROR: [youtube] abc: Sign in to confirm your age", "edad"),
    ("ERROR: [youtube] abc: Join this channel to get access to members-only content", "miembros"),
    ("ERROR: [youtube] abc: This video is not available in your country", "país"),
    ("ERROR: [youtube] abc: Sign in to confirm you're not a bot", "temporalmente"),
    ("ERROR: [youtube] abc: Premieres in 3 hours", "directo"),
    ("ERROR: [youtube] abc: This live event will begin in 2 hours", "directo"),
    ("ERROR: HTTP Error 429: Too Many Requests", "demasiadas"),
    ("ERROR: Unable to download webpage: getaddrinfo failed", "conexión"),
    ("ERROR: ffmpeg exited with code 1", "ffmpeg"),
    ("ERROR: [youtube] abc: Requested format is not available", "formato"),
]


# se valida que se traduzcan correctamente la lista de errores conocidos
@pytest.mark.parametrize("texto, fragmento", CASOS_CONOCIDOS)
def test_error_conocido(texto, fragmento): assert fragmento in traducir_error(texto).lower()


# se valida que no distinga entre mayúsculas y minúsculas al traducir los errores
def test_no_distingue_mayusculas(): assert "privado" in traducir_error("PRIVATE VIDEO").lower()


# se valida que se traduzcan los errores de yt_dlp que son excepciones
def test_acepta_excepciones_de_yt_dlp():
    error = yt_dlp.utils.DownloadError("ERROR: [youtube] abc: Private video")

    assert "privado" in traducir_error(error).lower()


# se valida que se traduzcan errores desconocidos de yt_dlp a un mensaje para el usuario
def test_error_desconocido_incluye_el_detalle():
    mensaje = traducir_error("ERROR: algo muy raro e inesperado")

    assert "Detalle técnico" in mensaje                    # indica que es el mensaje genérico
    assert "algo muy raro e inesperado" in mensaje         # incluye el texto original del error
    assert "ERROR:" not in mensaje                         # sin el prefijo "ERROR: " de yt-dlp


# se valida que el mensaje de error indique como actualizar la versión de yt-dlp
def test_error_desconocido_sugiere_actualizar(): assert "pip install -U" in traducir_error("ERROR: algo muy raro e inesperado")