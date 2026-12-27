"""Chạy các kiểm tra trước khi gửi pull request.

Cả hai bản chạy apply_changes.py; nếu nó sinh lại data/units/provinces.csv, communes.csv hoặc
docs/lich-su-thay-doi.md (khác bản đang có) thì báo chưa đạt, hãy commit các tệp đó (CI kiểm tra đúng điều này).

    python scripts/check.py          # nhanh: validate.py, check_package.py (vài giây)
    python scripts/check.py --full   # thêm test, build.py, test JS nếu có Node (khoảng 2 phút)
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable
ENV = {**os.environ, "PYTHONUTF8": "1"}  # tiến trình con in tiếng Việt được trên Windows
FAST = [[PY, "scripts/validate.py"], [PY, "scripts/check_package.py"]]
GENERATED = [ROOT / "data/units/provinces.csv", ROOT / "data/units/communes.csv", ROOT / "docs/lich-su-thay-doi.md"]
FULL = [[PY, "-m", "unittest", "discover", "-s", "tests"], [PY, "scripts/build.py"]]


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def digest():
    return [hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest() for p in GENERATED]


def regenerate():
    """apply_changes.py sinh danh mục hiện hành từ base + changes.csv; trả về True nếu kết quả khác bản đang có."""
    before = digest()
    ok = subprocess.run([PY, "scripts/apply_changes.py"], cwd=ROOT, env=ENV).returncode == 0
    return ok and before == digest()


def main(argv):
    steps = FAST + (FULL if "--full" in argv else [])
    if "--full" in argv and shutil.which("node") and list((ROOT / "tests/js").glob("*.test.mjs")):
        steps.append(["node", "--test", *map(str, sorted((ROOT / "tests/js").glob("*.test.mjs")))])
    failed = []
    for cmd in steps:
        label = " ".join(Path(c).name if i == 0 else c for i, c in enumerate(cmd))
        print(f"\n== {label}", flush=True)
        if subprocess.run(cmd, cwd=ROOT, env=ENV).returncode:
            failed.append(label)
    print("\n== apply_changes.py (danh mục hiện hành khớp base + changes.csv)", flush=True)
    if not regenerate():
        failed.append("apply_changes.py sinh lại danh mục hoặc nhật ký thay đổi: commit data/units/*.csv và docs/lich-su-thay-doi.md")
    print("\n" + ("Đạt." if not failed else "Chưa đạt: " + "; ".join(failed)))
    if "--full" in argv and not failed:
        print("Nếu build.py đổi dist/ hoặc COVERAGE.md, commit cả hai cùng thay đổi của bạn.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
