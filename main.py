            #1-------------------------------

# import cv2
# 
# # Verificar versión
# print(f"OpenCV versión: {cv2.__version__}")
# 
# # Leer una imagen
# imagen = cv2.imread('tu_imagen.jpg')
# 
# # Mostrar la imagen
# cv2.imshow('Mi Primera Ventana', imagen)
# 
# # Esperar una tecla para cerrar
# cv2.waitKey(0)
# cv2.destroyAllWindows()

            #2-------------------------------

# import cv2
# import numpy as np
# 
# # Cargar imagen
# img = cv2.imread('imagen.jpg')
# 
# # Propiedades de la imagen
# print(f"Dimensiones: {img.shape}")      # (alto, ancho, canales)
# print(f"Altura: {img.shape[0]}")
# print(f"Ancho: {img.shape[1]}")
# print(f"Canales: {img.shape[2]}")       # 3 para RGB/BGR
# print(f"Tipo de dato: {img.dtype}")     # uint8 (0-255)

            #3-------------------------------

# import cv2
# 
# img = cv2.imread('imagen.jpg')
# 
# # Convertir entre espacios de color
# gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# 
# # Mostrar todas
# cv2.imshow('Original (BGR)', img)
# cv2.imshow('Escala de Grises', gris)
# cv2.imshow('HSV', hsv)
# cv2.waitKey(0)

            #4-------------------------------

# import cv2
# 
# img = cv2.imread('imagen.jpg')
# 
# # Obtener valor de un píxel [fila, columna]
# pixel = img[100, 100]
# print(f"Valor BGR en (100,100): {pixel}")
# 
# # Modificar un píxel
# img[100, 100] = [255, 0, 0]  # Azul puro
# 
# # Acceder a regiones (ROI - Region of Interest)
# roi = img[50:150, 50:150]  # Cortar un cuadrado
# img[200:300, 200:300] = roi  # Pegar en otra posición
# 
# cv2.imshow('Modificada', img)
# cv2.waitKey(0)

            #5-------------------------------

# 
# import cv2
# import numpy as np
# 
# # Crear lienzo negro
# lienzo = np.zeros((500, 500, 3), dtype=np.uint8)
# 
# # Dibujar línea
# cv2.line(lienzo, (0,0), (500,500), (255,0,0), 3)
# 
# # Dibujar rectángulo
# cv2.rectangle(lienzo, (50,50), (200,200), (0,255,0), 2)
# 
# # Dibujar círculo
# cv2.circle(lienzo, (300,300), 50, (0,0,255), -1)  # -1 = relleno
# 
# # Dibujar texto
# cv2.putText(lienzo, 'Hola OpenCV!', (50,400), 
#             cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
# 
# cv2.imshow('Dibujo', lienzo)
# cv2.waitKey(0)

            #6-------------------------------

# import cv2
# import numpy as np
# 
# img = cv2.imread('imagen.jpg')
# alto, ancho = img.shape[:2]
# 
# # Redimensionar
# redimensionada = cv2.resize(img, (300, 300))
# 
# # Rotar
# centro = (ancho//2, alto//2)
# matriz_rotacion = cv2.getRotationMatrix2D(centro, 45, 1.0)
# rotada = cv2.warpAffine(img, matriz_rotacion, (ancho, alto))
# 
# # Voltear
# volteada = cv2.flip(img, 1)  # 0=vertical, 1=horizontal, -1=ambas
# 
# # Recortar
# recortada = img[100:400, 100:400]
# 
# cv2.imshow('Original', img)
# cv2.imshow('Rotada 45°', rotada)
# cv2.waitKey(0)

            #7-------------------------------

# import cv2
# import numpy as np
# 
# img = cv2.imread('imagen.jpg')
# 
# # Filtro Gaussiano (elimina ruido)
# gauss = cv2.GaussianBlur(img, (5,5), 0)
# 
# # Filtro Mediana (bueno para ruido "sal y pimienta")
# mediana = cv2.medianBlur(img, 5)
# 
# # Filtro Bilateral (preserva bordes)
# bilateral = cv2.bilateralFilter(img, 9, 75, 75)
# 
# cv2.imshow('Original', img)
# cv2.imshow('Gaussiano', gauss)
# cv2.imshow('Bilateral', bilateral)
# cv2.waitKey(0)

            #8-------------------------------

