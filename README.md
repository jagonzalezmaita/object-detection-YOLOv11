# 🧠 Object Detection con YOLOv11 y Python 3.13

Este proyecto implementa un **prototipo de detección de objetos** utilizando el modelo **Ultralytics YOLOv11**, integrando detección en imágenes, videos y flujos en tiempo real.  
El sistema está desarrollado en **Python 3.13**, con una arquitectura modular y soporte para entorno virtual, logging centralizado, manejo de excepciones y configuración mediante variables de entorno.


## 🚀 Características principales

- [Detección de objetos](https://docs.ultralytics.com/tasks/detect/) mediante modelos **YOLOv11 ([n](https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11n.pt), [s](https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11s.pt), [m](https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11m.pt), [l](https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11l.pt), [x](https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11x.pt))**.
- Compatibilidad con imágenes y videos locales, cámara o enlace de YouTube.
- Sistema de **logging** configurable.
- Configuración mediante `.env` (usando **pydantic-settings**).
- Arquitectura modular (`config`, `core`, `data`, `models`).
- Soporte de formatos de imagen y video estándar (BMP, JPG, PNG, MP4, AVI, MOV, etc.).


## 📂 Estructura del proyecto
```bash
📦object-detection
┣ 📂app
┃ ┣ 📂config
┃ ┃ ┣ 📜logger.py               # Configuración centralizada del logging
┃ ┃ ┣ 📜settings.py             # Configuración basada en .env (Pydantic Settings)
┃ ┗ 📜main.py                   # Punto de entrada principal
┣ 📂core
┃ ┣ 📜exceptions.py             # Excepciones personalizadas
┃ ┣ 📜file_manager.py           # Gestión de archivos de entrada/salida
┃ ┣ 📜object_detector.py        # Lógica principal de detección con YOLOv11
┣ 📂data
┃ ┣ 📂camera_capture            # Capturas de cámara en tiempo real
┃ ┣ 📂images                    # Imágenes locales
┃ ┣ 📂videos                    # Videos locales
┃ ┗ 📂output_youtube            # Descargas desde YouTube (usando pytubefix)
┣ 📂logs
┃ ┗ 📜object_detection.log      # Registro de eventos y detecciones
┣ 📂models                      # Modelos pre-entrenados YOLOv11
┃ ┣ 📜yolo11n.pt
┃ ┣ 📜yolo11s.pt
┃ ┣ 📜yolo11m.pt
┃ ┣ 📜yolo11l.pt
┃ ┗ 📜yolo11x.pt 
┣ 📂tests                       # Contiene los tests con pytest
┃ ┣ 📜conftest.py
┃ ┣ 📜test_file_manager.py
┃ ┣ 📜test_main.py
┃ ┣ 📜test_object_detector.py
┃ ┗ 📜test_settings.py
┣ 📜.env                        # Variables de entorno
┣ 📜requirements.txt            # Dependencias del entorno virtual
┣ 📜README.md                   
┗ 📜.gitignore
```


## Requerimientos principales

* Python 3.13.0
* Ultralytics >=8.3.219
* PyTorch >=2.9.0
* OpenCV >=4.12.0.88
* Pydantic y Pydantic Settings
* pytubefix (para descargas de video de YouTube)
* pytest y pytest-cov


## 🛠️ Instalación y Ejecución
```bash
# 1. Clonar repositorio
git clone https://github.com/jagonzalezmaita/object-detection-YOLOv11.git
cd object-detection-YOLOv11


# 2. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar
# Procesar todos los elementos al usar --mode por default="all"
python -m app.main

# Procesar todos los elementos al usar --mode="all"
python -m app.main --mode all

# Procesar imágenes locales
python -m app.main --mode images

# Procesar videos locales
python -m app.main --mode videos

# Procesar video de YouTube
python -m app.main --mode youtube

# Procesar cámara en tiempo real
python -m app.main --mode camera

# 5. Tests
# --cov=core --cov=app mide cobertura de tus módulos principales.
# --cov-report=term-missing muestra las líneas no cubiertas.
python -m pytest -v --cov=core --cov=app --cov-report=term-missing

```

## Sobre YOLOv11

[Ultralytics](https://www.ultralytics.com) YOLO11 es la última evolución del modelo YOLO (You Only Look Once), diseñado para detección y segmentación en tiempo real.
Entrenado sobre el conjunto de datos [COCO](https://cocodataset.org/), reconoce 80 clases de objetos con alta precisión y rendimiento en múltiples plataformas (CPU, GPU, TensorRT, ONNX).

| Modelo  | Tamaño (px) | mAPval (50-95) | CPU (ms)    | GPU T4 (ms) | Parámetros (M) | FLOPs (B) |
| ------- | ----------- | -------------- | ----------- | ----------- | -------------- | --------- |
| YOLO11n | 640         | 39.5           | 56.1 ± 0.8  | 1.5 ± 0.0   | 2.6            | 6.5       |
| YOLO11s | 640         | 47.0           | 90.0 ± 1.2  | 2.5 ± 0.0   | 9.4            | 21.5      |
| YOLO11m | 640         | 51.5           | 183.2 ± 2.0 | 4.7 ± 0.1   | 20.1           | 68.0      |
| YOLO11l | 640         | 53.4           | 238.6 ± 1.4 | 6.2 ± 0.1   | 25.3           | 86.9      |
| YOLO11x | 640         | 54.7           | 462.8 ± 6.7 | 11.3 ± 0.2  | 56.9           | 194.9     |

> Modelos entrenados sobre COCO val2017. Rendimiento reproducible con yolo val detect data=coco.yaml device=0.

> [Documentación Ultralytics YOLO](https://docs.ultralytics.com/)
> [Repositorio Github](https://github.com/ultralytics/ultralytics)

### Classes
```bash
  0: person
  1: bicycle
  2: car
  3: motorcycle
  4: airplane
  5: bus
  6: train
  7: truck
  8: boat
  9: traffic light
  10: fire hydrant
  11: stop sign
  12: parking meter
  13: bench
  14: bird
  15: cat
  16: dog
  17: horse
  18: sheep
  19: cow
  20: elephant
  21: bear
  22: zebra
  23: giraffe
  24: backpack
  25: umbrella
  26: handbag
  27: tie
  28: suitcase
  29: frisbee
  30: skis
  31: snowboard
  32: sports ball
  33: kite
  34: baseball bat
  35: baseball glove
  36: skateboard
  37: surfboard
  38: tennis racket
  39: bottle
  40: wine glass
  41: cup
  42: fork
  43: knife
  44: spoon
  45: bowl
  46: banana
  47: apple
  48: sandwich
  49: orange
  50: broccoli
  51: carrot
  52: hot dog
  53: pizza
  54: donut
  55: cake
  56: chair
  57: couch
  58: potted plant
  59: bed
  60: dining table
  61: toilet
  62: tv
  63: laptop
  64: mouse
  65: remote
  66: keyboard
  67: cell phone
  68: microwave
  69: oven
  70: toaster
  71: sink
  72: refrigerator
  73: book
  74: clock
  75: vase
  76: scissors
  77: teddy bear
  78: hair drier
  79: toothbrush
```

### Formatos soportados

🖼️ Formatos de imagen compatibles
| **Sufijos de imagen** | **Comando de predicción de ejemplo** | **Referencia**                          |
| --------------------- | ------------------------------------ | --------------------------------------- |
| `.bmp`                | `yolo predict source=image.bmp`      | Formato de archivo BMP de Microsoft     |
| `.dng`                | `yolo predict source=image.dng`      | Adobe DNG                               |
| `.jpeg`               | `yolo predict source=image.jpeg`     | JPEG                                    |
| `.jpg`                | `yolo predict source=image.jpg`      | JPEG                                    |
| `.mpo`                | `yolo predict source=image.mpo`      | Objeto de imágenes múltiples            |
| `.png`                | `yolo predict source=image.png`      | Gráficos de red portátiles              |
| `.tif`                | `yolo predict source=image.tif`      | Formato de archivo de imagen etiquetada |
| `.tiff`               | `yolo predict source=image.tiff`     | Formato de archivo de imagen etiquetada |
| `.webp`               | `yolo predict source=image.webp`     | WebP                                    |
| `.pfm`                | `yolo predict source=image.pfm`      | FloatMap portátil                       |
| `.HEIC`               | `yolo predict source=image.HEIC`     | Formato de imagen de alta eficiencia    |

🎥 Formatos de vídeo compatibles
| **Sufijos de vídeo** | **Comando de predicción de ejemplo** | **Referencia**                                                   |
| -------------------- | ------------------------------------ | ---------------------------------------------------------------- |
| `.asf`               | `yolo predict source=video.asf`      | Formato de sistemas avanzados                                    |
| `.avi`               | `yolo predict source=video.avi`      | Audio Video Interleave                                           |
| `.gif`               | `yolo predict source=video.gif`      | Graphics Interchange Format (Formato de Intercambio de Gráficos) |
| `.m4v`               | `yolo predict source=video.m4v`      | MPEG-4 Parte 14                                                  |
| `.mkv`               | `yolo predict source=video.mkv`      | Matroska                                                         |
| `.mov`               | `yolo predict source=video.mov`      | QuickTime File Format (Formato de Archivo QuickTime)             |
| `.mp4`               | `yolo predict source=video.mp4`      | MPEG-4 Parte 14 - Wikipedia                                      |
| `.mpeg`              | `yolo predict source=video.mpeg`     | MPEG-1 Parte 2                                                   |
| `.mpg`               | `yolo predict source=video.mpg`      | MPEG-1 Parte 2                                                   |
| `.ts`                | `yolo predict source=video.ts`       | MPEG Transport Stream (Flujo de Transporte MPEG)                 |
| `.wmv`               | `yolo predict source=video.wmv`      | Windows Media Video                                              |
| `.webm`              | `yolo predict source=video.webm`     | WebM Project                                                     |


