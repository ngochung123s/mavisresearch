"""
build_unified_med_library.py — builder DUY NHẤT của dữ liệu web HungMed (dvnhmed.pages.dev).

Sinh trong `Bai hoc y khoa/hungmed/` (cây deploy Cloudflare Pages):
  - data.js                  index NHỎ: window.HUNG_MED_DATA {metadata, curriculum, manifest, <môn>: []}
                             + loader lazy (register/loadSubject/loadAll) + alias window.PED_LIBRARY_DATA
                             (app/mobile/checklist) + window.SAN_KHOA_DATA / SINH_LY_DATA / GIAI_PHAU_DATA /
                             CHAN_THUONG_DATA / HOA_SINH_DATA
  - data-<môn>.js            nội dung từng môn (11 file), tải khi mở môn đó; ?v=<version> theo metadata
  - CATALOG_PED_VIEWER.json  cùng payload (bản đọc được cho người/agent) — lưu ở `Bai hoc y khoa/`
                             (NGOÀI cây deploy: file >25 MiB sẽ làm Cloudflare Pages từ chối cả deploy)
  - checklist.html           EMBEDDED_CURRICULUM (dự phòng khi không tải được data.js)
  - app.html, mobile.html, checklist.html: `data.js?v=<version>` để trình duyệt lấy bản mới
  - san_khoa_media/          ảnh giáo trình Sản (chép từ nguồn, xóa ảnh không còn dùng)

Giới hạn Cloudflare Pages: mọi file trong cây deploy phải <25 MiB (26.214.400 byte) —
build BLOCK nếu file tự sinh nào vượt hạn (xem guard cuối write_outputs).

Nguồn:
  - Nhi khoa: `_CURRICULUM_NHI_KHOA.md` + folder bài `PED-xx_*` (bỏ outputs/). Folder có lesson.json thì
    lấy đúng file bài / cards / APKG khai trong manifest.
  - Sản khoa: giáo trình ĐHYD Thái Bình 2021 ở `--san-dir` (mặc định F:/DL/Giao_trinh_San_khoa_Y_Thai_Binh_2021),
    do `01_San phu khoa/_Giao_trinh_YTB_2021_tools/extract_san_khoa.py` trích từ file .doc gốc.
    Thiếu nguồn Sản hoặc thiếu ảnh được trỏ tới → DỪNG, không ghi gì (tránh deploy trang mất/hỏng mục Sản khoa).

Chạy tự động sau mỗi lần release bài Nhi (post_release trong 10_Script Python/specialties.json).
Push `main` = Cloudflare Pages deploy.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPO_ROOT = BASE_DIR.parent
PED_DIR = REPO_ROOT / "12_Nhi khoa"
CURRICULUM_PATH = REPO_ROOT / "_CURRICULUM_NHI_KHOA.md"
DEFAULT_SAN_KHOA_DIR = Path(r"F:\DL\Giao_trinh_San_khoa_Y_Thai_Binh_2021")
DEFAULT_HOASINH_DIR = REPO_ROOT / "14_Hoa sinh"
DEFAULT_SINHLY_DIR = REPO_ROOT / "Sinh lý học YHN 2025"
DEFAULT_GIAIPHAU_DIR = REPO_ROOT / "17_Giai phau"
DEFAULT_CLINICAL_SAN_DIR = REPO_ROOT / "01_San phu khoa"
DEFAULT_CLINICAL_ART_DIR = REPO_ROOT / "02_Ho tro sinh san ART"
DEFAULT_CLINICAL_FUS_DIR = REPO_ROOT / "03_Sieu am thai"
DEFAULT_FAQ_DIR = REPO_ROOT / "15_Cau_hoi_tu_hoi"
DEFAULT_CLINICAL_NGOAI_DIR = REPO_ROOT / "16_Ngoai khoa"
DEFAULT_CLINICAL_CHANTHUONG_DIR = REPO_ROOT / "18_Chan thuong chinh hinh"
DATA_JS_PATH = BASE_DIR / "data.js"
CATALOG_JSON_PATH = REPO_ROOT / "CATALOG_PED_VIEWER.json"  # NGOÀI cây deploy (hungmed/) — file này >25 MiB
CHECKLIST_PATH = BASE_DIR / "checklist.html"
VERSIONED_PAGES = ("app.html", "mobile.html", "checklist.html")
DATA_JS_SRC_RE = re.compile(r'<script src="data\.js(?:\?v=[^"]*)?"></script>')
# Môn -> file dữ liệu riêng (tải lazy khi mở môn). Thứ tự này cũng là thứ tự tải nền.
SUBJECT_FILES = [
    ("ped", "data-ped.js"),
    ("obgyn", "data-obgyn.js"),
    ("hoasinh", "data-hoasinh.js"),
    ("sinhly", "data-sinhly.js"),
    ("giaiphau", "data-giaiphau.js"),
    ("san", "data-san.js"),
    ("art", "data-art.js"),
    ("fus", "data-fus.js"),
    ("faq", "data-faq.js"),
    ("ngoai", "data-ngoai.js"),
    ("chanthuong", "data-chanthuong.js"),
    ("ogs", "data-ogs.js"),
]
SUBJECT_KEYS = [k for k, _ in SUBJECT_FILES]
CF_PAGES_MAX_FILE_BYTES = 25 * 1024 * 1024  # Cloudflare Pages: 1 file tối đa 25 MiB
# Loader chạy trong data.js (index). File môn chỉ gọi register(); loader tự gắn ?v=<version>.
DATA_LOADER_JS = """
/* Lazy loader môn học: data.js chỉ là index (metadata + manifest + mảng rỗng từng môn);
   nội dung từng môn nằm ở data-<môn>.js, tải khi mở môn đó, tải nền dần các môn còn lại. */
