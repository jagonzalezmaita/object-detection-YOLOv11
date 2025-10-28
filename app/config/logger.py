import logging
from logging.handlers import RotatingFileHandler
from app.config.settings import settings
from ultralytics.utils import LOGGER as YOLO_LOGGER


# Crear carpeta de logs si no existe
settings.log_dir_abs.mkdir(parents=True, exist_ok=True)

# ===== Handler archivo .log =====
# Handler que escribe en un archivo y lo rota automáticamente cuando alcanza un tamaño máximo.
file_handler = RotatingFileHandler(
    settings.log_path,
    maxBytes=settings.max_log_size_mb * 1024 * 1024,
    backupCount=settings.backup_count,
    encoding="utf-8"
)
# Formato de mensajes para el archivo log
file_formatter  = logging.Formatter(
    fmt="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
file_handler.setFormatter(file_formatter )


# ===== Handler consola =====
console_handler = logging.StreamHandler()
console_formatter = logging.Formatter(
    fmt="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    datefmt="%H:%M:%S"
)
console_handler.setFormatter(console_formatter)


# Configuración básica global (configurar el root logger), todos los loggers creados van a compartir 
# la misma configuración global, pero si otras librerias reescriben el level, podria ser ignorado 
# mi configuracion del level
# todos los módulos escriben en el mismo archivo
logging.basicConfig(
    level=settings.log_level.upper(),
    handlers=[file_handler,console_handler]
)

# Devuelve un logger si no se agrega handlers (este es el caso), sus mensajes se propagarán al root 
# y por tanto llegarán a file_handler y console_handler.
def get_logger(name: str) -> logging.Logger:
    '''Obtiene un logger configurado para un módulo.'''
    logger = logging.getLogger(name)
    # Se fuerza a que el logger tome el level asignado en settings, si no existe toma por defecto DEBUG
    logger.setLevel(getattr(logging, settings.log_level.upper(), logging.DEBUG))
    # para que los logs pasen al root logger, por defecto ya viene como True
    # logger.propagate = True  
    return logger

# ===== Logger interno =====
logger = logging.getLogger(__name__)


def integrate_yolo_logger(app_logger: logging.Logger):
    """
    Redirige los logs internos de Ultralytics hacia el logger principal de la aplicación.
    Permite que todos los mensajes del modelo YOLO se registren con el mismo formato,
    nivel y handlers definidos en el sistema de logging de la app.
    """
    # Quita handlers por defecto del logger de Ultralytics
    for handler in YOLO_LOGGER.handlers:
        YOLO_LOGGER.removeHandler(handler)
    
    # Ajusta el nivel de logs para que coincida con la configuración global
    YOLO_LOGGER.setLevel(app_logger.level)
    # Setear el nivel de YOLO a WARNING si no es necesario seguimiento detallado
    #YOLO_LOGGER.setLevel(logging.WARNING)
    
    # Copia los handlers (archivo + consola)
    for handler in app_logger.handlers:
        YOLO_LOGGER.addHandler(handler)
    
    YOLO_LOGGER.propagate = True
    
    app_logger.debug("Logger de Ultralytics integrado con el sistema de logging de la aplicación.")
