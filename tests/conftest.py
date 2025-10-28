import pytest
from core.file_manager import FileManager
from unittest.mock import MagicMock, patch
from core.object_detector import ObjectDetector

@pytest.fixture
def file_manager_instance():
    return FileManager()

@pytest.fixture
def mock_yolo():
    with patch("ultralytics.YOLO") as mock_model:
        yield mock_model

@pytest.fixture
def detector_mock(mock_yolo):
    detector = ObjectDetector(
        model_path="fake_model.pt",
        conf=0.5,
        iou=0.5,
        device="cpu"
    )
    return detector
