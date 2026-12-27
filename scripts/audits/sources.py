"""Read-only check of published source URLs. Changes need manual review.

    python scripts/audits/sources.py

Ghi observations.json (mốc), review.json (URL lỗi hoặc đổi so với lần trước) và review.md (nội dung issue
báo nguồn lỗi; không tạo tệp nếu mọi URL trả 200). HTTP HEAD chưa xác nhận nội dung trang.
"""
import csv
import ipaddress
import json
import socket
from http.client import HTTPException
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def observe(url):
    try:
        info = urlsplit(url)
        if info.scheme not in ("http", "https") or info.username or info.port not in (None, 80, 443):
            return {"status": "skipped"}
        if not all(ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(info.hostname, None)):
            return {"status": "skipped"}
        req = Request(url, method="HEAD", headers={"User-Agent": "VNAdministrativeData/1.0 source audit"})
        with build_opener(NoRedirect).open(req, timeout=8) as response:
            return {"status": response.status, "etag": response.headers.get("ETag"),
                    "modified": response.headers.get("Last-Modified")}
    except HTTPError as error:
        return {"status": error.code}
    except (OSError, ValueError, HTTPException) as error:  # InvalidURL (khoảng trắng trong URL) không phải OSError
        return {"status": type(error).__name__}


MAX_ROWS = 100
# Không coi là lỗi: trả về được (200), chuyển hướng (3xx), chặn công cụ (403), không hỗ trợ HEAD (405), bị bỏ qua
NOT_ERRORS = {200, 301, 302, 303, 307, 308, 403, 405, "skipped"}


def render_review(current, ids):
    """Nội dung issue: URL không trả 200, kèm source_id dùng URL đó. Chuỗi rỗng nếu không có URL lỗi."""
    bad = {u: r for u, r in current.items() if r["status"] not in NOT_ERRORS}
    if not bad:
        return ""
    counts = Counter(str(r["status"]) for r in bad.values())
    lines = [f"Kiểm tra tự động hằng tuần: {len(bad)} trên {len(current)} URL nguồn lỗi (404, 5xx hoặc không kết nối được).",
             "Mã " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())) + ". "
             "Không tính chuyển hướng 3xx, 403 và 405 (trang chặn công cụ hoặc không hỗ trợ HEAD). "
             "Chỉ gửi HTTP HEAD từ máy chủ GitHub ở nước ngoài: nhiều trang `.gov.vn` chặn IP nước ngoài nên báo URLError, "
             "cần mở bằng trình duyệt trong nước xem trước khi sửa `data/sources.csv`.", "", "| URL | source_id | Mã |", "|---|---|---|"]
    for url in sorted(bad)[:MAX_ROWS]:
        lines.append(f"| {url} | {', '.join(sorted(ids[url]))} | {bad[url]['status']} |")
    if len(bad) > MAX_ROWS:
        lines.append(f"\n... và {len(bad) - MAX_ROWS} URL nữa, xem `review.json` trong artifact của lần chạy.")
    return "\n".join(lines) + "\n"


def main():
    file = Path("observations.json")
    old = json.loads(file.read_text()) if file.exists() else {}
    ids = defaultdict(set)
    with open("data/sources.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["url"]:
                ids[r["url"]].add(r["source_id"])
    urls = set(ids)
    with ThreadPoolExecutor(max_workers=4) as pool:
        current = dict(zip(urls, pool.map(observe, urls)))
    review = [{"url": url, "previous": old.get(url), "current": row}
              for url, row in current.items() if row["status"] != 200 or old.get(url) != row]
    file.write_text(json.dumps(current, indent=2, sort_keys=True))
    Path("review.json").write_text(json.dumps(review, indent=2))
    body = render_review(current, ids)
    if body:
        Path("review.md").write_text(body, encoding="utf-8")
    else:
        Path("review.md").unlink(missing_ok=True)
    print(f"{len(current)} URL, {len(review)} cần xem. Lần đầu ghi mốc. HTTP HEAD chưa xác nhận nội dung.")


if __name__ == "__main__":
    main()