# import cv2
# 
# img = cv2.imread('imagen.jpg')
# gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 
# # Detección de bordes Canny
# bordes = cv2.Canny(gris, 100, 200)
# 
# # Operadores de Sobel
# sobelx = cv2.Sobel(gris, cv2.CV_64F, 1, 0, ksize=3)
# sobely = cv2.Sobel(gris, cv2.CV_64F, 0, 1, ksize=3)
# 
# cv2.imshow('Bordes Canny', bordes)
# cv2.imshow('Sobel X', sobelx)
# cv2.waitKey(0)

            #9-------------------------------

# import cv2
# 
# img = cv2.imread('imagen.jpg', 0)  # Cargar en escala de grises
# 
# # Umbralización simple
# _, binaria = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
# 
# # Umbralización adaptativa
# adaptativa = cv2.adaptiveThreshold(img, 255, 
#     cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
# 
# cv2.imshow('Original', img)
# cv2.imshow('Binaria', binaria)
# cv2.imshow('Adaptativa', adaptativa)
# cv2.waitKey(0)

            #10-------------------------------

# import cv2
# 
# # Abrir cámara (0 = cámara por defecto)
# cap = cv2.VideoCapture(0)
# 
# if not cap.isOpened():
#     print("Error: No se pudo abrir la cámara")
#     exit()
# 
# while True:
#     # Leer frame
#     ret, frame = cap.read()
#     
#     if not ret:
#         print("Error: No se pudo leer el frame")
#         break
#     
#     # Mostrar frame
#     cv2.imshow('Cámara en Vivo', frame)
#     
#     # Salir con 'q'
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
# 
# # Liberar recursos
# cap.release()
# cv2.destroyAllWindows()

            #11-------------------------------

# import cv2
# 
# cap = cv2.VideoCapture(0)
# 
# # Configurar codec y escritor de video
# fourcc = cv2.VideoWriter_fourcc(*'XVID')
# out = cv2.VideoWriter('grabacion.avi', fourcc, 20.0, (640,480))
# 
# while cap.isOpened():
#     ret, frame = cap.read()
#     if ret:
#         out.write(frame)
#         cv2.imshow('Grabando...', frame)
#         
#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break
#     else:
#         break
# 
# cap.release()
# out.release()
# cv2.destroyAllWindows()

            #12-------------------------------

# import cv2
# 
# # Cargar clasificador pre-entrenado
# cara_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
# )
# 
# img = cv2.imread('personas.jpg')
# gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 
# # Detectar rostros
# rostros = cara_cascade.detectMultiScale(gris, 1.1, 4)
# 
# # Dibujar rectángulos
# for (x, y, w, h) in rostros:
#     cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
# 
# cv2.imshow('Rostros Detectados', img)
# cv2.waitKey(0)

            #13-------------------------------

# import cv2
# 
# cara_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
# )
# 
# cap = cv2.VideoCapture(0)
# 
# while True:
#     ret, frame = cap.read()
#     gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#     
#     rostros = cara_cascade.detectMultiScale(gris, 1.1, 4)
#     
#     for (x, y, w, h) in rostros:
#         cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
#         cv2.putText(frame, 'Rostro', (x, y-10), 
#                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
#     
#     cv2.imshow('Detección de Rostros', frame)
#     
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
# 
# cap.release()
# cv2.destroyAllWindows()

            #14-------------------------------

# import cv2
# import numpy as np
# 
# img = cv2.imread('formas.jpg')
# gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# _, umbral = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)
# 
# # Encontrar contornos
# contornos, jerarquia = cv2.findContours(umbral, 
#     cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
# 
# # Dibujar contornos
# cv2.drawContours(img, contornos, -1, (0, 255, 0), 2)
# 
# cv2.imshow('Contornos', img)
# cv2.waitKey(0)

            #14-------------------------------


