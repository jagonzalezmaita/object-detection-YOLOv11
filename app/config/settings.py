from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Configuración central del proyecto.
    Lee automáticamente el archivo .env y combina con valores por defecto.
    """

    # ========= General =========
    env: str = "DEV"

    # ========= Directorios base =========
    base_dir: Path = Field(default_factory=lambda: Path(__file__).resolve().parent.parent.parent)

    # ========= Data =========
    data_dir: Path
    images_dir:Path
    videos_dir:Path
    output_youtube:Path
    camera_capture:Path
    camera_source: int = 0
    
    # ========= Extensions =========
    image_ext:list[str]
    video_ext:list[str]
    
    # ========= Models =========
    models_dir: Path
    model_filename: str

    # ============= YOLO settings =============
    yolo_conf: float = 0.25
    yolo_iou: float = 0.7
    yolo_device: str = "cpu" # o "cuda"
    
    # ========= Youtube =========
    url_youtube: str
    
    # ========= Logs =========
    log_dir: Path
    log_filename: str = "object_detection.log"
    log_level: str = Field(default="DEBUG") 
    max_log_size_mb: int = 5
    backup_count: int = 3


    # Configuración de Pydantic
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        case_sensitive=False,
        extra="ignore"
    )

    # ========= Propiedades útiles =========
    '''
    @property convierte un método en un atributo de solo lectura.
        Sin @property → lo llamarías así: settings.facturas_sin_procesar_dir_abs().
        Con @property → lo usas como atributo: settings.facturas_sin_procesar_dir_abs.
    Con @property se comporta como un atributo calculado dinámicamente.
    '''

    @property        
    def data_dir_abs(self) -> Path:
        """Ruta absoluta al directorio Data"""
        return (self.base_dir / self.data_dir).resolve()
    
    @property        
    def images_dir_abs(self) -> Path:
        """Ruta absoluta al directorio images en data"""
        return (self.base_dir / self.images_dir).resolve()
    
    @property        
    def videos_dir_abs(self) -> Path:
        """Ruta absoluta al directorio videos en data"""
        return (self.base_dir / self.videos_dir).resolve()
    
    @property        
    def output_youtube_abs(self) -> Path:
        """Ruta absoluta al directorio output_youtube"""
        return (self.base_dir / self.output_youtube).resolve()
    
    @property        
    def camera_capture_abs(self) -> Path:
        """Ruta absoluta al directorio camera_capture"""
        return (self.base_dir / self.camera_capture).resolve()
    
    @property        
    def models_dir_abs(self) -> Path:
        """Ruta absoluta al directorio Models"""
        return (self.base_dir / self.models_dir).resolve()
    
    @property
    def model_path(self) -> Path:
        """Ruta absoluta al archivo del modelo yolo"""
        return (self.base_dir / self.models_dir / self.model_filename).resolve()
    
    @property
    def log_path(self) -> Path:
        """Ruta absoluta al archivo de log"""
        return (self.base_dir / self.log_dir / self.log_filename).resolve()

    @property        
    def log_dir_abs(self) -> Path:
        """Ruta absoluta al directorio donde se almacena el log"""
        return (self.base_dir / self.log_dir).resolve()


# Instancia global (lee el .env aquí)
settings = Settings()
