import os       # librería para trabajar con rutas y archivos
import pytest   # librería para ejecutar las pruebas

from functions.resumen import formatear_duracion, formatear_tamano, mostrar_resumen  # modulo completo


# se valida si se formatea correctamente la duración a segundos, minutos y horas según el caso
@pytest.mark.parametrize("segundos, esperado", [
    (None, "desconocida"),    # no se conoce la duración
    (0, "desconocida"),       # duración cero (se trata como desconocida)
    (59, "0:59"),             # menos de un minuto
    (65, "1:05"),             # los segundos llevan un cero delante si son menos de 10
    (155.7, "2:35"),          # los decimales se descartan
    (3600, "1:00:00"),        # justo una hora
    (3661, "1:01:01"),        # con horas se usa el formato H:MM:SS
])
def test_formatear_duracion(segundos, esperado): assert formatear_duracion(segundos) == esperado


# se valida si se formatea correctamente el tamaño a MiB y GiB según el caso
@pytest.mark.parametrize("num_bytes, esperado", [
    (0, "0.0 MiB"),
    (1024 * 1024, "1.0 MiB"),
    (5 * 1024 * 1024, "5.0 MiB"),
    (1023 * 1024 ** 2, "1023.0 MiB"),   # justo por debajo del límite de 1024 MiB
    (1024 ** 3, "1.00 GiB"),            # justo 1 GiB: se pasa a GiB
    (1536 * 1024 ** 2, "1.50 GiB"),
])
def test_formatear_tamano(num_bytes, esperado): assert formatear_tamano(num_bytes) == esperado


# se valida que se muestre correctamente el resumen de descarga con los datos proporcionados para MP3
def test_resumen_mp3(tmp_path, capsys):
    # se crea un archivo de 2 MiB en la carpeta temporal para que el resumen pueda medir su tamaño
    (tmp_path / "tema.mp3").write_bytes(b"0" * 2 * 1024 * 1024)
    info = {"title": "Mi canción", "duration": 125}

    mostrar_resumen(info, str(tmp_path), "tema", "mp3", 192)

    salida = capsys.readouterr().out
    assert "Mi canción" in salida
    assert "2:05" in salida                                   # 125 segundos
    assert "192 kbps" in salida                               # en MP3 la calidad se muestra en kbps
    assert "2.0 MiB" in salida
    assert os.path.join(str(tmp_path), "tema.mp3") in salida  # ruta completa del archivo


# se valida que se muestre correctamente el resumen de descarga con los datos proporcionados para MP4
def test_resumen_mp4(tmp_path, capsys):
    (tmp_path / "video.mp4").write_bytes(b"0" * 1024 * 1024)
    info = {"title": "Mi vídeo", "duration": 60}

    mostrar_resumen(info, str(tmp_path), "video", "mp4", 1080)

    assert "1080p" in capsys.readouterr().out                 # en MP4 la calidad se muestra en p


# se valida que no muestre el tamaño si no existe el archivo descargado
def test_resumen_sin_archivo_no_muestra_tamano(tmp_path, capsys):
    info = {"title": "Mi vídeo", "duration": 60}

    mostrar_resumen(info, str(tmp_path), "no_existe", "mp4", 720)

    assert "Tamaño" not in capsys.readouterr().out


# se valida que se muestre los valores por defecto si el archivo descargado no tiene titulo ni duración
def test_resumen_sin_titulo_ni_duracion(tmp_path, capsys):
    mostrar_resumen({}, str(tmp_path), "no_existe", "mp3", 128)

    salida = capsys.readouterr().out
    assert "desconocido" in salida      # título por defecto
    assert "desconocida" in salida      # duración por defecto