# import cv2
# import numpy as np
# 
# img = cv2.imread('texto.jpg', 0)
# _, binaria = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
# 
# # Kernel (elemento estructurante)
# kernel = np.ones((5,5), np.uint8)
# 
# # Erosión (adelgaza)
# erosion = cv2.erode(binaria, kernel, iterations=1)
# 
# # Dilatación (engrosa)
# dilatacion = cv2.dilate(binaria, kernel, iterations=1)
# 
# # Apertura (elimina ruido pequeño)
# apertura = cv2.morphologyEx(binaria, cv2.MORPH_OPEN, kernel)
# 
# # Cierre (rellena huecos pequeños)
# cierre = cv2.morphologyEx(binaria, cv2.MORPH_CLOSE, kernel)
# 
# cv2.imshow('Original', binaria)
# cv2.imshow('Apertura', apertura)
# cv2.waitKey(0)

            #15-------------------------------

# import cv2
# import numpy as np
# import requests
# 
# # URL de IP Webcam (cambia la IP por la tuya)
# url = "http://192.168.1.64:8080"
# 
# # URL del stream de video
# video_url = f"{url}/video"
# 
# def conectar_ip_webcam():
#     """Conecta a IP Webcam y muestra el video"""
#     
#     # Abrir stream de video
#     cap = cv2.VideoCapture(video_url)
#     
#     if not cap.isOpened():
#         print("❌ Error: No se pudo conectar a IP Webcam")
#         print(f"Verifica que la URL sea correcta: {video_url}")
#         return
#     
#     print("✅ Conectado! Presiona 'q' para salir")
#     
#     while True:
#         ret, frame = cap.read()
#         
#         if not ret:
#             print("❌ Error al leer frame")
#             break
#         
#         # Mostrar video
#         cv2.imshow('IP Webcam - Celular', frame)
#         
#         # Salir con 'q'
#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break
#     
#     cap.release()
#     cv2.destroyAllWindows()
# 
# # Ejecutar
# conectar_ip_webcam()

            #16-------------------------------

# import cv2
# import requests
# import numpy as np
# 
# class IPWebcamController:
#     def __init__(self, ip, port=8080):
#         self.base_url = f"http://{ip}:{port}"
#         self.video_url = f"{self.base_url}/video"
#         self.cap = None
#         
#     def conectar(self):
#         """Inicia la conexión de video"""
#         self.cap = cv2.VideoCapture(self.video_url)
#         return self.cap.isOpened()
#     
#     def obtener_frame(self):
#         """Obtiene un frame del video"""
#         if self.cap:
#             ret, frame = self.cap.read()
#             if ret:
#                 return frame
#         return None
#     
#     def liberar(self):
#         """Libera recursos"""
#         if self.cap:
#             self.cap.release()
#         cv2.destroyAllWindows()
#     
#     # ===== CONTROLES DE LA CÁMARA =====
#     
#     def enfocar(self):
#         """Activa el enfoque automático"""
#         requests.get(f"{self.base_url}/focus")
#     
#     def flash_on(self):
#         """Enciende el flash"""
#         requests.get(f"{self.base_url}/enabletorch")
#     
#     def flash_off(self):
#         """Apaga el flash"""
#         requests.get(f"{self.base_url}/disabletorch")
#     
#     def cambiar_camara(self):
#         """Cambia entre cámara frontal y trasera"""
#         requests.get(f"{self.base_url}/switch_camera")
#     
#     def zoom(self, nivel):
#         """Ajusta el zoom (0-100)"""
#         requests.get(f"{self.base_url}/zoom", params={"level": nivel})
#     
#     def tomar_foto(self):
#         """Captura una foto y la guarda"""
#         frame = self.obtener_frame()
#         if frame is not None:
#             cv2.imwrite('foto_celular.jpg', frame)
#             print("📸 Foto guardada como 'foto_celular.jpg'")
#             return frame
#         return None
# 
# # ===== USO =====
# 
# # Crear controlador (cambia la IP por la tuya)
# camara = IPWebcamController("192.168.1.64", 8080)
# 
# # Conectar
# if camara.conectar():
#     print("✅ Cámara conectada!")
#     
#     while True:
#         frame = camara.obtener_frame()
#         
#         if frame is None:
#             break
#         
#         # Mostrar información en pantalla
#         cv2.putText(frame, "IP Webcam - Celular", (10, 30),
#                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#         
#         cv2.imshow('Celular como Webcam', frame)
#         
#         key = cv2.waitKey(1) & 0xFF
#         
#         if key == ord('q'):
#             break
#         elif key == ord('f'):
#             camara.flash_on()
#             print("💡 Flash encendido")
#         elif key == ord('g'):
#             camara.flash_off()
#             print("💡 Flash apagado")
#         elif key == ord('c'):
#             camara.cambiar_camara()
#             print("🔄 Cambiando cámara...")
#         elif key == ord('p'):
#             camara.tomar_foto()
#     
#     camara.liberar()
# else:
#     print("❌ No se pudo conectar")

            #17-------------------------------

