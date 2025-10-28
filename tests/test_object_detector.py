import math
import pytest
from unittest.mock import MagicMock, patch
from core.object_detector import ObjectDetector
from core.exceptions import ModelLoadError

def test_init_model_load_success(tmp_path):
    fake_model_path = tmp_path / "fake_model.pt"
    fake_model_path.touch()
    
    # Creamos un mock de YOLO que no intenta cargar nada del disco
    with patch("core.object_detector.YOLO", return_value=MagicMock()) as mock_yolo:
        detector = ObjectDetector(fake_model_path, conf=0.5, iou=0.5, device="cpu")
        
        # Verificamos que YOLO se llamó correctamente
        mock_yolo.assert_called_once_with(fake_model_path)
        assert detector.model is not None
        assert math.isclose(detector.conf, 0.5)
        assert math.isclose(detector.iou, 0.5)
        assert detector.device == "cpu"

def test_init_model_load_failure(tmp_path):
    fake_model_path = tmp_path / "fake_model.pt"
    with patch("ultralytics.YOLO", side_effect=Exception("fail")):
        with pytest.raises(ModelLoadError):
            ObjectDetector(fake_model_path, conf=0.5, iou=0.5, device="cpu")
