from kickapi import KickAPI
import ffmpeg
import re
# Create an instance of KickAPI
kick_api = KickAPI()

def limpiar_nombre_archivo(nombre):
    """
    Limpia el nombre del archivo removiendo caracteres no válidos.
    """
    # Reemplaza caracteres no válidos por guiones bajos
    nombre_limpio = re.sub(r'[<>:"/\\|?*]', '_', nombre)
    # Limita la longitud del nombre
    return nombre_limpio[:200]

def formato_duracion(milisegundos):
    """
    Convierte milisegundos a formato HH:MM:SS
    """
    segundos_totales = milisegundos // 1000
    horas = segundos_totales // 3600
    minutos = (segundos_totales % 3600) // 60
    segundos = segundos_totales % 60
    return f"{horas:02d}:{minutos:02d}:{segundos:02d}"

def obtener_vods(username):
    """
    Obtiene los vods de un canal y muestra una lista de los vods disponibles para descargar.
    """
    i= 0
    channel = kick_api.channel(username)
    print ("Mostrando VODs de ", username, ":")
    print ("Selecciona el VOD que quieres descargar:")
    print ("-" * 30)

    for video in channel.videos[:5]:
        print(i, "-", video.title, "| Duración:", formato_duracion(video.duration))
        i += 1
        
    print ("-" * 30)
    seleccion = int(input("Selecciona el VOD que quieres descargar: "))
    print ("-" * 30)

    print ("Selecciona la calidad del VOD que quieres descargar:")
    print ("1 - 1080p")
    print ("2 - 720p")
    print ("3 - 480p")
    print ("4 - 360p")
    print ("5 - 160p")


    calidad = int(input("Selecciona la calidad del vod que quieres descargar: "))

    # Diccionario para mapear la opción de calidad al string correspondiente
    calidades = {
        1: "1080p60",
        2: "720p60",
        3: "480p30",
        4: "360p30",
        5: "160p30"
    }
    
    # Obtener el video seleccionado
    video_seleccionado = channel.videos[seleccion]
    stream_url_base = video_seleccionado.stream

    # Reemplazamos 'master.m3u8' por la calidad seleccionada y 'playlist.m3u8'
    if "hls/master.m3u8" in stream_url_base and calidad in calidades:
        stream_url = stream_url_base.replace("hls/master.m3u8", f"hls/{calidades[calidad]}/playlist.m3u8")
    else:
        print("No se pudo construir la URL de la calidad seleccionada, usando la original.")
        stream_url = stream_url_base

    print ("-" * 30)

    # Retornar la URL del stream, el título del video y la calidad
    return stream_url, video_seleccionado.title, calidades[calidad]
    
def descargar_vod(stream_url, titulo, calidad):
    """
    Descarga un VOD usando ffmpeg, copiando el stream directamente a un archivo mp4.
    El nombre del archivo incluye el título del stream y la calidad.
    """
    # Crear nombre de archivo con el título y la calidad
    nombre_limpio = limpiar_nombre_archivo(titulo)
    salida = f"{nombre_limpio}_{calidad}.mp4"
    
    try:
        (
            ffmpeg
            .input(stream_url)
            .output(salida, c='copy')
            .run(overwrite_output=True)
        )
        print(f"Descarga completada: {salida}")
    except Exception as e:
        print(f"Error al descargar el VOD: {e}")

def main():
    stream_url, titulo, calidad = obtener_vods("mernuel")
    descargar_vod(stream_url, titulo, calidad)

if __name__ == "__main__":
    main()
    
  