
import shutil
from pathlib import Path

def organizar_archivos():
    descargas = Path.home() / "Downloads"
    if not descargas.exists():
        print("La carpeta Descargas no existe.")
        return

    categorias = {
        "Imagenes": [".jpg",".heic",".avif",".jpeg", ".png", ".gif", ".webp", ".svg"],
        "Documentos": [".pdf", ".doc", ".docx", ".txt", ".md", ".rtf"],
        "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
        "Audio": [".mp3", ".wav", ".flac", ".ogg"],
        "Archivos": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Codigo": [".py", ".js", ".ts", ".jsx", ".tsx", ".html", ".css", ".json", ".sql"],
        "Datos": [".csv", ".xlsx", ".xls", ".xml"],
    }

    movidos = 0
    for archivo in descargas.iterdir():
        if archivo.is_file():
            ext = archivo.suffix.lower()
            for categoria, extensiones in categorias.items():
                if ext in extensiones:
                    destino = descargas / categoria
                    destino.mkdir(exist_ok=True)
                    try:
                        shutil.move(str(archivo), str(destino / archivo.name))
                        print(f"  {archivo.name} → {categoria}/")
                        movidos += 1
                    except Exception as e:
                        print(f"  Error al mover {archivo.name}: {e}")
                    break

    print(f"\n¡Listo! Se organizaron {movidos} archivos.")

if __name__ == "__main__":
    organizar_archivos()