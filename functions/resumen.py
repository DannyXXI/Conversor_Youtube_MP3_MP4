import os    # libreria para trabajar con rutas y archivos


# función para formatear la duración del archivo de segundos a HH:MM:SS o MM:SS
def formatear_duracion(segundos) -> str:
    if not segundos: return "desconocida"  # si se desconoce la duracion, se devuelve un mensaje de error
    
    horas, resto = divmod(int(segundos), 3600) # se obtiene el número de horas y el resto de segundos
    
    minutos, segundos = divmod(resto, 60)      # se obtiene el número de minutos y segundos
    
    if horas: return f"{horas}:{minutos:02d}:{segundos:02d}"  # si hay horas, se devuelve el formato HH:MM:SS
    
    return f"{minutos}:{segundos:02d}" # si no hay horas, se devuelve el formato MM:SS


# función para formatear el tamaño del archivo de bytes a MiB o GiB
def formatear_tamano(bytes) -> str:
    mib = bytes / (1024 * 1024) # se convierte los bytes a MiB
    
    if mib < 1024: return f"{mib:.1f} MiB"  # si es menor a 1024 MiB, se devuelve ese tamaño en MiB
    
    return f"{mib / 1024:.2f} GiB"          # si es mayor a 1024 MiB, se devuelve ese tamaño en GiB


# función para mostrar los datos del archivo descargado
def mostrar_resumen(archivo_resultante, carpeta, nombre, formato, calidad):
    ruta = os.path.join(carpeta, f"{nombre}.{formato}") # se obtiene la ruta completa del archivo resultante
    
    calidad_archivo = f"{calidad}p" if formato == "mp4" else f"{calidad} kbps" # se obtiene la calidad según el formato

    # se obtiene la información del archivo descargado
    print("\nDescarga completada")
    print(f"  Título:   {archivo_resultante.get('title', 'desconocido')}")
    print(f"  Duración: {formatear_duracion(archivo_resultante.get('duration'))}")
    print(f"  Calidad:  {calidad_archivo}")
    if os.path.exists(ruta): print(f"  Tamaño:   {formatear_tamano(os.path.getsize(ruta))}")
    print(f"  Archivo:  {ruta}")










