"""Công cụ thêm dựng video bằng code - tải về máy ở lần dùng đầu, KHÔNG nằm trong repo của workspace.

  studio cong-cu ds                      danh sách công cụ + đã cài chưa
  studio cong-cu trang-thai [tên]        xem chi tiết 1 công cụ
  studio cong-cu cai <tên> [--cai-lai]   tải + cài (chỉ lần đầu)
  studio cong-cu chay <tên> [--cd | --trong <thư mục>] <chương trình> [tham số…]
                                         chạy python/node/bash trong môi trường của công cụ
                                         (ffmpeg, trình duyệt, thư viện đã sẵn; --cd = chạy trong thư mục công cụ,
                                         --trong = chạy trong thư mục làm việc; đường dẫn tương đối tính từ gốc workspace)
  studio cong-cu ban-sao animation-base <tên>
                                         tạo bản sao bộ hoạt hình để làm 1 video (.cache/animation-work/<tên>)

Mỗi công cụ được ghim theo commit, tải bản zip từ GitHub vào 05-CONG-CU-THEM/<thư mục> (nằm trong .gitignore).
ffmpeg/ffprobe lấy từ bản đóng gói sẵn của workspace; trình duyệt dựng hình (Chromium) nằm trong .cache/playwright.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from .common import CACHE, ROOT, LoiNguoiDung, bao
from .openmontage import _chuan_bi_bin, _tai, _uv

THEM = ROOT / "05-CONG-CU-THEM"
LA_WIN = os.name == "nt"
TRINH_DUYET = CACHE / "playwright"  # Chromium do Playwright tải, dùng chung cho các công cụ

CONG_CU: dict[str, dict] = {
    "onetake": {
        "ten": "onetake - video một cú máy liền mạch",
        "repo": "feitangyuan/onetake",
        "commit": "4e024be4c6c696b260f39a35aee6bd56d303b679",  # 2026-11-19
        "thu_muc": "onetake",
        "giay_phep": "PolyForm Noncommercial 1.0.0",
        "dung_luong": "~120MB mã + ~400MB thư viện/trình duyệt",
        "python": ["playwright==1.65.2", "numpy>=1.26", "scipy>=1.11", "pillow>=10", "matplotlib>=3.8",
                   "opencv-python-headless>=4.9"],
        "playwright": "chromium",
        "skill": "video-mot-canh-may",
    },
    "animation-base": {
        "ten": "ClaudeAnimationBase - hoạt hình nhân vật vẽ tay (p5.brush)",
        "repo": "JohnHeibel/ClaudeAnimationBase",
        "commit": "0ac8bf2b31942376cb6b8c4074715595d512acd2",  # 2026-09-24
        "thu_muc": "animation-base",
        "giay_phep": "MIT (riêng nhân vật Clawd thuộc Anthropic)",
        "dung_luong": "~8MB mã + ~30MB thư viện",
        "npm": True,
        "skill": "hoat-hinh-ve-tay",
    },
    "lemo-opuscar": {
        "ten": "Lemo-Opuscar - 99 phong cách phim làm bằng code",
        "repo": "lemomo-ai/lemo-opuscar",
        "commit": "439b98af08b04400f8fd8a8dd19cd773c0c96532",  # 2026-11-26
        "thu_muc": "lemo-opuscar",
        "giay_phep": "Code MIT · tài liệu CC BY-NC 4.0 (+ quyền dùng để làm phim, kể cả thương mại)",
        "dung_luong": "~150MB mã + ~400MB thư viện/trình duyệt",
        "opuscar": True,
        "skill": "phim-phong-cach",
    },
    "gbro": {
        "ten": "gbro-collage-broll - B-roll cắt dán giấy (chỉ dùng mẫu prompt)",
        "repo": "pyang5166/gbro-collage-broll",
        "commit": "a1a4ee2e2abf7d44e460026b706d0c72c2cf8a91",  # 2026-07-15
        "thu_muc": "gbro-collage-broll",
        "giay_phep": "MIT",
        "dung_luong": "~7MB",
        "skill": "broll-cat-dan",
    },
    "hyperframes-goc": {
        "ten": "HyperFrames - skill gốc của hãng (tài liệu tham khảo cho video-dong-html)",
        "repo": "heygen-com/hyperframes",
        "commit": "113b4d875d8fe05e711be928cdc7deaa0eff04a7",  # 2026-11-27, ứng với npm 0.9.102
        "thu_muc": "hyperframes-goc",
        "giay_phep": "Apache-2.0",
        "dung_luong": "~150MB tải, giữ lại ~6MB",
        "chi_lay": ["skills/", "README.md", "LICENSE"],
        "skill": "video-dong-html",
    },
}
# File hướng dẫn cho agent của repo gốc: cất đi để không lấn cách nói chuyện của workspace.
# Skill bọc tự chỉ đúng file cần đọc (vd AGENTS.md của Lemo-Opuscar vẫn giữ nguyên).
CAT_DI = ("CLAUDE.md",)


def _cc(ten: str) -> dict:
    if ten not in CONG_CU:
        raise LoiNguoiDung(f"Không có công cụ '{ten}'. Có: " + ", ".join(CONG_CU))
    return CONG_CU[ten]


def thu_muc(ten: str) -> Path:
    return THEM / _cc(ten)["thu_muc"]


def _marker(ten: str) -> Path:
    return thu_muc(ten) / ".ttomorrow-cai-xong.json"


def _python(ten: str) -> Path:
    return thu_muc(ten) / ".venv" / ("Scripts/python.exe" if LA_WIN else "bin/python")


def _bash() -> str:
    """bash để chạy script .sh. Trên Windows phải là Git Bash (bash trong System32 là WSL - không dùng được)."""
    if LA_WIN:
        for p in (os.environ.get("CLAUDE_CODE_GIT_BASH_PATH"), r"C:\Program Files\Git\bin\bash.exe",
                  r"C:\Program Files (x86)\Git\bin\bash.exe",
                  os.path.expandvars(r"%LOCALAPPDATA%\Programs\Git\bin\bash.exe")):
            if p and Path(p).exists():
                return p
        git = shutil.which("git")
        if git:
            p = Path(git).resolve().parent.parent / "bin" / "bash.exe"
            if p.exists():
                return str(p)
        raise LoiNguoiDung("Chưa có Git for Windows (cần Git Bash). Cài bằng: winget install Git.Git")
    return shutil.which("bash") or "/bin/sh"


def _node() -> str:
    node = shutil.which("node")
    if not node:
        raise LoiNguoiDung("Chưa có Node.js. Cài theo mục 'Cài đặt' của skill video-dong-html (Node 22 trở lên).")
    return node


def _npm() -> str:
    npm = shutil.which("npm") or shutil.which("npm.cmd")
    if not npm:
        raise LoiNguoiDung("Chưa có npm (đi kèm Node.js). Cài Node.js LTS trước.")
    return npm


def _tim_chrome() -> str | None:
    """Chrome/Edge có sẵn trên máy, nếu không có thì Chromium do Playwright tải về .cache/playwright."""
    ung_vien = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ] if LA_WIN else [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    ]
    for p in ung_vien:
        if Path(p).exists():
            return p
    if TRINH_DUYET.exists():
        ten_file = "chrome.exe" if LA_WIN else ("Chromium" if sys.platform == "darwin" else "chrome")
        for p in sorted(TRINH_DUYET.glob(f"chromium-*/**/{ten_file}"), reverse=True):
            if p.is_file():
                return str(p)
    return None


def moi_truong(ten: str) -> dict[str, str]:
    goc = thu_muc(ten)
    env = dict(os.environ)
    duong = [str(goc / "_bin"), str(goc / "node_modules" / ".bin")]
    if _python(ten).exists():
        duong.insert(0, str(_python(ten).parent))
        env["VIRTUAL_ENV"] = str(goc / ".venv")
    else:
        env.pop("VIRTUAL_ENV", None)  # đừng để môi trường của studio lẫn vào
    env["PATH"] = os.pathsep.join(duong + [env.get("PATH", "")])
    env["PLAYWRIGHT_BROWSERS_PATH"] = str(TRINH_DUYET)
    env.setdefault("HF_HOME", str(CACHE / "huggingface"))
    env["HF_HUB_DISABLE_TELEMETRY"] = "1"
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    if ten == "lemo-opuscar":
        env["LEMO_OPUSCAR_HOME"] = str(goc)
    if ten == "animation-base" and not env.get("CHROME_PATH"):
        c = _tim_chrome()
        if c:
            env["CHROME_PATH"] = c
    return env


def _giai_nen(ten: str) -> None:
    cc = _cc(ten)
    commit, dich = cc["commit"], thu_muc(ten)
    zip_path = CACHE / "tai" / f"{cc['thu_muc']}-{commit[:12]}.zip"
    if not zip_path.exists():
        _tai(f"https://codeload.github.com/{cc['repo']}/zip/{commit}", zip_path, f"mã nguồn {cc['repo']}")
    chi_lay = cc.get("chi_lay")
    with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
        goc = Path(tmp).resolve()
        with zipfile.ZipFile(zip_path) as z:
            ten_file = z.namelist()
            for t in ten_file:  # chặn file zip ghi ra ngoài thư mục
                if not (goc / t).resolve().is_relative_to(goc):
                    raise LoiNguoiDung("File mã nguồn tải về không hợp lệ.")
            if chi_lay:
                ten_file = [t for t in ten_file if any(t.split("/", 1)[-1].startswith(c) for c in chi_lay)]
            z.extractall(goc, ten_file)
        trong = next(goc.iterdir())
        if dich.exists():  # bản cũ do chính lệnh này tạo -> cất vào .cache, không xóa
            cat = CACHE / "cong-cu-cu" / f"{cc['thu_muc']}-{_dt.datetime.now():%Y%m%d-%H%M%S}"
            cat.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dich), str(cat))
        dich.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(trong), str(dich))
    for t in CAT_DI:
        if (dich / t).exists():
            (dich / t).rename(dich / f"{Path(t).stem}.goc.md")
    (dich / ".ttomorrow-commit").write_text(commit, encoding="utf-8")


def _chay(cmd: list[str], ten: str, cwd: Path | None = None) -> None:
    r = subprocess.run(cmd, cwd=cwd or thu_muc(ten), env=moi_truong(ten))
    if r.returncode:
        raise LoiNguoiDung(f"Bước cài '{Path(cmd[0]).name} {' '.join(cmd[1:3])}…' bị lỗi (mã {r.returncode}). "
                           "Kiểm tra mạng rồi chạy lại: studio cong-cu cai " + ten)


def _cai_python(ten: str, goi: list[str]) -> None:
    uv, py = _uv(), _python(ten)
    if not py.exists():
        subprocess.run([uv, "venv", "--python", sys.executable, str(thu_muc(ten) / ".venv")], check=True)
    bao(f"⏳ Đang cài thư viện Python cho {ten}…")
    _chay([uv, "pip", "install", "--python", str(py), *goi], ten)


def _cai_trinh_duyet(ten: str, loai: str) -> None:
    bao("⏳ Đang tải trình duyệt dựng hình (Chromium, ~150MB, chỉ lần đầu)…")
    if loai == "chromium":
        _chay([str(_python(ten)), "-m", "playwright", "install", "chromium"], ten)


def _cai_opuscar(ten: str) -> None:
    goc = thu_muc(ten)
    setup = goc / "plugin" / "skills" / "lemo-opuscar" / "scripts" / "setup.sh"
    bao("⏳ Đang cài thư viện cho Lemo-Opuscar (Node + Python + trình duyệt, lần đầu 5-10 phút)…")
    _chay([_bash(), str(setup), "deps"], ten)


def _da_cai(ten: str) -> dict | None:
    try:
        info = json.loads(_marker(ten).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    cc = _cc(ten)
    if info.get("commit") != cc["commit"] or info.get("python") != cc.get("python"):
        return None
    return info


def lenh_cai(a) -> None:
    ten = a.ten
    cc = _cc(ten)
    if _da_cai(ten) and not a.cai_lai:
        bao(f"✅ {cc['ten']} đã cài sẵn.")
        bao(f"KET QUA: {thu_muc(ten)}")
        return
    bao(f"⏳ Đang cài {cc['ten']} ({cc['dung_luong']}).")
    try:
        commit_dang_co = (thu_muc(ten) / ".ttomorrow-commit").read_text(encoding="utf-8").strip()
    except OSError:
        commit_dang_co = ""
    if a.cai_lai or commit_dang_co != cc["commit"]:
        _giai_nen(ten)
    if cc.get("python") or cc.get("opuscar") or cc.get("npm"):
        _chuan_bi_bin(thu_muc(ten) / "_bin")  # ffmpeg + ffprobe của workspace
    if cc.get("python"):
        _cai_python(ten, cc["python"])
    if cc.get("playwright"):
        _cai_trinh_duyet(ten, cc["playwright"])
    if cc.get("npm"):
        _node()
        lock = (thu_muc(ten) / "package-lock.json").exists()
        _chay([_npm(), "ci" if lock else "install", "--no-audit", "--no-fund", "--loglevel=error"], ten)
        if not _tim_chrome():
            # máy không có Chrome/Edge (hiếm trên Windows): tải Chromium dùng chung
            _chay([_npm(), "exec", "--yes", "playwright@1.65.1", "--", "install", "chromium"], ten)
    if cc.get("opuscar"):
        _cai_opuscar(ten)
    _marker(ten).write_text(json.dumps({"commit": cc["commit"], "python": cc.get("python"),
                                        "ngay": _dt.date.today().isoformat()}, ensure_ascii=False, indent=2),
                            encoding="utf-8")
    bao(f"✅ Đã cài xong {cc['ten']}.")
    bao("THONG TIN: " + json.dumps({"cong_cu": ten, "commit": cc["commit"][:12], "skill": cc["skill"]}, ensure_ascii=False))
    bao(f"KET QUA: {thu_muc(ten)}")


def _mot_dong(ten: str) -> dict:
    cc = _cc(ten)
    tt = {"ten": ten, "mo_ta": cc["ten"], "da_cai": bool(_da_cai(ten)), "skill": cc["skill"],
          "giay_phep": cc["giay_phep"], "commit": cc["commit"][:12]}
    if ten == "animation-base":
        tt["trinh_duyet"] = _tim_chrome() or "chưa có"
    return tt


def lenh_ds(a) -> None:
    ds = [_mot_dong(t) for t in CONG_CU]
    for d in ds:
        bao(f"{'✅' if d['da_cai'] else '⬜'} {d['ten']:16} {d['mo_ta']}  (skill {d['skill']})")
    bao("THONG TIN: " + json.dumps(ds, ensure_ascii=False))
    bao(f"KET QUA: {THEM}")


def lenh_trang_thai(a) -> None:
    if not a.ten:
        lenh_ds(a)
        return
    d = _mot_dong(a.ten)
    if not d["da_cai"]:
        bao(f"ℹ️  {d['mo_ta']} chưa cài. Chạy: studio cong-cu cai {a.ten}")
    else:
        bao(f"✅ {d['mo_ta']} đã sẵn sàng.")
    bao("THONG TIN: " + json.dumps(d, ensure_ascii=False))
    bao(f"KET QUA: {thu_muc(a.ten)}")


def lenh_ban_sao(a) -> None:
    """Bản sao bộ hoạt hình cho 1 video: studio.html + src/ (cảnh của Clawd/linh vật), dùng chung node_modules gốc."""
    ten = a.ten
    if ten != "animation-base":
        raise LoiNguoiDung("Chỉ animation-base cần bản sao làm việc.")
    if not _da_cai(ten):
        raise LoiNguoiDung("Công cụ animation-base chưa cài. Chạy trước: studio cong-cu cai animation-base")
    import re

    ten_viec = re.sub(r"[^a-z0-9-]+", "-", a.ten_viec.lower()).strip("-") or "video"
    goc, dich = thu_muc(ten), CACHE / "animation-work" / ten_viec
    if dich.exists():
        raise LoiNguoiDung(f"Đã có bản sao '{ten_viec}'. Làm tiếp trong đó, hoặc đặt tên khác.")
    dich.mkdir(parents=True)
    shutil.copytree(goc / "src", dich / "src")
    nm = Path(os.path.relpath(goc / "node_modules", dich)).as_posix()
    html = (goc / "studio.html").read_text(encoding="utf-8").replace('src="node_modules/', f'src="{nm}/')
    (dich / "studio.html").write_text(html, encoding="utf-8")
    (dich / "assets").mkdir()
    bao(f"✅ Đã tạo bản sao làm việc '{ten_viec}'. Cảnh viết trong src/scenes/, hướng dẫn: {goc / 'ANIMATION_GUIDE.md'}")
    bao(f"KET QUA: {dich}")


def _tuyet_doi(x: str) -> str:
    """Tham số là đường dẫn tương đối có thật trong workspace -> đổi sang tuyệt đối (để đổi thư mục chạy vẫn đúng)."""
    if x.startswith("-") or Path(x).is_absolute():
        return x
    p = ROOT / x
    return str(p) if p.exists() else x


def lenh_chay(a) -> None:
    tham_so = list(a.tham_so)
    if not tham_so:
        raise LoiNguoiDung("Thiếu tên công cụ. Ví dụ: studio cong-cu chay onetake python scripts/render.py --help")
    ten, tham_so = tham_so[0], tham_so[1:]
    _cc(ten)
    if not _da_cai(ten):
        raise LoiNguoiDung(f"Công cụ {ten} chưa cài. Chạy trước: studio cong-cu cai {ten}")
    cwd = ROOT
    if tham_so and tham_so[0] == "--cd":
        cwd, tham_so = thu_muc(ten), tham_so[1:]
    elif tham_so and tham_so[0] == "--trong":
        if len(tham_so) < 2:
            raise LoiNguoiDung("Thiếu thư mục sau --trong.")
        cwd = Path(_tuyet_doi(tham_so[1]))
        if not cwd.is_dir():
            raise LoiNguoiDung(f"Không thấy thư mục làm việc: {tham_so[1]}")
        tham_so = tham_so[2:]
    if tham_so and tham_so[0] == "--":
        tham_so = tham_so[1:]
    if not tham_so:
        raise LoiNguoiDung("Thiếu lệnh cần chạy (python / node / bash …).")
    ct = tham_so[0]
    if ct in ("python", "python3"):
        if not _python(ten).exists():
            raise LoiNguoiDung(f"Công cụ {ten} không có môi trường Python riêng.")
        tham_so[0] = str(_python(ten))
    elif ct == "node":
        tham_so[0] = _node()
    elif ct in ("bash", "sh"):
        tham_so[0] = _bash()
    elif ct in ("ffmpeg", "ffprobe"):
        tham_so[0] = str(thu_muc(ten) / "_bin" / (ct + (".exe" if LA_WIN else "")))
    else:
        raise LoiNguoiDung("Chỉ chạy được: python, node, bash/sh, ffmpeg, ffprobe.")
    if cwd != ROOT:
        tham_so = [tham_so[0]] + [_tuyet_doi(x) for x in tham_so[1:]]
    r = subprocess.run(tham_so, cwd=cwd, env=moi_truong(ten))
    if r.returncode:
        raise SystemExit(r.returncode)
