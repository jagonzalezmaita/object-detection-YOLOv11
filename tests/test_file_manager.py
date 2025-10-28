import pytest
from pathlib import Path
from core.exceptions import DirectoryNotFoundError

def test_search_files_nonexistent_dir(file_manager_instance):
    with pytest.raises(DirectoryNotFoundError):
        file_manager_instance.search_files(Path("/no/existe"), [".jpg"])

def test_search_files_extensions(tmp_path, file_manager_instance):
    (tmp_path / "img1.jpg").touch()
    (tmp_path / "img2.png").touch()
    (tmp_path / "doc.txt").touch()
    
    files = file_manager_instance.search_files(tmp_path, [".jpg", ".png"])
    assert len(files) == 2
    assert all(f.suffix in [".jpg", ".png"] for f in files)

def test_search_files_skip_processed(tmp_path, file_manager_instance):
    (tmp_path / "img1_processed.jpg").touch()
    (tmp_path / "img2.jpg").touch()
    
    files = file_manager_instance.search_files(tmp_path, [".jpg"], include_processed=False)
    assert len(files) == 1
    assert files[0].name == "img2.jpg"
