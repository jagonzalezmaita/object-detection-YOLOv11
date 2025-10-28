from pathlib import Path
from core.exceptions import DirectoryNotFoundError
from app.config.logger import get_logger

logger = get_logger(__name__)

class FileManager:
    def __init__(self):
        logger.debug("Inicializando File_Manager...")
    
    
    def search_files(
        self,
        dir: Path,
        extensions: list[str],
        include_subfolders: bool = False,
        include_processed: bool = False
    ) -> list[Path]:
        """
        Busca archivos con las extensiones indicadas en el directorio.
        """
        if not dir.exists():
            logger.error(f"Directorio no existe: {dir}")
            raise DirectoryNotFoundError(dir)
        
        extensions = [ext.lower() for ext in extensions]
        search_pattern = "**/*" if include_subfolders else "*"        
        files = []
        
        try:
            for file in dir.glob(search_pattern):
                if file.is_file() and file.suffix.lower() in extensions:
                    if not include_processed and file.stem.endswith("_processed"):
                        continue
                    files.append(file)
                
            files.sort()
            logger.info(
                f"Encontrados {len(files)} archivos en {dir} "
                f"({'incluyendo' if include_subfolders else 'no incluyendo'} subcarpetas) "
                f"({'incluyendo procesados' if include_processed else 'no incluyendo procesados'}) "
            )
            return files
        
        except Exception as e:
            logger.exception(f"Error inesperado buscando archivos en {dir}: {e}")
            raise


# Instancia global para usar en todo el proyecto
file_manager = FileManager()