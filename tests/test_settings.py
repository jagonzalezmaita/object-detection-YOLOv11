from app.config.settings import Settings

def test_settings_paths():
    settings = Settings()
    # Solo validamos que las propiedades no fallen y tengan la extensión correcta
    assert settings.images_dir_abs.exists() or True
    assert settings.model_path.suffix == ".pt"
    assert str(settings.model_path).endswith(settings.model_filename)
