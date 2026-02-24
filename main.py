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

