
class AppBaseError(Exception):
    """Excepción base para toda la aplicación."""
    pass


# --- FileManager Exceptions ---
class FileManagerError(AppBaseError):
    """Error general del FileManager."""
    pass


class DirectoryNotFoundError(FileManagerError):
    """Se lanza cuando el directorio no existe."""
    def __init__(self, directory):
        super().__init__(f"Directorio no encontrado: {directory}")


# --- ObjectDetector Exceptions ---
class ModelLoadError(AppBaseError):
    """Error al cargar el modelo YOLO."""
    def __init__(self, path):
        super().__init__(f"No se pudo cargar el modelo YOLO desde: {path}")


class DetectionError(AppBaseError):
    """Error durante el procesamiento de detección."""
    def __init__(self, source):
        super().__init__(f"Error procesando la fuente de detección: {source}")


class ImageProcessingError(DetectionError):
    """Error específico al procesar una imagen."""
    def __init__(self, image_path):
        super().__init__(f"Error procesando imagen: {image_path}")
