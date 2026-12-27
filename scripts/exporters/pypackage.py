"""Chép CSV vào gói Python packages/python/ (vietadmindata) và đồng bộ số phiên bản với CITATION.cff.

    python scripts/exporters/pypackage.py
    cd packages/python && python -m build        # cần: pip install build

Gói chỉ chứa provinces.csv, communes.csv, predecessors.csv và offices.csv (dist/offices.csv).
Thư mục data/ của gói được sinh, không commit (xem .gitignore). Chưa đăng lên PyPI.
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ROOT

PKG = ROOT / "packages" / "python" / "src" / "vietadmindata"
FILES = {
    "provinces.csv": ROOT / "data/units/provinces.csv",
    "communes.csv": ROOT / "data/units/communes.csv",
    "predecessors.csv": ROOT / "data/units/predecessors.csv",
    "offices.csv": ROOT / "dist/offices.csv",
}


def version():
    m = re.search(r'^version:\s*"?([\d.]+)"?\s*$', (ROOT / "CITATION.cff").read_text(encoding="utf-8"), re.M)
    return m.group(1)


def sync(dest=PKG):
    data = dest / "data"
    data.mkdir(parents=True, exist_ok=True)
    for name, src in FILES.items():
        # chuẩn hóa về LF để gói giống nhau trên mọi hệ điều hành
        (data / name).write_bytes(src.read_bytes().replace(b"\r\n", b"\n"))
    shutil.copyfile(ROOT / "LICENSE-DATA.md", dest / "DATA-LICENSE.md")
    init = dest / "__init__.py"
    text = init.read_text(encoding="utf-8")
    init.write_text(re.sub(r'__version__ = "[^"]*"', f'__version__ = "{version()}"', text), encoding="utf-8")
    return data


if __name__ == "__main__":
    print(f"Đã chép {len(FILES)} tệp CSV vào {sync()}, phiên bản {version()}")
