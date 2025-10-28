from unittest.mock import patch
from app import main

@patch("app.main.process_images")
def test_main_images_mode(mock_process_images):
    # Simulamos los argumentos
    class Args:
        mode = "images"
    args = Args()    
    # Ejecutamos la función principal
    main.main(args)    
    # Verificamos que se llamó correctamente
    mock_process_images.assert_called_once()

@patch("app.main.process_youtube")
def test_main_youtube_mode(mock_func):
    class Args: mode = "youtube"
    args = Args()
    main.main(args)
    mock_func.assert_called_once()

@patch("app.main.process_videos")
def test_main_videos_mode(mock_func):
    class Args: mode = "videos"
    args = Args()
    main.main(args)
    mock_func.assert_called_once()

@patch("app.main.process_camera")
def test_main_camera_mode(mock_func):
    class Args: mode = "camera"
    args = Args()
    main.main(args)
    mock_func.assert_called_once()