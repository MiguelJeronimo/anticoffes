import time
from datetime import datetime

class Camara:
    def __init__(self, camera, cv2):
        self.camera = camera
        self.cv2 = cv2

    def capture(self, name="captura"):
        if not self.camera.isOpened():
            print("No se puede acceder a la cámara.")
            return False

        # Pequeña pausa y lectura de frames de calentamiento para ajustar la luz
        time.sleep(0.5)
        for _ in range(5):
            self.camera.read()

        # Capturar el frame definitivo
        ret, frame = self.camera.read()
        
        if ret:
            # Agrega fecha y hora para no sobrescribir fotos anteriores
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{name}_{timestamp}.jpg"
            
            self.cv2.imwrite(filename, frame)
            print(f"Foto guardada silenciosamente como '{filename}'")
            return True
        else:
            print("Error al capturar la imagen.")
            return False

    def close(self):
        # Libera el hardware de la cámara (apaga el LED verde en Mac/PC)
        if self.camera.isOpened():
            self.camera.release()
        self.cv2.destroyAllWindows()
