Presentamos Ultralytics YOLO11, la última versión del aclamado modelo de detección de objetos y segmentación de imágenes en tiempo real. YOLO11 se basa en avances de vanguardia en aprendizaje profundo y visión artificial, ofreciendo un rendimiento sin igual en términos de velocidad y precisión. Su diseño optimizado lo hace adecuado para diversas aplicaciones y fácilmente adaptable a diferentes plataformas de hardware, desde dispositivos periféricos hasta API en la nube.

YOLO (You Only Look Once), un popular modelo de detección de objetos y segmentación de imágenes, fue desarrollado por Joseph Redmon y Ali Farhadi en la Universidad de Washington. Lanzado en 2015, YOLO ganó popularidad por su alta velocidad y precisión.

## ¿Cómo puedo empezar con la instalación y configuración de YOLO?

Comenzar a usar YOLO es rápido y sencillo. Puede instalar el paquete Ultralytics usando pip y empezar a funcionar en cuestión de minutos. Aquí tiene un comando de instalación básico:
    pip install ultralytics

## ¿Cómo puedo entrenar un modelo YOLO personalizado en mi conjunto de datos?

Entrenar un modelo YOLO personalizado en su conjunto de datos implica algunos pasos detallados:

    Prepare su conjunto de datos anotado.
    Configure los parámetros de entrenamiento en un archivo YAML.
    Utilice el yolo TASK train comando para iniciar el entrenamiento. (Cada TASK tiene su propio argumento)

Aquí tiene un código de ejemplo para la tarea de detección de objetos:
    from ultralytics import YOLO

    # Load a pre-trained YOLO model (you can choose n, s, m, l, or x versions)
    model = YOLO("yolo11n.pt")

    # Start training on your custom dataset
    model.train(data="path/to/dataset.yaml", epochs=100, imgsz=640)

## ¿Cómo se puede utilizar Ultralytics YOLO para el seguimiento de objetos en tiempo real?

Ultralytics YOLO admite el seguimiento multi-objeto eficiente y personalizable. Para utilizar las capacidades de seguimiento, puede utilizar el yolo track comando, como se muestra a continuación:
    from ultralytics import YOLO

    # Load a pre-trained YOLO model
    model = YOLO("yolo11n.pt")

    # Start tracking objects in a video
    # You can also use live video streams or webcam input
    model.track(source="path/to/video.mp4")

# mis pasos
crear archivos base .env, .gitignore y readme.md
crear entorno virtual ./venv
instalar: pip install ultralytics
actualizar pip python.exe -m pip install --upgrade pip
pip freeze > requirements.txt

### descarga modelo yolov deteccion
Detection (COCO)

Explore the Detection Docs for usage examples. These models are trained on the COCO dataset, featuring 80 object classes.
Model 	size
(pixels) 	mAPval
50-95 	Speed
CPU ONNX
(ms) 	Speed
T4 TensorRT10
(ms) 	params
(M) 	FLOPs
(B)
YOLO11n 	640 	39.5 	56.1 ± 0.8 	1.5 ± 0.0 	2.6 	6.5
YOLO11s 	640 	47.0 	90.0 ± 1.2 	2.5 ± 0.0 	9.4 	21.5
YOLO11m 	640 	51.5 	183.2 ± 2.0 	4.7 ± 0.1 	20.1 	68.0
YOLO11l 	640 	53.4 	238.6 ± 1.4 	6.2 ± 0.1 	25.3 	86.9
YOLO11x 	640 	54.7 	462.8 ± 6.7 	11.3 ± 0.2 	56.9 	194.9

    mAPval values refer to single-model single-scale performance on the COCO val2017 dataset. See YOLO Performance Metrics for details.
    Reproduce with yolo val detect data=coco.yaml device=0
    Speed metrics are averaged over COCO val images using an Amazon EC2 P4d instance. CPU speeds measured with ONNX export. GPU speeds measured with TensorRT export.
    Reproduce with yolo val detect data=coco.yaml batch=1 device=0|cpu

