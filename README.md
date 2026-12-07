# Conversor de YouTube a MP3/MP4

Aplicación de consola en **Python** para descargar vídeos de YouTube y convertirlos a **MP3** o **MP4**.

## 📌 Descripción

Este proyecto permite:

- 🔗 Indicar la URL de un vídeo de YouTube.
- 🔍 Comprobar el vídeo antes de descargarlo: se rechazan los directos, los vídeos privados, eliminados o solo para miembros, y se vuelve a pedir la URL.
- 🎞️ Elegir el formato de salida: MP3 (audio) o MP4 (vídeo).
- 🎚️ Escoger la calidad: resolución exacta en MP4 y tasa de bits en MP3.
- 📂 Indicar la carpeta de destino y el nombre del archivo resultante.
- ✅ Validar cada dato introducido y volver a pedirlo si no es correcto.
- ♻️ Preguntar qué hacer si ya existe un archivo con ese nombre (sobrescribir, cambiar el nombre o cancelar).
- 📊 Mostrar el progreso de la descarga y un resumen final del archivo.
- 💬 Mostrar mensajes de error claros en español.

Este proyecto está pensado como una herramienta de aprendizaje sobre el uso de librerías externas, validación de datos y gestión de errores en Python.

## 🛠️ Tecnologías utilizadas

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  &nbsp;&nbsp;
  <img src="https://img.shields.io/badge/yt--dlp-FF0000?style=for-the-badge&logo=youtube&logoColor=white" />
  &nbsp;&nbsp;
  <img src="https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white" />
  &nbsp;&nbsp;
  <img src="https://img.shields.io/badge/Deno-000000?style=for-the-badge&logo=deno&logoColor=white" />
  &nbsp;&nbsp;
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" />
  &nbsp;&nbsp;
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</p>

## 🎯 Objetivo

El objetivo principal de este proyecto es aprender a:

- Usar librerías externas como `yt-dlp` desde Python.
- Validar los datos introducidos por el usuario.
- Gestionar errores y mostrar mensajes personalizados.
- Organizar un proyecto en módulos y trabajar con ramas en Git.

## ⚙️ Requisitos

Antes de ejecutar el proyecto necesitas:

- Python **3.10 o superior**.
- Conexión a Internet.
- Las dependencias del proyecto, que se instalarán dentro del entorno virtual.

No necesitas instalar **ffmpeg** ni **Deno** en el sistema ya que ambos se instalan dentro del entorno virtual.

## 📦 Instalación

1. Clona el repositorio.

2. Crea y activa un entorno virtual:
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

Utiliza este comando desde la raíz del proyecto, con el entorno virtual activado:
```bash
python main.py
```

El programa te pedirá, en este orden:

```
Introduce la URL de YouTube: https://youtu.be/xxxxxxxxxxx

  Comprobando el vídeo...

Indica el formato (mp3/mp4): mp4

Calidades disponibles:
  360p | 480p | 720p (HD) | 1080p (Full HD) | 1440p (2K) | 2160p (4K)
Indica la calidad: 1080

Introduce la ruta de destino: C:\Descargas

Introduce el nombre del archivo resultante (sin extensión): cancion01

  Descargando vídeo: 100.0%
  Descargando audio: 100.0%
  Uniendo vídeo y audio...

Descarga completada
  Título:   Nombre del vídeo
  Duración: 3:29
  Calidad:  1080p
  Tamaño:   84.1 MiB
  Archivo:  C:\Descargas\cancion01.mp4
```
## ✅ Validaciones

Si algún dato no cumple los requisitos, se muestra un mensaje de error y se vuelve a pedir **solo ese dato**.

| Dato | Requisito |
|------|-----------|
| **URL** | Debe ser de YouTube (`youtube.com`, `youtu.be`, `music.youtube.com`...) y el vídeo debe poder descargarse: no puede ser privado, eliminado, solo para miembros ni un directo en curso o estreno programado. |
| **Formato** | Exactamente `mp3` o `mp4`. |
| **Calidad** | MP4: `360`, `480`, `720`, `1080`, `1440` o `2160` (p). MP3: `96`, `128`, `192`, `256` o `320` (kbps). |
| **Carpeta** | Debe existir y tener permisos de escritura. |
| **Nombre** | Sin extensión, sin puntos ni espacios, sin caracteres especiales (`\ / : * ? " < > \|`) y con un máximo de 20 caracteres. |

## ♻️ Si el archivo ya existe

Si en la carpeta de destino ya hay un archivo con ese nombre y formato, el programa pregunta qué hacer:

- **S**: sobrescribirlo.
- **N**: escribir un nombre nuevo.
- **C**: cancelar la operación.


## 📁 Estructura del proyecto

```
.
├── functions/
│   ├── __init__.py
│   ├── descarga.py          # descarga y conversión a MP4 y MP3
│   ├── entrada.py           # petición de datos por consola
│   ├── errores.py           # mensajes de error personalizados
│   ├── principal.py         # flujo principal del programa
│   ├── resumen.py           # resumen final de la descarga
│   └── validaciones.py      # reglas de validación de los datos
├── main.py                  # punto de entrada de la aplicación
├── requirements.txt         # dependencias del proyecto
├── LICENSE                  # licencia de uso
├── README.md                # este archivo
└── .gitignore               # archivos ignorados por Git
```


## 🚀 Próximas mejoras

- Volver a pedir la calidad, mostrando solo las disponibles, si el vídeo no tiene la elegida.
- Metadatos (título, artista y carátula) en los archivos MP3.
- Interfaz gráfica.

## 📄 Licencia

Este proyecto es de uso **exclusivamente educativo** y no se permite su modificación. Para cualquier otro uso, es necesario contactar con el autor.

## 👨‍💻 Autor

Proyecto desarrollado por **Daniel Requejo Expósito** ([@DannyXXI](https://github.com/DannyXXI)).