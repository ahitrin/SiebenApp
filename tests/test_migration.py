import shutil
from pathlib import Path


def test_migration(tmp_path):
    src_path = Path(__file__).parent / "asset" / "migration" / "version-0.14.db"
    file_path = tmp_path / "sieben.db"
    shutil.copy(src_path, file_path)
