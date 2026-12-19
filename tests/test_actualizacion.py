from datetime import date, timedelta   # librería para trabajar con fechas
import pytest                          # librería para ejecutar las pruebas

from functions.actualizacion import (  # se importa el modulo completo (necesario para sustituir date.today() en las pruebas)
    DIAS_MAXIMOS,
    COMANDO_ACTUALIZAR,
    fecha_de_version,
    dias_de_antiguedad,
    mensaje_de_aviso,
)


# se valida que se obtenga la fecha correcta de una versión de yt-dlp
@pytest.mark.parametrize("version, esperada", [
    ("2025.01.15", date(2025, 1, 15)),
    ("2025.01.15.232754", date(2025, 1, 15)),   # versión nightly: se ignora la parte final
    ("2025.1.5", date(2025, 1, 5)),             # sin ceros delante
])
def test_fecha_de_version(version, esperada): assert fecha_de_version(version) == esperada


# se valida que se obtenga la fecha incorrecta de una versión de yt-dlp
@pytest.mark.parametrize("version", ["", "abc", "2025.13.40", "2025.01", "1.2"])
def test_fecha_de_version_invalida(version): assert fecha_de_version(version) is None


# se valida la obtención correcta de dias de antiguedad de una versión de yt-dlp
def test_dias_de_antiguedad(): assert dias_de_antiguedad("2025.01.01", hoy=date(2025, 1, 31)) == 30


# se valida la obtención incorrecta de dias de antiguedad de una versión de yt-dlp
def test_dias_de_antiguedad_version_invalida(): assert dias_de_antiguedad("abc") is None


# se valida la comprobación del mensaje de aviso al no pasarse de los días requeridos (si no se muestra)
def test_sin_aviso_en_el_limite():
    hoy = date(2025, 1, 1) + timedelta(days=DIAS_MAXIMOS)

    assert mensaje_de_aviso("2025.01.01", hoy) is None


# se valida la comprobación del mensaje de aviso al pasarse de los días requeridos (se muestra)
def test_aviso_por_encima_del_limite():
    hoy = date(2025, 1, 1) + timedelta(days=DIAS_MAXIMOS + 1)

    mensaje = mensaje_de_aviso("2025.01.01", hoy)

    assert "2025.01.01" in mensaje
    assert COMANDO_ACTUALIZAR in mensaje


# se valida si no se pudo interpretar la versión
def test_sin_aviso_con_version_invalida(): assert mensaje_de_aviso("abc") is None









