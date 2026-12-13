import shutil
from pathlib import Path

from siebenapp.cli import fmt
from siebenapp.open_view import ToggleOpenView
from siebenapp.system import load_raw
from tests.test_cli import verify_file

TEMPLATE = """# Migration from {version}

After migration, DB content is the following:
```
{content}
```
"""


def full_db_content(file_path):
    db = load_raw(str(file_path))
    db.accept(ToggleOpenView())
    rr = db.q()
    db_content = "\n".join([fmt(rr, row, 60) for row in rr.rows])
    return db_content


def migration(tmp_path, version):
    src_path = Path(__file__).parent / "asset" / "migration" / f"version-{version}.db"
    file_path = tmp_path / "sieben.db"
    shutil.copy(src_path, file_path)
    content_migrated = full_db_content(file_path)
    report = TEMPLATE.format(version=version, content=content_migrated)
    verify_file(report, ".md")


def test_migration_014(tmp_path):
    migration(tmp_path, "0.14")


def test_migration_015(tmp_path):
    migration(tmp_path, "0.15")
