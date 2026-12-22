import platform
import subprocess
import cv2
from colorama import init, Fore
from pynput import keyboard
from pynput.keyboard import KeyCode
from camara.Camara import Camara
from utils.Data import Data
from utils.Windows import Windows
from utils.matches import matches

init(autoreset=True)
data = Data()
windows = Windows()

RUTA_FRASES = "dictionary/frases.txt"
RUTA_JSON = "dictionary/dictionary.json"

def bloquear_pantalla():
    """Bloquea el equipo dependiendo del sistema operativo."""
    sistema = platform.system()
    if sistema == "Windows":
        windows.blocked()
    elif sistema == "Darwin":  # macOS
        # Pone en reposo la pantalla inmediatamente (requiere contraseña al despertar)
        subprocess.run(["pmset", "displaysleepnow"])
    else:
        print(f"Bloqueo no soportado para el sistema: {sistema}")

def on_press(key: KeyCode):
    try:
        if key == keyboard.Key.space:
            data.write_txt(RUTA_FRASES, 'a', " ")
        elif hasattr(key, 'char') and key.char is not None:
            data.write_txt(RUTA_FRASES, 'a', key.char)
    except Exception as e:
        print(f"Error al registrar tecla: {e}")

def on_release(key):
    # Verificar coincidencias al presionar Enter o Espacio
    if key in (keyboard.Key.enter, keyboard.Key.space):
        text = data.read_txt(RUTA_FRASES)
        config_json = data.read_json(RUTA_JSON)
        
        if matches(text, config_json.get('dictionary', [])):
            print(Fore.YELLOW + f"Detectamos que quisieron poner: {text}")
            
            # 1. Bloquear pantalla
            bloquear_pantalla()
            
            # 2. Capturar foto con la cámara
            cam = cv2.VideoCapture(0)
            if cam.isOpened():
                camera = Camara(camera=cam, cv2=cv2)
                camera.capture("coffes")
                camera.close()
            else:
                print(Fore.RED + "No se pudo acceder a la cámara.")
                
            # Limpiar archivo antes de salir y detener el listener
            data.write_txt(RUTA_FRASES, 'w', "")
            return False

    # Detener el script y limpiar historial al presionar Esc
    if key == keyboard.Key.esc:
        data.write_txt(RUTA_FRASES, 'w', "")
        print(Fore.CYAN + "Script detenido y registro limpiado.")
        return False

if __name__ == '__main__':
    print(Fore.RED + """
      AAAAA   N   N  TTTTT   III   CCCCC   OOO   FFFFF  FFFFF   EEEEE   SSSSS
      A   A   NN  N    T     I    C       O   O  F      F      E       S
      AAAAA   N N N    T     I    C       O   O  FFFF   FFFF   EEEE    SSSS
      A   A   N  NN    T     I    C       O   O  F      F      E           S
      A   A   N   N    T    III   CCCCC   OOO   F      F      EEEEE   SSSSS
    """)
    print(Fore.GREEN + "                            by Mike (Win/Mac Edition)\n")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