window.HUNG_MED_DATA._loaded = {};
window.HUNG_MED_DATA._promises = {};
window.HUNG_MED_DATA.isLoaded = function (key) {
  return !!window.HUNG_MED_DATA._loaded[key];
};
window.HUNG_MED_DATA.subjectCount = function (key) {
  var D = window.HUNG_MED_DATA;
  if (D._loaded[key]) return D[key].length;
  var entry = D.manifest && D.manifest[key];
  return entry ? entry.count : (D[key] ? D[key].length : 0);
};
window.HUNG_MED_DATA.register = function (key, lessons) {
  var D = window.HUNG_MED_DATA;
  var arr = D[key];
  if (!arr) { D[key] = arr = []; }
  arr.length = 0;
  for (var i = 0; i < lessons.length; i++) arr.push(lessons[i]);
  if (key === 'ped') {
    /* lesson.content của bài Nhi = PED chuẩn, không có thì sách YTB — gán sau khi tải môn */
    arr.forEach(function (l) { l.content = l.ped_content || l.pedytb_content; });
  }
  D._loaded[key] = true;
};
window.HUNG_MED_DATA.loadSubject = function (key) {
  var D = window.HUNG_MED_DATA;
  if (D._loaded[key]) return Promise.resolve(D[key]);
  if (D._promises[key]) return D._promises[key];
  var entry = D.manifest && D.manifest[key];
  if (!entry) return Promise.reject(new Error('Không có môn ' + key + ' trong manifest'));
  if (!entry.count) { D._loaded[key] = true; return Promise.resolve(D[key]); }
  D._promises[key] = new Promise(function (resolve, reject) {
    var s = document.createElement('script');
    s.src = entry.file + '?v=' + encodeURIComponent(D.metadata.version);
    s.onload = function () {
      if (D._loaded[key]) resolve(D[key]);
      else reject(new Error('File ' + entry.file + ' tải xong nhưng không đăng ký dữ liệu'));
    };
    s.onerror = function () {
      delete D._promises[key];
      reject(new Error('Không tải được ' + entry.file));
    };
    document.head.appendChild(s);
  });
  return D._promises[key];
};
window.HUNG_MED_DATA.loadAll = function () {
  var D = window.HUNG_MED_DATA;
  var keys = Object.keys(D.manifest || {});
  var chain = Promise.resolve();
  keys.forEach(function (key) {
    chain = chain.then(function () {
      return D.loadSubject(key).catch(function (err) {
        console.warn('Không tải được dữ liệu môn ' + key + ':', err);
        return D[key];
      });
    });
  });
  return chain;
};
"""
SAN_MEDIA_WEB = BASE_DIR / "san_khoa_media"  # anh giao trinh San phai nam trong web root moi hien thi duoc
HOASINH_MEDIA_WEB = BASE_DIR / "hoasinh_media"  # anh Hoa sinh
SINHLY_MEDIA_WEB = BASE_DIR / "sinhly_media"  # anh Sinh ly hoc
GIAIPHAU_MEDIA_WEB = BASE_DIR / "giaiphau_media"  # anh Giai phau hoc
NGOAI_MEDIA_WEB = BASE_DIR / "ngoai_khoa_media"  # anh Ngoai khoa thuc hanh
CHANTHUONG_MEDIA_WEB = BASE_DIR / "chanthuong_media"  # anh Chan thuong chinh hinh
ART_MEDIA_WEB = BASE_DIR / "art_media"  # anh Ho tro sinh san ART
IMG_LINK_RE = re.compile(r"]\(media/([^)]+)\)")
PED_BLOCKS = [
    "Block 0 — Nền tảng tư duy, Tiếp cận & Dược lý Nhi khoa",
    "Block 1 — Hồi sức, Cấp cứu & Ngộ độc Nhi khoa",
    "Block 2 — Sơ sinh học",
    "Block 3 — Hô hấp Nhi khoa",
    "Block 4 — Tiêu hóa & Dinh dưỡng Nhi khoa",
    "Block 5 — Bệnh Truyền nhiễm Nhi khoa",
    "Block 6 — Thận, Tim mạch, Huyết học & Nội tiết Nhi",
]


def strip_frontmatter(text: str) -> str:
    cleaned = (text or "").lstrip()
    if cleaned.startswith("---"):
        return re.sub(r"^---\s*[\r\n]+[\s\S]*?[\r\n]+---\s*[\r\n]*", "", cleaned)
    return text


def normalize_image_paths(md_text: str, folder_rel: str) -> str:
    if not folder_rel or not md_text:
        return md_text
    clean_folder = folder_rel.replace("\\", "/").rstrip("/")

    def repl_md(m):
        alt, src = m.group(1), m.group(2)
        if not src.startswith(("http://", "https://", "data:", "/", "san_khoa_media/", "hoasinh_media/", "sinhly_media/")) and not src.startswith(clean_folder):
            return f"![{alt}]({clean_folder}/{src.lstrip('./')})"
        return m.group(0)

    def repl_img(m):
        pre, src, post = m.group(1), m.group(2), m.group(4)
        if not src.startswith(("http://", "https://", "data:", "/", "san_khoa_media/", "hoasinh_media/", "sinhly_media/")) and not src.startswith(clean_folder):
            return f'<img {pre}src="{clean_folder}/{src.lstrip("./")}"{post}>'
        return m.group(0)

    res = re.sub(r'!\[(.*?)\]\(((?!https?:\/\/|\/|data:)(?:\.\/)?([^)]+))\)', repl_md, md_text)
    return re.sub(r'<img\s+([^>]*?)src=["\']((?!https?:\/\/|\/|data:)(?:\.\/)?([^"\']+))["\']([^>]*?)>',
                  repl_img, res, flags=re.IGNORECASE)


def parse_ped_curriculum() -> list[dict]:
    if not CURRICULUM_PATH.exists():
        raise SystemExit(f"[BLOCK] không thấy giáo trình Nhi: {CURRICULUM_PATH}")
    lessons = []
    for section in re.split(r'(?=### Block \d+ — )', CURRICULUM_PATH.read_text(encoding="utf-8")):
        if not section.strip().startswith("### Block"):
            continue
        block_m = re.match(r'### (Block \d+ — [^\n\(]+)', section)
        block_name = block_m.group(1).strip() if block_m else "Khác"
        # | **PED-xx** | P0 | Tên | Phạm vi | Phụ thuộc | Trạng thái |
        for r in re.findall(r'\|\s*\*\*(PED-\d+[a-z]?)\*\*\s*\|\s*(P\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|',
                            section, re.IGNORECASE):
            lessons.append({"id": r[0].strip(), "priority": r[1].strip(), "title": r[2].strip(), "scope": r[3].strip(),
                            "dependency": r[4].strip(), "curriculum_status": r[5].strip(), "block": block_name})
    return lessons


def _load_cards(path: Path) -> list:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("cards", []) if isinstance(data, dict) else data


def _apply_manifest(entry: dict, folder: Path) -> None:
    """Folder có lesson.json → dùng đúng file bài/cards/APKG của manifest thay vì đoán theo tên."""
    manifest = json.loads((folder / "lesson.json").read_text(encoding="utf-8"))
    lesson_file = folder / manifest["lesson"] if manifest.get("lesson") else None
    if lesson_file and lesson_file.exists():
        entry["ped_file"] = lesson_file.name
        entry["ped_content"] = normalize_image_paths(strip_frontmatter(lesson_file.read_text(encoding="utf-8")),
                                                     entry["folder_rel"])
    basename = manifest.get("deck", {}).get("basename")
    if basename and (folder / f"{basename}.cards.v2.json").exists():
        entry["cards_file"] = f"{basename}.cards.v2.json"
        entry["cards_count"] = len(_load_cards(folder / entry["cards_file"]))
    if basename and (folder / f"{basename}.apkg").exists():
        entry["apkg_file"] = f"{basename}.apkg"


def scan_ped_files() -> dict[str, dict]:
    discovered: dict[str, dict] = {}
    manifests: dict[str, Path] = {}
    for root, dirs, files in os.walk(PED_DIR):
        dirs[:] = [d for d in dirs if d not in {"outputs", "raw_cache", ".git", "__pycache__"}]
        root_path = Path(root)
        for file in files:
            ped_m = re.search(r'(PED-\d+[a-z]?)', file) or re.search(r'(PED-\d+[a-z]?)', root_path.name)
            if not ped_m:
                continue
            ped_id = ped_m.group(1).upper()
            entry = discovered.setdefault(ped_id, {
                "ped_file": None, "ped_content": "", "pedytb_file": None, "pedytb_content": "",
                "cards_file": None, "cards_count": 0, "apkg_file": None, "html_file": None,
                "folder_rel": Path(os.path.relpath(root_path, BASE_DIR)).as_posix(),
            })
            fpath = root_path / file
            upper = file.upper()
            if file == "lesson.json":
                manifests[ped_id] = root_path
            elif file.endswith(".md"):
                text = normalize_image_paths(strip_frontmatter(fpath.read_text(encoding="utf-8")), entry["folder_rel"])
                if "PEDYTB" in upper:
                    entry["pedytb_file"], entry["pedytb_content"] = file, text
                elif ("RELEASE" in upper or (file.startswith("PED-") and "BRIEF" not in upper)) and "KNOWLEDGE_CHECK" not in upper:
                    entry["ped_file"], entry["ped_content"] = file, text
            elif file.endswith(".cards.v2.json"):
                if "MASTER" in upper or not entry["cards_file"]:
                    try:
                        entry["cards_count"] = len(_load_cards(fpath))
                        entry["cards_file"] = file
                    except (ValueError, OSError) as e:
                        print(f"[WARN] {ped_id}: không đọc được {file}: {e}")
            elif file.endswith(".apkg"):
                if "MASTER" in upper or not entry["apkg_file"]:
                    entry["apkg_file"] = file
            elif file.endswith(".html") and not file.startswith(("app", "mobile")):
                entry["html_file"] = file
    for ped_id, folder in manifests.items():
        _apply_manifest(discovered[ped_id], folder)
    return discovered


SAN_MEDIA_WEB = BASE_DIR / "san_khoa_media"  # ảnh giáo trình Sản phải nằm trong web root mới hiển thị được
IMG_LINK_RE = re.compile(r"\]\(media/([^)]+)\)")


def scan_obgyn_files(san_dir: Path) -> list[dict]:
    index_file = san_dir / "index.json"
    if not index_file.exists():
        raise SystemExit(f"[BLOCK] không thấy nguồn Sản khoa {index_file} — dừng để không ghi đè data.js "
                         f"thành bản mất mục Sản khoa. Dùng --san-dir nếu nguồn ở chỗ khác.")
    lessons, used_media = [], set()
    for item in json.loads(index_file.read_text(encoding="utf-8")):
        md_path, json_path = san_dir / item["md_path"], san_dir / item["json_path"]
        if not md_path.exists():
            raise SystemExit(f"[BLOCK] Sản khoa {item['id']}: thiếu {md_path}")
        meta = {}
        if json_path.exists():
            meta = json.loads(json_path.read_text(encoding="utf-8"))
        content = md_path.read_text(encoding="utf-8")
        for rel in IMG_LINK_RE.findall(content):
            if not (san_dir / "media" / rel).is_file():
                raise SystemExit(f"[BLOCK] Sản khoa {item['id']}: thiếu ảnh media/{rel}")
            used_media.add(rel)
        lessons.append({
            "id": item["id"], "specialty": "obgyn", "specialty_name": "Sản Phụ Khoa",
            "chapter": item["chapter"], "folder": item["folder"], "title": item["title"],
            "author": item.get("author", "Bộ môn Phụ Sản ĐHYD Thái Bình"), "word_count": item.get("word_count", 0),
            "content": IMG_LINK_RE.sub(lambda m: f"]({SAN_MEDIA_WEB.name}/{m.group(1)})", content),
            "key_numbers": meta.get("key_numbers", []), "key_drugs": meta.get("key_drugs", []),
            "md_path": item["md_path"],
        })
    if not lessons:
        raise SystemExit(f"[BLOCK] {index_file} không có bài Sản khoa nào")
    sync_media(san_dir / "media", used_media)
    return lessons


def sync_media(src_root: Path, used: set[str]) -> None:
    """Chép ảnh Sản đang được dùng vào web root; xóa ảnh không còn bài nào trỏ tới."""
    for rel in used:
        src, dst = src_root / rel, SAN_MEDIA_WEB / rel
        if not dst.exists() or dst.stat().st_size != src.stat().st_size:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    if SAN_MEDIA_WEB.exists():
        for f in SAN_MEDIA_WEB.rglob("*"):
            if f.is_file() and f.relative_to(SAN_MEDIA_WEB).as_posix() not in used:
                f.unlink()





def sync_ngoai_media(ngoai_dir: Path, used: set[str], lesson_folder: str = "") -> None:
    """Chep anh Ngoai khoa dang duoc dung vao web root; xoa anh khong con bai nao tro toi."""
    # Destination includes lesson folder structure: ngoai_khoa_media/{lesson_folder}/images/
    dst_base = NGOAI_MEDIA_WEB / lesson_folder / "images" if lesson_folder else NGOAI_MEDIA_WEB
    for rel in used:
        src, dst = ngoai_dir / rel, dst_base / rel
        if not dst.exists() or dst.stat().st_size != src.stat().st_size:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    if dst_base.exists():
        for f in dst_base.rglob("*"):
            if f.is_file() and f.relative_to(dst_base).as_posix() not in used:
                f.unlink()

def sync_chanthuong_media(chanthuong_dir: Path, used: set[str], lesson_folder: str = "") -> None:
    """Chep anh Chan thuong chinh hinh dang duoc dung vao web root; xoa anh khong con bai nao tro toi."""
    # Destination includes lesson folder structure: chanthuong_media/{lesson_folder}/images/
    dst_base = CHANTHUONG_MEDIA_WEB / lesson_folder / "images" if lesson_folder else CHANTHUONG_MEDIA_WEB
    for rel in used:
        src, dst = chanthuong_dir / rel, dst_base / rel
        if not dst.exists() or dst.stat().st_size != src.stat().st_size:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    if dst_base.exists():
        for f in dst_base.rglob("*"):
            if f.is_file() and f.relative_to(dst_base).as_posix() not in used:
                f.unlink()

def sync_art_media(art_dir: Path, used: set[str], lesson_folder: str = "") -> None:
    """Chep anh ART dang duoc dung vao web root; xoa anh khong con bai nao tro toi."""
    # Destination includes lesson folder structure: art_media/{lesson_folder}/images/
    dst_base = ART_MEDIA_WEB / lesson_folder / "images" if lesson_folder else ART_MEDIA_WEB
    for rel in used:
        src, dst = art_dir / rel, dst_base / rel
        if not dst.exists() or dst.stat().st_size != src.stat().st_size:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    if dst_base.exists():
        for f in dst_base.rglob("*"):
            if f.is_file() and f.relative_to(dst_base).as_posix() not in used:
                f.unlink()

def scan_giaiphau_files(giaiphau_dir: Path) -> list[dict]:
    index_file = giaiphau_dir / "index.json"
    if not index_file.exists():
        return []
    gp_media_web = BASE_DIR / "giaiphau_media"
    gp_media_web.mkdir(parents=True, exist_ok=True)
    
    # Collect figures from all lesson subfolders
    for fig in giaiphau_dir.glob("**/figures/*.*"):
        dst = gp_media_web / fig.name
        if not dst.exists() or dst.stat().st_size != fig.stat().st_size:
            shutil.copy2(fig, dst)
            
    lessons = []
    items = json.loads(index_file.read_text(encoding="utf-8"))
    for item in items:
        md_path = giaiphau_dir / item.get("md_path", "")
        content = ""
        if md_path.exists():
            content = md_path.read_text(encoding="utf-8")
        folder_rel = Path(os.path.relpath(giaiphau_dir, BASE_DIR)).as_posix()
        norm_content = re.sub(r'\]\(figures/([^)]+)\)', r'](giaiphau_media/\1)', content)
        lessons.append({
            "id": item["id"],
            "specialty": "giaiphau",
            "specialty_name": "Giải Phẫu Học Y Hà Nội (2025)",
            "part": item.get("part", "Giáo trình Giải phẫu học Y Hà Nội (2025)"),
            "chapter": item.get("chapter", ""),
            "title": item.get("title", ""),
            "author": item.get("author", "Bộ môn Giải phẫu — ĐHY Hà Nội"),
            "start_page": item.get("start_page"),
            "end_page": item.get("end_page"),
            "has_ped": False,
            "has_pedytb": False,
            "has_cards": False,
            "cards_count": 0,
            "apkg_file": None,
            "html_file": None,
            "ped_content": norm_content,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    return lessons


def scan_sinhly_files(sinhly_dir: Path) -> list[dict]:
    index_file = sinhly_dir / "index.json"
    if not index_file.exists():
        return []
    sl_media_web = BASE_DIR / "sinhly_media"
    sl_media_web.mkdir(parents=True, exist_ok=True)
    
    # Collect figures from all lesson subfolders
    for fig in sinhly_dir.glob("**/figures/*.*"):
        dst = sl_media_web / fig.name
        if not dst.exists() or dst.stat().st_size != fig.stat().st_size:
            shutil.copy2(fig, dst)
            
    lessons = []
    items = json.loads(index_file.read_text(encoding="utf-8"))
    for item in items:
        md_path = sinhly_dir / item.get("md_path", "")
        content = ""
        if md_path.exists():
            content = md_path.read_text(encoding="utf-8")
        folder_rel = Path(os.path.relpath(sinhly_dir, BASE_DIR)).as_posix()
        norm_content = re.sub(r'\]\(figures/([^)]+)\)', r'](sinhly_media/\1)', content)
        lessons.append({
            "id": item["id"],
            "specialty": "sinhly",
            "specialty_name": "Sinh Lý Học Y Khoa (2025)",
            "part": item.get("part", "Giáo trình Sinh lý học Y Hà Nội (2025)"),
            "chapter": item.get("chapter", ""),
            "title": item.get("title", ""),
            "author": item.get("author", "Bộ môn Sinh lý học — ĐHY Hà Nội"),
            "start_page": item.get("start_page"),
            "end_page": item.get("end_page"),
            "has_ped": False,
            "has_pedytb": False,
            "has_cards": False,
            "cards_count": 0,
            "apkg_file": None,
            "html_file": None,
            "ped_content": norm_content,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    return lessons


def scan_hoasinh_files(hoasinh_dir: Path) -> list[dict]:
    index_file = hoasinh_dir / "index.json"
    if not index_file.exists():
        return []
    hs_media_src = hoasinh_dir / "media"
    hs_media_web = BASE_DIR / "hoasinh_media"
    if hs_media_src.exists():
        hs_media_web.mkdir(parents=True, exist_ok=True)
        for f in hs_media_src.glob("*.*"):
            dst = hs_media_web / f.name
            if not dst.exists() or dst.stat().st_size != f.stat().st_size:
                shutil.copy2(f, dst)
    lessons = []
    items = json.loads(index_file.read_text(encoding="utf-8"))
    for item in items:
        md_path = hoasinh_dir / item.get("md_path", "")
        content = ""
        if md_path.exists():
            content = md_path.read_text(encoding="utf-8")
        json_path = hoasinh_dir / item.get("json_path", "")
        meta = {}
        if json_path.exists():
            try:
                meta = json.loads(json_path.read_text(encoding="utf-8"))
            except Exception:
                pass
        folder_rel = Path(os.path.relpath(hoasinh_dir, BASE_DIR)).as_posix()
        norm_content = normalize_image_paths(content, folder_rel)
        lessons.append({
            "id": item["id"],
            "specialty": "hoasinh",
            "specialty_name": "Hóa Sinh Y Khoa",
            "part": item.get("part", "Phần I: Cấu tạo và Chuyển hóa chất"),
            "chapter": item.get("chapter", ""),
            "title": item.get("title", ""),
            "author": item.get("author", "GS.TS. Tạ Thành Văn (Chủ biên) — ĐHY Hà Nội"),
            "pages": f"{item.get('start_page', '')}-{item.get('end_page', '')}",
            "word_count": item.get("word_count", len(norm_content.split())),
            "content": norm_content,
            "key_numbers": meta.get("key_numbers", item.get("key_numbers", [])),
            "key_points": meta.get("key_points", item.get("key_points", [])),
            "folder_rel": "",
        })
    return lessons

def docx_to_markdown(docx_path: Path) -> str:
    try:
        import docx
    except ImportError:
        return ""
    doc = docx.Document(str(docx_path))
    lines = []
    for element in doc.element.body:
        if element.tag.endswith('p'):
            p = docx.text.paragraph.Paragraph(element, doc)
            text = ""
            for run in p.runs:
                r_text = run.text
                if not r_text:
                    continue
                if run.bold and run.italic:
                    r_text = f"***{r_text}***"
                elif run.bold:
                    r_text = f"**{r_text}**"
                elif run.italic:
                    r_text = f"*{r_text}*"
                text += r_text
            text = text.strip()
            if not text:
                continue
            style_name = p.style.name.lower()
            if "title" in style_name:
                lines.append(f"# {text}\n")
            elif "heading 1" in style_name:
                lines.append(f"## {text}\n")
            elif "heading 2" in style_name:
                lines.append(f"### {text}\n")
            elif "heading 3" in style_name:
                lines.append(f"#### {text}\n")
            elif "bullet" in style_name:
                lines.append(f"- {text}")
            else:
                lines.append(f"{text}\n")
        elif element.tag.endswith('tbl'):
            table = docx.table.Table(element, doc)
            if not table.rows:
                continue
            table_lines = []
            header_cells = [cell.text.replace("\n", " ").strip() for cell in table.rows[0].cells]
            table_lines.append("| " + " | ".join(header_cells) + " |")
            table_lines.append("| " + " | ".join(["---"] * len(header_cells)) + " |")
            for row in table.rows[1:]:
                row_cells = [cell.text.replace("\n", " ").strip() for cell in row.cells]
                if len(row_cells) < len(header_cells):
                    row_cells += [""] * (len(header_cells) - len(row_cells))
                table_lines.append("| " + " | ".join(row_cells[:len(header_cells)]) + " |")
            lines.append("\n" + "\n".join(table_lines) + "\n")
    return "\n".join(lines)


def extract_clinical_title(text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    if m:
        t = m.group(1).strip()
        t = re.sub(r"^(BÀI HỌC Y KHOA[:\s]*|BÀI HỌC[:\s]*|BÀI GIẢNG[:\s]*|CHUYÊN ĐỀ[:\s]*|Y KHOA[:\s]*)", "", t, flags=re.IGNORECASE).strip()
        t = re.sub(r"\s*[-–—]\s*(BÀI GIẢNG|BÀI HỌC).*$", "", t, flags=re.IGNORECASE).strip()
        t = re.sub(r"\s*[-–—]\s*\d{4}[-/]\d{2}[-/]\d{2}.*$", "", t).strip()
        return t
    return fallback


def count_clinical_cards(folder: Path) -> int:
    lesson_json = folder / "lesson.json"
    if lesson_json.exists():
        try:
            lj = json.loads(lesson_json.read_text(encoding="utf-8"))
            cs = lj.get("deck", {}).get("cards_source")
            if cs and (folder / cs).exists():
                d = json.loads((folder / cs).read_text(encoding="utf-8"))
                cards = d.get("cards", []) if isinstance(d, dict) else d
                return len(cards)
        except Exception:
            pass
    card_files = sorted([f for f in folder.iterdir() if "card" in f.name.lower() and f.suffix.lower() == ".json"], reverse=True)
    if card_files:
        try:
            d = json.loads(card_files[0].read_text(encoding="utf-8"))
            cards = d.get("cards", []) if isinstance(d, dict) else d
            return len(cards)
        except Exception:
            pass
    apkgs = [f for f in folder.iterdir() if f.suffix.lower() == ".apkg"]
    if apkgs:
        m = re.search(r"(\d+)\s*cards?", apkgs[0].name, re.IGNORECASE)
        if m:
            return int(m.group(1))
    return 0


def pick_best_docx(d: Path) -> Path | None:
    docxs = [f for f in d.iterdir() if f.suffix.lower() == ".docx"]
    if not docxs:
        return None
    if len(docxs) == 1:
        return docxs[0]
    import unicodedata
    def norm(text: str) -> set:
        text = unicodedata.normalize('NFD', text.lower())
        text = ''.join(c for c in text if unicodedata.category(c) != 'Mn').replace('đ', 'd')
        return {t for t in re.sub(r'[^a-z0-9]+', ' ', text).split() if len(t) >= 3 and t not in {'2026', 'docx', 'bai', 'hoc'}}
    d_tokens = norm(d.name)
    scored = []
    for doc in docxs:
        score = len(norm(doc.name) & d_tokens)
        scored.append((score, doc.stat().st_size, doc))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return scored[0][2]


def scan_clinical_san(san_dir: Path) -> list[dict]:
    if not san_dir.exists():
        return []
    lessons = []
    chapter_map = {
        "01": "Bệnh lý Phụ khoa & Tử cung",
        "02": "Bệnh lý Phụ khoa & Tử cung",
        "03": "Sản khoa & Chuyển dạ",
        "04": "Bệnh lý Phụ khoa & Tử cung",
        "05": "Sản khoa & Chuyển dạ",
        "06": "Bệnh lý Phụ khoa & Tử cung",
        "07_De_chi_huy": "Sản khoa & Chuyển dạ",
        "07_U_xo": "Bệnh lý Phụ khoa & Tử cung",
        "22": "Nội tiết Sinh sản & Tránh thai",
        "33": "Siêu âm Phụ khoa (TVS)",
        "34": "Siêu âm Phụ khoa (TVS)",
        "35": "Siêu âm Phụ khoa (TVS)",
        "36": "Nội tiết Sinh sản & Tránh thai",
        "37": "Nội tiết Sinh sản & Tránh thai",
        "38": "Bệnh lý Phụ khoa & Tử cung",
        "39": "Bệnh lý Phụ khoa & Tử cung",
        "40": "Sản khoa & Chuyển dạ",
        "23": "Nội tiết Sinh sản & Tránh thai",
    }
    for d in sorted(san_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        m = re.match(r"^(?:OB-)?(\d+)([A-Za-z]?)", d.name, re.IGNORECASE) or re.match(r"^(\d+)([A-Za-z]?)", d.name)
        num_str = m.group(1) if m else "00"
        suffix = m.group(2).upper() if m and m.group(2) else ""
        if d.name.startswith("OB-CC-"):
            lid = d.name.split("_", 1)[0]
            ch = "Cấp cứu Sản phụ khoa"
        elif d.name.startswith("KN-SK-"):
            lid = d.name.split("_", 1)[0]
            ch = "Kỹ thuật Sản phụ khoa"
        elif d.name.startswith("07_De_chi_huy"):
            lid = "OB-07"
            ch = chapter_map["07_De_chi_huy"]
        elif d.name.startswith("07_U_xo"):
            lid = "OB-07B"
            ch = chapter_map["07_U_xo"]
        else:
            lid = f"OB-{int(num_str):02d}{suffix}"
            ch = chapter_map.get(f"{int(num_str):02d}", "Sản Phụ khoa Lâm sàng")
        content = ""
        lesson_json = d / "lesson.json"
        if lesson_json.exists():
            try:
                lj = json.loads(lesson_json.read_text(encoding="utf-8"))
                if lj.get("id"):
                    lid = lj.get("id")
                target = lj.get("lesson")
                if target and (d / target).exists():
                    content = (d / target).read_text(encoding="utf-8", errors="ignore")
            except Exception:
                pass
        if not content and d.name == "39_U_xo_tu_cung_ART_Infertility":
            mfile = d / "U_xo_tu_cung_ART_Infertility_2026-07-12.md"
            if mfile.exists():
                content = mfile.read_text(encoding="utf-8", errors="ignore")
        if not content:
            mds = [f for f in d.rglob("*.md") if not any(x in f.name for x in ["knowledge_check", "research", "audit"])]
            if mds:
                content = mds[0].read_text(encoding="utf-8", errors="ignore")
            else:
                best_doc = pick_best_docx(d)
                if best_doc:
                    content = docx_to_markdown(best_doc)
        if not content.strip():
            continue
        fallback = d.name.split("_", 1)[1].replace("_", " ") if "_" in d.name else d.name
        title = extract_clinical_title(content, fallback)
        n_cards = count_clinical_cards(d)
        folder_rel = ""
        norm_content = content
        lesson_images_dir = d / "images"
        if lesson_images_dir.exists():
            folder_rel = f"san_khoa_media/{d.name}"
            norm_content = normalize_image_paths(content, folder_rel)
            used_media = set()
            for m in re.finditer(r'!\[.*?\]\(san_khoa_media/[^/]+/images/([^)]+)\)', norm_content):
                used_media.add(m.group(1))
            img_pattern = r'<img\s+[^>]*src=["\']san_khoa_media/[^/]+/images/([^"\']+)["\']'
            for m in re.finditer(img_pattern, norm_content, re.IGNORECASE):
                used_media.add(m.group(1))
            dst_base = SAN_MEDIA_WEB / d.name / "images"
            for rel in (used_media or [f.name for f in lesson_images_dir.glob("*.*")]):
                src, dst = lesson_images_dir / rel, dst_base / rel
                if src.exists() and (not dst.exists() or dst.stat().st_size != src.stat().st_size):
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
        lessons.append({
            "id": lid,
            "specialty": "san",
            "specialty_name": "Sản Phụ Khoa",
            "chapter": ch,
            "folder": d.name,
            "title": title,
            "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(norm_content.split()),
            "cards_count": n_cards,
            "has_cards": n_cards > 0,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    return lessons


def scan_clinical_art(art_dir: Path) -> list[dict]:
    if not art_dir.exists():
        return []
    lessons = []
    chapter_map = {
        "01": "Quản lý Thai sau ART",
        "02": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "03": "Phác đồ Chuyên sâu & Bệnh lý",
        "04": "Kích thích Buồng trứng (COS) & Trigger",
        "05": "Kích thích Buồng trứng (COS) & Trigger",
        "06": "Quản lý Thai sau ART",
        "07": "Hội chứng Quá kích Buồng trứng (OHSS)",
        "08": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "09": "Phác đồ Chuyên sâu & Bệnh lý",
        "10": "Phác đồ Chuyên sâu & Bệnh lý",
        "11": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "12": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "13": "Phác đồ Chuyên sâu & Bệnh lý",
        "14": "Kích thích Buồng trứng (COS) & Trigger",
        "15": "Kích thích Buồng trứng (COS) & Trigger",
        "16": "Phác đồ Chuyên sâu & Bệnh lý",
        "17": "Kích thích Buồng trứng (COS) & Trigger",
        "18": "Kích thích Buồng trứng (COS) & Trigger",
        "19": "Phác đồ Chuyên sâu & Bệnh lý",
        "21": "Hội chứng Quá kích Buồng trứng (OHSS)",
        "22": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "32": "Phác đồ Chuyên sâu & Bệnh lý",
        "33": "Kích thích Buồng trứng (COS) & Trigger",
        "41": "Kích thích Buồng trứng (COS) & Trigger",
        "42": "Vô sinh Nam & Đánh giá Nội tiết",
        "43": "Vô sinh Nam & Đánh giá Nội tiết",
        "44": "Vô sinh Nam & Đánh giá Nội tiết",
        "46": "Phác đồ Chuyên sâu & Bệnh lý",
        "47": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "48": "Pha Hoàng thể & Tiếp nhận Nội mạc",
        "49": "Kích thích Buồng trứng (COS) & Trigger",
        "50": "Pha Hoàng thể & Tiếp nhận Nội mạc",
    }
    for d in sorted(art_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        m = re.match(r"^(\d+)", d.name)
        num_str = m.group(1) if m else "00"
        lid = f"ART-{int(num_str):02d}"
        ch = chapter_map.get(num_str, "Hỗ trợ Sinh sản ART")
        content = ""
        lesson_json = d / "lesson.json"
        if lesson_json.exists():
            try:
                lj = json.loads(lesson_json.read_text(encoding="utf-8"))
                target = lj.get("lesson")
                if target and (d / target).exists():
                    content = (d / target).read_text(encoding="utf-8", errors="ignore")
            except Exception:
                pass
        if not content and d.name == "46_Endometrioma_Adenomyosis_ART_Infertility":
            mfile = d / "46_Endometrioma_Adenomyosis_ART_Infertility.md"
            if mfile.exists():
                content = mfile.read_text(encoding="utf-8", errors="ignore")
        if not content:
            mds = [f for f in d.iterdir() if f.suffix.lower() == ".md" and not any(x in f.name for x in ["knowledge_check", "research", "audit"])]
            if mds:
                content = mds[0].read_text(encoding="utf-8", errors="ignore")
            else:
                best_doc = pick_best_docx(d)
                if best_doc:
                    content = docx_to_markdown(best_doc)
        if not content.strip():
            continue
        fallback = d.name.split("_", 1)[1].replace("_", " ") if "_" in d.name else d.name
        title = extract_clinical_title(content, fallback)
        n_cards = count_clinical_cards(d)
        # Normalize image paths for web display (nhu Ngoai khoa)
        folder_rel = f"art_media/{d.name}"
        norm_content = normalize_image_paths(content, folder_rel)
        # Collect used media for sync
        used_media = set()
        for m in re.finditer(r'!\[.*?\]\(art_media/[^/]+/images/([^)]+)\)', norm_content):
            used_media.add(m.group(1))
        img_pattern = '<img\\s+[^>]*src=["\']art_media/[^/]+/images/([^"\']+)["\']'
        for m in re.finditer(img_pattern, norm_content, re.IGNORECASE):
            used_media.add(m.group(1))
        # Source is the lesson's images folder
        lesson_images_dir = d / "images"
        if lesson_images_dir.exists():
            sync_art_media(lesson_images_dir, used_media, d.name)
        lessons.append({
            "id": lid,
            "specialty": "art",
            "specialty_name": "Hỗ trợ Sinh sản (ART)",
            "chapter": ch,
            "folder": d.name,
            "title": title,
            "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(norm_content.split()),
            "cards_count": n_cards,
            "has_cards": n_cards > 0,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    return lessons


def scan_clinical_fus(fus_dir: Path) -> list[dict]:
    if not fus_dir.exists():
        return []
    lessons = []
    chapter_map = {
        "01": "Siêu âm Tim thai (Fetal Echo)",
        "02": "Khảo sát Hình thái & Giải phẫu thai",
        "03": "Bánh nhau, Nước ối & Nhiễm trùng thai",
        "04": "Khảo sát Hình thái & Giải phẫu thai",
        "05": "Siêu âm Tim thai (Fetal Echo)",
        "06": "Siêu âm Tim thai (Fetal Echo)",
        "07": "Hệ Thần kinh thai (Fetal Neurosonography)",
        "08": "Khảo sát Hình thái & Giải phẫu thai",
        "09_Cervical": "Sinh trắc, Doppler & Sàng lọc Quý 1",
        "09_Sinh_trac": "Sinh trắc, Doppler & Sàng lọc Quý 1",
        "10": "Sinh trắc, Doppler & Sàng lọc Quý 1",
        "11": "Sinh trắc, Doppler & Sàng lọc Quý 1",
        "12": "Sinh trắc, Doppler & Sàng lọc Quý 1",
        "35": "Khảo sát Hình thái & Giải phẫu thai",
        "36": "Khảo sát Hình thái & Giải phẫu thai",
        "37": "Khảo sát Hình thái & Giải phẫu thai",
        "38": "Khảo sát Hình thái & Giải phẫu thai",
        "39": "Khảo sát Hình thái & Giải phẫu thai",
        "40": "Bánh nhau, Nước ối & Nhiễm trùng thai",
        "41": "Khảo sát Hình thái & Giải phẫu thai",
        "43": "Bánh nhau, Nước ối & Nhiễm trùng thai",
        "44": "Khảo sát Hình thái & Giải phẫu thai",
    }
    for d in sorted(fus_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        m = re.match(r"^(\d+)", d.name)
        num_str = m.group(1) if m else "00"
        if d.name.startswith("42_Twin_Pregnancy"):
            twin_modules = [
                ("D1_Chorionicity_Amnionicity", "FUS-42A", "Song thai D1 — Xác định Chorionicity & Amnionicity"),
                ("D2_MCMA", "FUS-42B", "Song thai D2 — MCMA: Song thai 1 buồng ối"),
                ("D3_MCDA_TTTS_TAPS_sIUGR", "FUS-42C", "Song thai D3 — MCDA: TTTS, TAPS, sIUGR"),
                ("D4_DCDA_Monitoring", "FUS-42D", "Song thai D4 — DCDA: Theo dõi, Biến chứng & Sinh"),
            ]
            for sub_name, tid, t_fallback in twin_modules:
                sub_dir = d / sub_name
                if not sub_dir.exists():
                    continue
                s_mds = [f for f in sub_dir.iterdir() if f.suffix.lower() == ".md" and not any(x in f.name for x in ["knowledge_check", "research", "audit"])]
                if s_mds:
                    s_content = s_mds[0].read_text(encoding="utf-8", errors="ignore")
                else:
                    best_doc = pick_best_docx(sub_dir)
                    s_content = docx_to_markdown(best_doc) if best_doc else ""
                if not s_content.strip():
                    continue
                t_title = extract_clinical_title(s_content, t_fallback)
                n_cards = count_clinical_cards(sub_dir)
                lessons.append({
                    "id": tid,
                    "specialty": "fus",
                    "specialty_name": "Siêu Âm Thai",
                    "chapter": "Song thai (Twin Pregnancy)",
                    "folder": f"{d.name}/{sub_name}",
                    "title": t_title,
                    "author": "Đỗ Văn Ngọc Hưng",
                    "word_count": len(s_content.split()),
                    "cards_count": n_cards,
                    "has_cards": n_cards > 0,
                    "content": s_content,
                    "folder_rel": "",
                })
            continue
        elif d.name.startswith("09_Cervical"):
            lid = "FUS-09A"
            ch = chapter_map["09_Cervical"]
        elif d.name.startswith("09_Sinh_trac"):
            lid = "FUS-09B"
            ch = chapter_map["09_Sinh_trac"]
        else:
            lid = f"FUS-{int(num_str):02d}"
            ch = chapter_map.get(num_str, "Siêu âm Thai")
        content = ""
        mds = [f for f in d.iterdir() if f.suffix.lower() == ".md" and not any(x in f.name for x in ["knowledge_check", "research", "audit"])]
        if mds:
            content = mds[0].read_text(encoding="utf-8", errors="ignore")
        else:
            best_doc = pick_best_docx(d)
            if best_doc:
                content = docx_to_markdown(best_doc)
        if not content.strip():
            continue
        fallback = d.name.split("_", 1)[1].replace("_", " ") if "_" in d.name else d.name
        title = extract_clinical_title(content, fallback)
        n_cards = count_clinical_cards(d)
        folder_rel = ""
        norm_content = content
        lesson_images_dir = d / "images"
        if lesson_images_dir.exists():
            folder_rel = f"san_khoa_media/{d.name}"
            norm_content = normalize_image_paths(content, folder_rel)
            used_media = set()
            for m in re.finditer(r'!\[.*?\]\(san_khoa_media/[^/]+/images/([^)]+)\)', norm_content):
                used_media.add(m.group(1))
            img_pattern = r'<img\s+[^>]*src=["\']san_khoa_media/[^/]+/images/([^"\']+)["\']'
            for m in re.finditer(img_pattern, norm_content, re.IGNORECASE):
                used_media.add(m.group(1))
            dst_base = SAN_MEDIA_WEB / d.name / "images"
            for rel in (used_media or [f.name for f in lesson_images_dir.glob("*.*")]):
                src, dst = lesson_images_dir / rel, dst_base / rel
                if src.exists() and (not dst.exists() or dst.stat().st_size != src.stat().st_size):
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
        lessons.append({
            "id": lid,
            "specialty": "fus",
            "specialty_name": "Siêu Âm Thai",
            "chapter": ch,
            "folder": d.name,
            "title": title,
            "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(norm_content.split()),
            "cards_count": n_cards,
            "has_cards": n_cards > 0,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    return lessons

def scan_faq_files(faq_dir: Path) -> list[dict]:
    if not faq_dir.exists():
        return []
    lessons = []
    for d in sorted(faq_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        m = re.match(r"^QNA-(\d+)", d.name, re.IGNORECASE) or re.match(r"^(\d+)", d.name)
        num_str = m.group(1) if m else "01"
        lid = f"QNA-{int(num_str):02d}"
        content = ""
        lesson_json = d / "lesson.json"
        if lesson_json.exists():
            try:
                lj = json.loads(lesson_json.read_text(encoding="utf-8"))
                target = lj.get("lesson")
                if target and (d / target).exists():
                    content = (d / target).read_text(encoding="utf-8", errors="ignore")
            except Exception:
                pass
        if not content:
            mds = [f for f in d.iterdir() if f.suffix.lower() == ".md" and not any(x in f.name for x in ["knowledge_check", "research", "audit"])]
            if mds:
                content = mds[0].read_text(encoding="utf-8", errors="ignore")
        if not content.strip():
            continue
        fallback = d.name.split("_", 1)[1].replace("_", " ") if "_" in d.name else d.name
        title = extract_clinical_title(content, fallback)
        n_cards = count_clinical_cards(d)
        lessons.append({
            "id": lid,
            "specialty": "faq",
            "specialty_name": "Các Câu Hỏi Tự Hỏi",
            "chapter": "Hỏi - Đáp Lâm Sàng Thực Chiến",
            "folder": d.name,
            "title": title,
            "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(content.split()),
            "cards_count": n_cards,
            "has_cards": n_cards > 0,
            "content": content,
            "folder_rel": "",
        })
    return lessons

def scan_ogs_files(ogs_dir: Path) -> list[dict]:
    """OGS: Bai hoc y khoa/ogs/OGS-XX.md -> data-ogs.js (manifest.ogs)."""
    if not ogs_dir.exists():
        return []
    lessons = []
    for f in sorted(ogs_dir.glob("OGS-*.md")):
        m = re.match(r"^(OGS-\d+)$", f.stem)
        if not m:
            continue
        lid = m.group(1)
        content = f.read_text(encoding="utf-8", errors="ignore")
        if not content.strip():
            continue
        content = content.replace("](images/", f"](ogs_media/{lid}/images/")
        title = extract_clinical_title(content, lid)
        lessons.append({
            "id": lid, "specialty": "ogs",
            "specialty_name": "Kỹ thuật & Phẫu thuật Sản Phụ khoa",
            "chapter": "Kỹ thuật & Phẫu thuật Sản Phụ khoa",
            "folder": "ogs", "title": title, "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(content.split()), "cards_count": 0, "has_cards": False,
            "content": content, "folder_rel": "",
        })
    return lessons


def scan_clinical_ngoai(ngoai_dir: Path) -> list[dict]:
    if not ngoai_dir.exists():
        return []
    lessons = []
    chapter_map = {
        "01": "Block 1 — Vô trùng & Văn hóa OR",
        "02": "Block 1 — Vô trùng & Văn hóa OR",
        "03": "Block 2 — Bàn mổ & Mô",
        "04": "Block 2 — Bàn mổ & Mô",
        "05": "Block 2 — Bàn mổ & Mô",
        "06": "Block 3 — Tiền phẫu & ERAS",
        "07": "Block 3 — Tiền phẫu & ERAS",
        "08": "Block 4 — Hậu phẫu & Biến chứng",
        "09": "Block 4 — Hậu phẫu & Biến chứng",
        "10": "Block 4 — Hậu phẫu & Biến chứng",
        "11": "Block 4 — Hậu phẫu & Biến chứng",
        "12": "Block 5 — Thủ thuật & Cấp cứu",
        "13": "Block 5 — Thủ thuật & Cấp cứu",
        "14": "Block 5 — Thủ thuật & Cấp cứu",
        "15": "Block 5 — Thủ thuật & Cấp cứu",
        "16": "Block 6 — Ngoại Tiêu Hóa",
        "17": "Block 6 — Ngoại Tiêu Hóa",
        "18": "Block 6 — Ngoại Tiêu Hóa",
        "19": "Block 6 — Ngoại Tiêu Hóa",
        "20": "Block 6 — Ngoại Tiêu Hóa",
        "21": "Block 6 — Ngoại Tiêu Hóa",
        "22": "Block 6 — Ngoại Tiêu Hóa",
        "23": "Block 6 — Ngoại Tiêu Hóa",
        "24": "Block 6 — Ngoại Tiêu Hóa",
        "25": "Block 6 — Ngoại Tiêu Hóa",
        "26": "Block 6 — Ngoại Tiêu Hóa",
        "27": "Block 7 — Ngoại Gan - Mật - Tụy",
        "28": "Block 7 — Ngoại Gan - Mật - Tụy",
        "29": "Block 7 — Ngoại Gan - Mật - Tụy",
        "30": "Block 7 — Ngoại Gan - Mật - Tụy",
        "31": "Block 7 — Ngoại Gan - Mật - Tụy",
        "32": "Block 7 — Ngoại Gan - Mật - Tụy",
        "33": "Block 7 — Ngoại Gan - Mật - Tụy",
        "34": "Block 7 — Ngoại Gan - Mật - Tụy",
        "35": "Block 7 — Ngoại Gan - Mật - Tụy",
        "36": "Block 8 — Chấn thương Bụng",
        "37": "Block 8 — Chấn thương Bụng",
        "38": "Block 8 — Chấn thương Bụng",
        "39": "Block 8 — Chấn thương Bụng",
        "40": "Block 8 — Chấn thương Bụng",
        "41": "Block 9 — Lồng ngực & Mạch máu",
        "42": "Block 9 — Lồng ngực & Mạch máu",
        "43": "Block 9 — Lồng ngực & Mạch máu",
        "44": "Block 9 — Lồng ngực & Mạch máu",
        "45": "Block 9 — Lồng ngực & Mạch máu",
        "46": "Block 9 — Lồng ngực & Mạch máu",
        "47": "Block 9 — Lồng ngực & Mạch máu",
        "48": "Block 9 — Lồng ngực & Mạch máu",
        "49": "Block 9 — Lồng ngực & Mạch máu",
        "50": "Block 9 — Lồng ngực & Mạch máu",
        "51": "Block 9 — Lồng ngực & Mạch máu",
        "52": "Block 10 — Thận & Tiết niệu - Nam học",
        "53": "Block 10 — Thận & Tiết niệu - Nam học",
        "54": "Block 10 — Thận & Tiết niệu - Nam học",
        "55": "Block 10 — Thận & Tiết niệu - Nam học",
        "56": "Block 10 — Thận & Tiết niệu - Nam học",
        "57": "Block 10 — Thận & Tiết niệu - Nam học",
        "58": "Block 10 — Thận & Tiết niệu - Nam học",
        "59": "Block 10 — Thận & Tiết niệu - Nam học",
        "60": "Block 10 — Thận & Tiết niệu - Nam học",
        "61": "Block 10 — Thận & Tiết niệu - Nam học",
        "62": "Block 11 — Chấn thương Chỉnh hình",
        "63": "Block 11 — Chấn thương Chỉnh hình",
        "64": "Block 11 — Chấn thương Chỉnh hình",
        "65": "Block 11 — Chấn thương Chỉnh hình",
        "66": "Block 11 — Chấn thương Chỉnh hình",
        "67": "Block 11 — Chấn thương Chỉnh hình",
        "68": "Block 11 — Chấn thương Chỉnh hình",
        "69": "Block 11 — Chấn thương Chỉnh hình",
        "70": "Block 11 — Chấn thương Chỉnh hình",
        "71": "Block 11 — Chấn thương Chỉnh hình",
        "72": "Block 11 — Chấn thương Chỉnh hình",
        "73": "Block 11 — Chấn thương Chỉnh hình",
        "74": "Block 12 — Ngoại Thần kinh - Sọ não",
        "75": "Block 12 — Ngoại Thần kinh - Sọ não",
        "76": "Block 12 — Ngoại Thần kinh - Sọ não",
        "77": "Block 12 — Ngoại Thần kinh - Sọ não",
        "78": "Block 12 — Ngoại Thần kinh - Sọ não",
        "79": "Block 12 — Ngoại Thần kinh - Sọ não",
        "80": "Block 12 — Ngoại Thần kinh - Sọ não",
        "81": "Block 13 — Ngoại Nhi & Dị tật",
        "82": "Block 13 — Ngoại Nhi & Dị tật",
        "83": "Block 13 — Ngoại Nhi & Dị tật",
        "84": "Block 13 — Ngoại Nhi & Dị tật",
        "85": "Block 13 — Ngoại Nhi & Dị tật",
        "86": "Block 13 — Ngoại Nhi & Dị tật",
    }
    for d in sorted(ngoai_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        m_r = re.match(r"^SURG-(R\d+)", d.name, re.IGNORECASE)
        if m_r:
            lid = f"SURG-{m_r.group(1).upper()}"
            ch = "Block 5 — Hồi sức & Cấp cứu Ngoại khoa"
        else:
            m = re.match(r"^SURG-(\d+)([A-Za-z]?)", d.name, re.IGNORECASE) or re.match(r"^(\d+)([A-Za-z]?)", d.name)
            num_str = m.group(1) if m else "01"
            suffix = m.group(2).upper() if m and m.group(2) else ""
            lid = f"SURG-{int(num_str):02d}{suffix}"
            ch = chapter_map.get(f"{int(num_str):02d}", "Ngoại Khoa Lâm Sàng")
        content = ""
        lesson_json = d / "lesson.json"
        if lesson_json.exists():
            try:
                lj = json.loads(lesson_json.read_text(encoding="utf-8"))
                if lj.get("id"):
                    lid = lj.get("id")
                target = lj.get("lesson")
                if target and (d / target).exists():
                    content = (d / target).read_text(encoding="utf-8", errors="ignore")
            except Exception:
                pass
        # SURG-01D/E la ky nang doc CT bung, khong thuoc Block 1 vo trung
        if lid in ("SURG-01D", "SURG-01E"):
            ch = "Kỹ năng — Chẩn đoán hình ảnh CT bụng"
        if not content:
            mds = [f for f in d.iterdir() if f.suffix.lower() == ".md" and not any(x in f.name.lower() for x in ["knowledge_check", "research", "audit", "brief", "verify", "cards"])]
            if mds:
                content = mds[0].read_text(encoding="utf-8", errors="ignore")
        if not content.strip():
            continue
        fallback = d.name.split("_", 1)[1].replace("_", " ") if "_" in d.name else d.name
        title = extract_clinical_title(content, fallback)
        n_cards = count_clinical_cards(d)
        # Normalize image paths for web display
        folder_rel = f"ngoai_khoa_media/{d.name}"
        norm_content = normalize_image_paths(content, folder_rel)
        # Collect used media for sync
        used_media = set()
        for m in re.finditer(r'!\[.*?\]\(ngoai_khoa_media/[^/]+/images/([^)]+)\)', norm_content):
            used_media.add(m.group(1))
        img_pattern = '<img\\s+[^>]*src=["\']ngoai_khoa_media/[^/]+/images/([^"\']+)["\']'
        for m in re.finditer(img_pattern, norm_content, re.IGNORECASE):
            used_media.add(m.group(1))
        # Source is the lesson's images folder
        lesson_images_dir = d / "images"
        if lesson_images_dir.exists():
            sync_ngoai_media(lesson_images_dir, used_media, d.name)
        lessons.append({
            "id": lid,
            "specialty": "ngoai",
            "specialty_name": "Ngoại Khoa Thực Hành",
            "chapter": ch,
            "folder": d.name,
            "title": title,
            "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(norm_content.split()),
            "cards_count": n_cards,
            "has_cards": n_cards > 0,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    return lessons


def scan_clinical_chanthuong(chanthuong_dir: Path) -> list[dict]:
    """Mon Chan thuong chinh hinh — 5 category (thu tu hien thi co dinh): Y4, Barem Y6, Cac bai mo rong, Y6, Ky thuat ky nang.
    Folder: CT-15_Gay_co_xuong_dui / CT-KN-01_Bo_bot... ; lesson.json co the override id/chapter.
    Thu tu chapter KHONG phu thuoc thu tu gap trong folder (app.html/mobile.html nhom bai theo
    thu tu xuat hien trong data) — sort on dinh o day de "Barem Y6" luon dung ngay sau "Y4"."""
    if not chanthuong_dir.exists():
        return []
    lessons = []

    def chapter_for(lid: str) -> str:
        m_kn = re.match(r"^CT-KN-(\d+)", lid, re.IGNORECASE)
        if m_kn:
            return "Kỹ thuật kỹ năng"
        m_n = re.match(r"^CT-(\d+)", lid, re.IGNORECASE)
        if m_n:
            n = int(m_n.group(1))
            if 1 <= n <= 14:
                return "Y4"
            if 15 <= n <= 25:
                return "Các bài mở rộng"
            return "Y6"
        return "Y6"

    for d in sorted(chanthuong_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        m = re.match(r"^(CT-KN-\d+)", d.name, re.IGNORECASE) or re.match(r"^(CT-\d+)", d.name, re.IGNORECASE)
        lid = m.group(1).upper() if m else d.name
        ch = chapter_for(lid)
        content = ""
        lesson_json = d / "lesson.json"
        if lesson_json.exists():
            try:
                lj = json.loads(lesson_json.read_text(encoding="utf-8"))
                if lj.get("id"):
                    lid = lj.get("id")
                    ch = lj.get("chapter") or chapter_for(lid)
                target = lj.get("lesson")
                if target and (d / target).exists():
                    content = (d / target).read_text(encoding="utf-8", errors="ignore")
            except Exception:
                pass
        if not content:
            mds = [f for f in d.iterdir() if f.suffix.lower() == ".md" and not any(x in f.name.lower() for x in ["knowledge_check", "research", "audit", "brief", "verify", "cards"])]
            if mds:
                content = mds[0].read_text(encoding="utf-8", errors="ignore")
        if not content.strip():
            continue
        fallback = d.name.split("_", 1)[1].replace("_", " ") if "_" in d.name else d.name
        title = extract_clinical_title(content, fallback)
        n_cards = count_clinical_cards(d)
        # Normalize image paths for web display (nhu Ngoai khoa)
        folder_rel = f"chanthuong_media/{d.name}"
        norm_content = normalize_image_paths(content, folder_rel)
        # Collect used media for sync
        used_media = set()
        for m in re.finditer(r'!\[.*?\]\(chanthuong_media/[^/]+/images/([^)]+)\)', norm_content):
            used_media.add(m.group(1))
        img_pattern = '<img\\s+[^>]*src=["\']chanthuong_media/[^/]+/images/([^"\']+)["\']'
        for m in re.finditer(img_pattern, norm_content, re.IGNORECASE):
            used_media.add(m.group(1))
        # Source is the lesson's images folder
        lesson_images_dir = d / "images"
        if lesson_images_dir.exists():
            sync_chanthuong_media(lesson_images_dir, used_media, d.name)
        lessons.append({
            "id": lid,
            "specialty": "chanthuong",
            "specialty_name": "Chấn thương Chỉnh hình",
            "chapter": ch,
            "folder": d.name,
            "title": title,
            "author": "Đỗ Văn Ngọc Hưng",
            "word_count": len(norm_content.split()),
            "cards_count": n_cards,
            "has_cards": n_cards > 0,
            "content": norm_content,
            "folder_rel": folder_rel,
        })
    # Thu tu chapter hien thi co dinh (app.html/mobile.html nhom bai theo thu tu xuat hien
    # trong data nen sort o day quyet dinh vi tri nhom). Stable sort: giu nguyen thu tu bai
    # trong tung chapter; chapter la thi xep cuoi. Voi bai cu hien tai day la no-op vi thu
    # tu gap da khop (Y4, mo rong, Y6, KN).
    _CHAPTER_ORDER = ["Y4", "Barem Y6", "Các bài mở rộng", "Y6", "Kỹ thuật kỹ năng"]
    _rank = {c: i for i, c in enumerate(_CHAPTER_ORDER)}
    lessons.sort(key=lambda l: _rank.get(l["chapter"], len(_CHAPTER_ORDER)))
    return lessons


def build_payload(san_dir: Path, hoasinh_dir: Path, clin_san_dir: Path, clin_art_dir: Path, clin_fus_dir: Path, faq_dir: Path, ngoai_dir: Path, version: str, generated_at: str, sinhly_dir: Path = DEFAULT_SINHLY_DIR, giaiphau_dir: Path = DEFAULT_GIAIPHAU_DIR, chanthuong_dir: Path = DEFAULT_CLINICAL_CHANTHUONG_DIR) -> dict:
    curriculum = parse_ped_curriculum()
    discovered = scan_ped_files()
    ped_lessons, curriculum_summary = [], []
    for item in curriculum:
        disc = discovered.get(item["id"].upper(), {})
        has_ped, has_pedytb = bool(disc.get("ped_content")), bool(disc.get("pedytb_content"))
        curriculum_summary.append({**item, "has_ped": has_ped, "has_pedytb": has_pedytb,
                                   "cards_count": disc.get("cards_count", 0), "apkg_file": disc.get("apkg_file"),
                                   "folder_rel": disc.get("folder_rel", "")})
        if not (has_ped or has_pedytb):
            continue
        ped_lessons.append({
            **item, "specialty": "ped", "specialty_name": "Nhi Khoa",
            "has_ped": has_ped, "has_pedytb": has_pedytb, "has_cards": disc.get("cards_count", 0) > 0,
            "ped_file": disc.get("ped_file"), "ped_content": disc.get("ped_content", ""),
            "pedytb_file": disc.get("pedytb_file"), "pedytb_content": disc.get("pedytb_content", ""),
            "cards_count": disc.get("cards_count", 0),
            "apkg_file": disc.get("apkg_file"), "html_file": disc.get("html_file"),
            "folder_rel": disc.get("folder_rel", ""),
        })
    obgyn_lessons = scan_obgyn_files(san_dir)
    obgyn_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in obgyn_lessons))
    hoasinh_lessons = scan_hoasinh_files(hoasinh_dir)
    sinhly_lessons = scan_sinhly_files(sinhly_dir)
    giaiphau_lessons = scan_giaiphau_files(giaiphau_dir)
    giaiphau_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in giaiphau_lessons))
    sinhly_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in sinhly_lessons))
    hoasinh_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in hoasinh_lessons))
    
    # New clinical specialties
    san_clinical_lessons = scan_clinical_san(clin_san_dir)
    san_clinical_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in san_clinical_lessons))
    art_lessons = scan_clinical_art(clin_art_dir)
    art_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in art_lessons))
    fus_lessons = scan_clinical_fus(clin_fus_dir)
    fus_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in fus_lessons))
    faq_lessons = scan_faq_files(faq_dir)
    faq_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in faq_lessons))
    ngoai_lessons = scan_clinical_ngoai(ngoai_dir)
    ngoai_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in ngoai_lessons))
    chanthuong_lessons = scan_clinical_chanthuong(chanthuong_dir)
    ogs_lessons = scan_ogs_files(REPO_ROOT / "ogs")
    ogs_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in ogs_lessons))
    chanthuong_chapters = list(dict.fromkeys(lesson["chapter"] for lesson in chanthuong_lessons))
    
    total_all = len(ped_lessons) + len(obgyn_lessons) + len(hoasinh_lessons) + len(san_clinical_lessons) + len(art_lessons) + len(fus_lessons) + len(faq_lessons) + len(ngoai_lessons) + len(sinhly_lessons) + len(giaiphau_lessons) + len(chanthuong_lessons) + len(ogs_lessons)
    
    return {
        "metadata": {
            "title": "HungMed · Cẩm Nang Lâm Sàng & Giáo Trình Y Khoa",
            "author": "Đỗ Văn Ngọc Hưng",
            "version": version,
            "generated_at": generated_at,
            "total_curriculum": len(curriculum),
            "total_ped": len(ped_lessons),
            "total_ped_standard": sum(lesson["has_ped"] for lesson in ped_lessons),
            "total_pedytb": sum(lesson["has_pedytb"] for lesson in ped_lessons),
            "total_cards": sum(lesson["cards_count"] for lesson in ped_lessons),
            "total_obgyn": len(obgyn_lessons),
            "total_hoasinh": len(hoasinh_lessons),
            "total_sinhly": len(sinhly_lessons),
            "total_giaiphau": len(giaiphau_lessons),
            "total_san": len(san_clinical_lessons),
            "total_art": len(art_lessons),
            "total_fus": len(fus_lessons),
            "total_faq": len(faq_lessons),
            "total_ngoai": len(ngoai_lessons),
            "total_chanthuong": len(chanthuong_lessons),
            "total_ogs": len(ogs_lessons),
            "total_all": total_all,
            "blocks": PED_BLOCKS,
            "ped_blocks": PED_BLOCKS,
            "obgyn_chapters": obgyn_chapters,
            "hoasinh_chapters": hoasinh_chapters,
            "sinhly_chapters": sinhly_chapters,
            "giaiphau_chapters": giaiphau_chapters,
            "san_chapters": san_clinical_chapters,
            "art_chapters": art_chapters,
            "fus_chapters": fus_chapters,
            "faq_chapters": faq_chapters,
            "ngoai_chapters": ngoai_chapters,
            "chanthuong_chapters": chanthuong_chapters,
            "ogs_chapters": ogs_chapters,
        },
        "curriculum": curriculum_summary,
        "ped": ped_lessons,
        "obgyn": obgyn_lessons,
        "hoasinh": hoasinh_lessons,
        "sinhly": sinhly_lessons,
        "giaiphau": giaiphau_lessons,
        "san": san_clinical_lessons,
        "art": art_lessons,
        "fus": fus_lessons,
        "faq": faq_lessons,
        "ngoai": ngoai_lessons,
        "chanthuong": chanthuong_lessons,
        "ogs": ogs_lessons,
    }
def write_outputs(payload: dict) -> dict[str, int]:
    """Ghi data.js (index nhỏ) + data-<môn>.js (tải lazy) + CATALOG (ngoài cây deploy).
    Trả về kích thước (byte) từng file môn, để main() in log."""
    version = payload["metadata"]["version"]
    manifest = {key: {"file": fname, "count": len(payload[key])} for key, fname in SUBJECT_FILES}
    index = {"metadata": payload["metadata"], "curriculum": payload["curriculum"], "manifest": manifest}
    for key in SUBJECT_KEYS:
        index[key] = []
    js = ("/* Auto-generated by build_unified_med_library.py — KHÔNG sửa tay */\n"
          "window.HUNG_MED_DATA = " + json.dumps(index, ensure_ascii=False) + ";\n"
          + DATA_LOADER_JS +
          "window.PED_LIBRARY_DATA = { metadata: window.HUNG_MED_DATA.metadata, "
          "curriculum: window.HUNG_MED_DATA.curriculum, lessons: window.HUNG_MED_DATA.ped };\n"
          "window.SAN_KHOA_DATA = window.HUNG_MED_DATA.obgyn;\n"
          "window.HOA_SINH_DATA = window.HUNG_MED_DATA.hoasinh;\n"
          "window.SINH_LY_DATA = window.HUNG_MED_DATA.sinhly;\n"
          "window.GIAI_PHAU_DATA = window.HUNG_MED_DATA.giaiphau;\n"
          "window.CHAN_THUONG_DATA = window.HUNG_MED_DATA.chanthuong;\n")
    DATA_JS_PATH.write_text(js, encoding="utf-8")

    subject_sizes: dict[str, int] = {}
    for key, fname in SUBJECT_FILES:
        subject_js = ("/* Auto-generated by build_unified_med_library.py — KHÔNG sửa tay */\n"
                      "if (window.HUNG_MED_DATA && window.HUNG_MED_DATA.register) "
                      f"window.HUNG_MED_DATA.register({json.dumps(key)}, "
                      + json.dumps(payload[key], ensure_ascii=False) + ");\n")
        path = BASE_DIR / fname
        path.write_text(subject_js, encoding="utf-8")
        subject_sizes[key] = path.stat().st_size
    # Xóa file môn cũ không còn trong registry (tránh deploy file rác lỗi thời).
    for stale in BASE_DIR.glob("data-*.js"):
        if stale.name not in {fname for _, fname in SUBJECT_FILES}:
            stale.unlink()
            print(f"[INFO] xóa file môn cũ không còn trong registry: {stale.name}")

    # CATALOG: cùng payload, bản đọc được cho người/agent — KHÔNG nằm trong cây deploy
    # (file >25 MiB sẽ làm Cloudflare Pages từ chối cả deploy). Tool dùng nó: barem_audit.py.
    CATALOG_JSON_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    old_catalog = BASE_DIR / "CATALOG_PED_VIEWER.json"
    if old_catalog.exists():
        old_catalog.unlink()
        print("[INFO] xóa CATALOG_PED_VIEWER.json khỏi cây deploy (đã chuyển ra Bai hoc y khoa/)")

    checklist = CHECKLIST_PATH.read_text(encoding="utf-8")
    embedded = "const EMBEDDED_CURRICULUM = " + json.dumps(payload["curriculum"], ensure_ascii=False, indent=2) + ";"
    checklist, n = re.subn(r'const EMBEDDED_CURRICULUM = \[[\s\S]*?\n\];', lambda _: embedded, checklist, count=1)
    if n != 1:
        raise SystemExit("[BLOCK] checklist.html: không tìm thấy khối EMBEDDED_CURRICULUM")
    CHECKLIST_PATH.write_text(checklist, encoding="utf-8")

    tag = f'<script src="data.js?v={version}"></script>'
    for page in VERSIONED_PAGES:
        path = BASE_DIR / page
        text, n = DATA_JS_SRC_RE.subn(tag, path.read_text(encoding="utf-8"))
        if n != 1:
            raise SystemExit(f"[BLOCK] {page}: cần đúng 1 thẻ <script src=\"data.js...\">, thấy {n}")
        path.write_text(text, encoding="utf-8")

    # Guard: Cloudflare Pages từ chối deploy khi có file >25 MiB trong cây deploy.
    # File build tự sinh vượt hạn -> BLOCK build ngay (đừng để deploy kẹt im lặng như 07/12).
    built_paths = {DATA_JS_PATH, *[BASE_DIR / fname for _, fname in SUBJECT_FILES]}
    oversized = [p for p in sorted(BASE_DIR.rglob("*")) if p.is_file() and p.stat().st_size > CF_PAGES_MAX_FILE_BYTES]
    bad_built = [p for p in oversized if p in built_paths]
    if bad_built:
        raise SystemExit("[BLOCK] file build vượt 25 MiB (Cloudflare Pages sẽ từ chối deploy): "
                         + ", ".join(f"{p.name} ({p.stat().st_size} byte)" for p in bad_built))
    for p in oversized:
        print(f"[WARN] file trong cây deploy vượt 25 MiB: {p.relative_to(BASE_DIR)} ({p.stat().st_size} byte)")
    return subject_sizes


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--san-dir", type=Path, default=DEFAULT_SAN_KHOA_DIR, help="thư mục giáo trình Sản khoa (có index.json)")
    ap.add_argument("--hoasinh-dir", type=Path, default=DEFAULT_HOASINH_DIR, help="thư mục Hóa sinh (có index.json)")
    ap.add_argument("--sinhly-dir", type=Path, default=DEFAULT_SINHLY_DIR, help="thư mục Sinh lý học 2025 (có index.json)")
    ap.add_argument("--giaiphau-dir", type=Path, default=DEFAULT_GIAIPHAU_DIR, help="thư mục Giải phẫu học 2025 (có index.json)")
    ap.add_argument("--clin-san-dir", type=Path, default=DEFAULT_CLINICAL_SAN_DIR, help="thư mục Sản phụ khoa lâm sàng")
    ap.add_argument("--clin-art-dir", type=Path, default=DEFAULT_CLINICAL_ART_DIR, help="thư mục Hỗ trợ sinh sản ART")
    ap.add_argument("--clin-fus-dir", type=Path, default=DEFAULT_CLINICAL_FUS_DIR, help="thư mục Siêu âm thai")
    ap.add_argument("--faq-dir", type=Path, default=DEFAULT_FAQ_DIR, help="thư mục Các câu hỏi tự hỏi")
    ap.add_argument("--ngoai-dir", type=Path, default=DEFAULT_CLINICAL_NGOAI_DIR, help="thư mục Ngoại khoa thực hành")
    ap.add_argument("--chanthuong-dir", type=Path, default=DEFAULT_CLINICAL_CHANTHUONG_DIR, help="thư mục Chấn thương chỉnh hình")
    args = ap.parse_args(argv)
    now = datetime.now()
    payload = build_payload(args.san_dir, args.hoasinh_dir, args.clin_san_dir, args.clin_art_dir, args.clin_fus_dir, args.faq_dir, args.ngoai_dir, now.strftime("%Y%m%d_%H%M%S"), now.strftime("%Y-%m-%d %H:%M:%S"), args.sinhly_dir, args.giaiphau_dir, args.chanthuong_dir)
    subject_sizes = write_outputs(payload)
    m = payload["metadata"]
    print(f"[OK] data.js v{m['version']} ({DATA_JS_PATH.stat().st_size / 1e6:.2f} MB): "
          f"Tổng {m['total_all']} bài (Nhi {m['total_ped']} · Sản YTB {m['total_obgyn']} · Hóa sinh {m['total_hoasinh']} · Sinh lý {m.get('total_sinhly', 0)} · "
          f"Sản LS {m['total_san']} · ART {m['total_art']} · Siêu âm thai {m['total_fus']} · Câu hỏi {m['total_faq']} · Ngoại {m['total_ngoai']} · Giải phẫu {m.get('total_giaiphau', 0)} · Chấn thương {m.get('total_chanthuong', 0)})")
    print("[OK] data môn (tải lazy): " + " · ".join(f"{k} {subject_sizes[k] / 1e6:.2f} MB" for k, _ in SUBJECT_FILES))
    print(f"[OK] CATALOG_PED_VIEWER.json -> {CATALOG_JSON_PATH} ({CATALOG_JSON_PATH.stat().st_size / 1e6:.2f} MB, ngoài cây deploy)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
