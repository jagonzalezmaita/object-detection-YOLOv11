import argparse
from app.config.settings import settings as app_settings
from app.config.logger import get_logger
from core.file_manager import file_manager
from core.object_detector import ObjectDetector
from core.exceptions import AppBaseError

# devuelve un logger con el nombre del módulo
logger = get_logger(__name__)


def process_youtube(detector: ObjectDetector):
    detector.process_youtube(app_settings.url_youtube, app_settings.output_youtube_abs)

def process_images(detector: ObjectDetector):
    images_files = file_manager.search_files(app_settings.images_dir_abs, app_settings.image_ext)
    for image in images_files:
        detector.process_image(image)

def process_videos(detector: ObjectDetector):
    videos_files = file_manager.search_files(app_settings.videos_dir_abs, app_settings.video_ext)
    for video in videos_files:
        detector.process_video(video)

def process_camera(detector: ObjectDetector):
    detector.process_camera(app_settings.camera_capture_abs,app_settings.camera_source)

def process_all(detector: ObjectDetector):
    process_youtube(detector)
    process_images(detector)
    process_videos(detector)
    process_camera(detector)


def main(args):
    
    try:
        logger.info(f"Iniciando aplicación en entorno: {app_settings.env}")
        
        
        detector = ObjectDetector(
            app_settings.model_path, 
            app_settings.yolo_conf, 
            app_settings.yolo_iou,
            app_settings.yolo_device
        )
        
        match args.mode:
            case "youtube":
                logger.info("Ejecutando modo YouTube...")
                process_youtube(detector)
            case "images":
                logger.info("Ejecutando modo Imágenes...")
                process_images(detector)
            case "videos":
                logger.info("Ejecutando modo Videos...")
                process_videos(detector)
            case "camera":
                logger.info("Ejecutando modo Cámara...")
                process_camera(detector)
            case "all":
                logger.info("Ejecutando todos los modos...")
                process_all(detector)
        
        logger.info("Ejecución finalizada correctamente...")
    
    except AppBaseError as e:
        logger.error(f"Error controlado: {e}")
    except Exception as e:
        logger.critical(f"Error inesperado en la aplicación: {e}", exc_info=True)


def parse_args():
    """Encapsula el parsing, para poder testear o extenderlo luego."""
    parser = argparse.ArgumentParser(description="Detección de objetos con YOLOv11")
    parser.add_argument(
        "--mode",
        choices=["youtube", "images", "videos", "camera", "all"],
        default="all",
        help="Selecciona el modo de ejecución"
    )
    return parser.parse_args()



if __name__ == "__main__":
    args = parse_args()
    main(args)