# import cv2
# import requests
# import numpy as np
# 
# class CelularVision:
#     def __init__(self, ip="192.168.1.64", port=8080):
#         self.url = f"http://{ip}:{port}/video"
#         self.cap = cv2.VideoCapture(self.url)
#         
#         # Cargar clasificador de rostros
#         self.cara_cascade = cv2.CascadeClassifier(
#             cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
#         )
#         
#         # Contadores
#         self.total_rostros = 0
#         self.frame_count = 0
#     
#     def detectar_rostros(self, frame):
#         """Detecta rostros en el frame"""
#         gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#         
#         rostros = self.cara_cascade.detectMultiScale(
#             gris, 
#             scaleFactor=1.1, 
#             minNeighbors=5,
#             minSize=(100, 100)
#         )
#         
#         # Dibujar rectángulos
#         for (x, y, w, h) in rostros:
#             cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
#             cv2.putText(frame, 'Rostro', (x, y-10),
#                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
#         
#         return frame, len(rostros)
#     
#     def aplicar_filtros(self, frame, modo):
#         """Aplica diferentes filtros"""
#         if modo == 'gris':
#             return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#         elif modo == 'borroso':
#             return cv2.GaussianBlur(frame, (15, 15), 0)
#         elif modo == 'bordes':
#             gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#             return cv2.Canny(gris, 100, 200)
#         elif modo == 'negativo':
#             return cv2.bitwise_not(frame)
#         return frame
#     
#     def ejecutar(self):
#         """Loop principal"""
#         if not self.cap.isOpened():
#             print("❌ Error: No se pudo conectar al celular")
#             print(f"Verifica: {self.url}")
#             return
#         
#         print("=" * 50)
#         print("📱 CONTROLES:")
#         print("  Q - Salir")
#         print("  R - Detectar rostros ON/OFF")
#         print("  F - Cambiar filtro (Normal -> Gris -> Borroso -> Bordes -> Negativo)")
#         print("  S - Guardar screenshot")
#         print("=" * 50)
#         
#         modo_filtro = 0
#         detectar_rostros = False
#         filtros = ['normal', 'gris', 'borroso', 'bordes', 'negativo']
#         
#         while True:
#             ret, frame = self.cap.read()
#             
#             if not ret:
#                 print("❌ Conexión perdida")
#                 break
#             
#             self.frame_count += 1
#             frame_procesado = frame.copy()
#             
#             # Aplicar filtro seleccionado
#             filtro_actual = filtros[modo_filtro]
#             if filtro_actual != 'normal':
#                 frame_procesado = self.aplicar_filtros(frame_procesado, filtro_actual)
#             
#             # Detectar rostros si está activado
#             if detectar_rostros:
#                 if filtro_actual == 'gris':
#                     temp = cv2.cvtColor(frame_procesado, cv2.COLOR_GRAY2BGR)
#                     frame_procesado, num = self.detectar_rostros(temp)
#                 else:
#                     frame_procesado, num = self.detectar_rostros(frame_procesado)
#                 
#                 self.total_rostros = num
#             
#             # Información en pantalla
#             info_textos = [
#                 f"Modo: {filtro_actual.upper()}",
#                 f"Rostros: {self.total_rostros}",
#                 f"Resolucion: {frame.shape[1]}x{frame.shape[0]}",
#                 "Detectar Rostros: ON" if detectar_rostros else "Detectar Rostros: OFF"
#             ]
#             
#             y_pos = 30
#             for texto in info_textos:
#                 cv2.putText(frame_procesado, texto, (10, y_pos),
#                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
#                 y_pos += 30
#             
#             cv2.imshow('Vision por Computadora - Celular', frame_procesado)
#             
#             key = cv2.waitKey(1) & 0xFF
#             
#             if key == ord('q'):
#                 break
#             elif key == ord('r'):
#                 detectar_rostros = not detectar_rostros
#                 print(f"🔍 Detección de rostros: {'ON' if detectar_rostros else 'OFF'}")
#             elif key == ord('f'):
#                 modo_filtro = (modo_filtro + 1) % len(filtros)
#                 print(f"🎨 Filtro: {filtros[modo_filtro]}")
#             elif key == ord('s'):
#                 nombre = f"screenshot_{self.frame_count}.jpg"
#                 cv2.imwrite(nombre, frame)
#                 print(f"📸 Guardado: {nombre}")
#         
#         self.cap.release()
#         cv2.destroyAllWindows()
#         print("👋 Programa terminado")
# 
# # ===== EJECUTAR =====
# if __name__ == "__main__":
#     # Cambia la IP por la que te muestre IP Webcam
#     vision = CelularVision(ip="192.168.1.64", port=8080)
#     vision.ejecutar()

            #18-------------------------------

