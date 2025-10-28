from pathlib import Path
from datetime import datetime
import cv2
from ultralytics import YOLO
#from ultralytics import settings as yolo_settings
# View all settings
#print(yolo_settings)
from app.config.logger import get_logger, integrate_yolo_logger
from core.exceptions import ModelLoadError, DetectionError, ImageProcessingError

logger = get_logger(__name__)

class ObjectDetector:
    def __init__(self, model_path: Path, conf: float, iou: float, device: str):
        # Integrar el logger de YOLO con el de la app
        integrate_yolo_logger(logger)
        
        # Establece el umbral mínimo de confianza para las detecciones. 
        # Los objetos detectados con una confianza inferior a este umbral se descartarán.
        self.conf = conf
        # Umbral de Intersección sobre Unión (IoU) para la Supresión No Máxima (NMS). Los valores 
        # más bajos resultan en menos detecciones al eliminar los cuadros superpuestos, lo cual 
        # es útil para reducir los duplicados.
        self.iou = iou
        # Especifica el dispositivo para la inferencia (p. ej., cpu, cuda:0 o 0). Permite a los 
        # usuarios seleccionar entre CPU, una GPU específica u otros dispositivos de cálculo para 
        # la ejecución del modelo.
        self.device = device
        
        try:
            self.model = YOLO(model_path)            
            logger.info(f"Modelo YOLO cargado correctamente desde {model_path}")
        except Exception as e:
            logger.exception(f"Error cargando modelo YOLO desde {model_path}: {e}")
            raise ModelLoadError(model_path) from e
    
    
    def _timestamp(self) -> str:
        """Genera un timestamp para nombres de archivo."""
        return datetime.now().strftime("%Y.%m.%d_%H.%M.%S")
    
    
    def _process_stream(self, source: str|int|Path, output_file: Path, show_window: bool = True):
        """Procesa una fuente (archivo, cámara o URL) y guarda la detección."""
        
        # Identificar tipo de fuente
        if isinstance(source, str):
            source_type = f"YouTube URL ({source})"
        elif isinstance(source, int):
            source_type = f"Cámara del sistema (índice {source})"
        elif isinstance(source, Path):
            source_type = f"Archivo de video local en disco ({source})"
        else:
            source_type = f"Tipo de fuente desconocido ({type(source).__name__})"
        
        logger.info(f"Iniciando procesamiento desde: {source_type}")
        
        # Configuración del writer de video
        # Codec para MP4
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        # se inicializa más adelante cuando sepamos las dimensiones
        out = None
        
        try:
            results = self.model(
                source=source, 
                stream=True,
                conf=self.conf,
                iou=self.iou,
                device=self.device
            )
            for result in results:
                frame = result.plot()
                frame = cv2.resize(frame, (640, int(frame.shape[0] * 640 / frame.shape[1])))
                # alternativa: frame = cv2.resize(frame, (640, 480))
                
                # Inicializar el writer la primera vez que tengamos un frame
                if out is None:
                    height, width, _ = frame.shape
                    out = cv2.VideoWriter(str(output_file), fourcc, 30.0, (width, height))
                    logger.info(f"Grabando salida en: {output_file}")
                
                # Escribir el frame procesado en el archivo
                out.write(frame)
                
                if show_window:
                    # Mostrar el frame en tiempo real
                    cv2.imshow("YOLO Inference", frame)
                    # El ciclo se rompe al presionar q
                    if cv2.waitKey(1) & 0xFF == ord("q"):
                        logger.info("Ejecución interrumpida por usuario (tecla 'q').")
                        break
        except Exception as e:
            logger.exception(f"Error procesando fuente {source}: {e}")
            raise DetectionError(source) from e
        finally:
            if out:
                out.release()
            if show_window:
                cv2.destroyAllWindows()
            logger.info(f"Procesamiento finalizado para: {output_file}")
    
    
    def process_youtube(self, url: str, output_dir: Path):
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / f"{self._timestamp()}.mp4"
        self._process_stream(url, output_file)
    
    
    def process_camera(self, output_dir: Path, source: int):
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / f"{self._timestamp()}_camera.mp4"
        self._process_stream(source, output_file)
    
    
    def process_video(self, video_path: Path):
        output_file = video_path.parent / f"{video_path.stem}_processed{video_path.suffix}"
        self._process_stream(video_path, output_file)
    
    
    def process_image(self, image_path: Path):
        logger.info(f"Iniciando procesamiento desde: Archivo de imagen local en disco ({image_path})")
        try:
            results = self.model(
                source=image_path,
                conf=self.conf,
                iou=self.iou,
                device=self.device
            )
            output_file = image_path.parent / f"{image_path.stem}_processed{image_path.suffix}"
            results[0].save(filename=str(output_file))
            logger.info(f"Imagen procesada correctamente: {output_file}")
        except Exception as e:
            logger.exception(f"Error procesando imagen {image_path}: {e}")
            raise ImageProcessingError(image_path) from e