# import numpy as np
# import cv2
# import socket
# 
# def diagnosticar_conexion(ip, port=8080):
#     """Diagnostica problemas de conexión"""
#     
#     print("=" * 50)
#     print("🔧 DIAGNÓSTICO DE CONEXIÓN")
#     print("=" * 50)
#     
#     # 1. Verificar IP
#     print(f"\n1. Verificando IP: {ip}:{port}")
#     try:
#         sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         sock.settimeout(5)
#         resultado = sock.connect_ex((ip, port))
#         
#         if resultado == 0:
#             print("   ✅ Puerto abierto - IP Webcam está respondiendo")
#         else:
#             print(f"   ❌ Puerto cerrado (código: {resultado})")
#             print("   💡 Verifica que:")
#             print("      - La app IP Webcam está ejecutándose")
#             print("      - El celular y PC están en la misma red WiFi")
#             print("      - La IP y puerto son correctos")
#         sock.close()
#     except Exception as e:
#         print(f"   ❌ Error: {e}")
#     
#     # 2. Probar conexión de video
#     print(f"\n2. Probando stream de video...")
#     url = f"http://{ip}:{port}/video"
#     cap = cv2.VideoCapture(url)
#     
#     if cap.isOpened():
#         ret, frame = cap.read()
#         if ret:
#             print(f"   ✅ Video conectado! Resolución: {frame.shape}")
#         else:
#             print("   ⚠️ Conectado pero no recibe frames")
#         cap.release()
#     else:
#         print("   ❌ No se pudo abrir el stream de video")
#     
#     # 3. Probar foto estática
#     print(f"\n3. Probando captura de foto...")
#     try:
#         import requests
#         shot_url = f"http://{ip}:{port}/shot.jpg"
#         response = requests.get(shot_url, timeout=5)
#         
#         if response.status_code == 200:
#             img_array = np.array(bytearray(response.content), dtype=np.uint8)
#             img = cv2.imdecode(img_array, -1)
#             print(f"   ✅ Foto capturada! Tamaño: {img.shape}")
#         else:
#             print(f"   ❌ Error HTTP: {response.status_code}")
#     except Exception as e:
#         print(f"   ❌ Error: {e}")
#     
#     print("\n" + "=" * 50)
# 
# # Ejecutar diagnóstico
# diagnosticar_conexion("192.168.1.64", 8080)

            #17-------------------------------

