"""Hiệu ứng giữ chân người xem: lọc màu đồng bộ, zoom nhấn (punch-in), thanh tiến độ."""
from __future__ import annotations

import argparse
import shutil
import tempfile
from pathlib import Path

from PIL import Image

from .common import (ANH_EXT, VIDEO_EXT, LoiNguoiDung, bao, chay_ffmpeg, dinh_dang_tg, doc_thong_tin, file_ra,
                     ket_qua, liet_ke, mau_rgb, thoi_gian, tim_file)
from .image import _ext_ra, luu_anh, mo_anh
from .video import MA_HOA, _video, chan

# ---------------------------------------------------------------- lọc màu
KIEU_MAU = {
    "tu-nhien": "Cân sáng và nét nhẹ, giữ chuẩn màu gốc — hợp bán hàng thời trang, mỹ phẩm, sản phẩm cần đúng màu",
    "am-ap": "Tông nắng vàng dịu, ấm cúng — hợp quán cà phê, đồ ăn/F&B, tiệm bánh, vlog đời sống",
    "trong-treo": "Sáng sạch, hơi mát nhẹ vùng tối — hợp skincare, spa, công nghệ, đồ gia dụng tối giản",
    "phim-co": "Màu hoài niệm, viền tối nhẹ (vignette) — hợp vlog kể chuyện, đồ thủ công, thời trang vintage",
    "tuong-phan": "Nổi khối rõ nét, sâu vùng tối — hợp review công nghệ, thể thao, sự kiện, mở hộp cận cảnh",
    "den-trang": "Đơn sắc thanh lịch, nhấn ánh sáng — hợp kể chuyện thương hiệu, hậu trường, khoảnh khắc cảm xúc",
    "tuoi-sang": "Sáng rực vừa phải, tràn năng lượng — hợp video khuyến mãi, đồ ăn vặt, phụ kiện, khai trương",
}


def _loc_mau_filter(kieu: str, muc: float) -> str:
    """Tạo chuỗi filter màu ffmpeg tỉ lệ theo độ mạnh `muc` (0-1), tránh làm lệch màu da/sản phẩm."""
    if kieu not in KIEU_MAU:
        raise LoiNguoiDung(f"Kiểu màu '{kieu}' chưa có. Chọn một trong: {', '.join(KIEU_MAU)}")
    if not 0.0 <= muc <= 1.0:
        raise LoiNguoiDung("Độ mạnh --muc phải nằm trong khoảng 0 đến 1 (mặc định 0.6).")
    if muc == 0.0:
        return "null"

    m = muc
    if kieu == "tu-nhien":
        return (
            f"eq=contrast={1 + 0.08 * m:.4f}:brightness={0.015 * m:.4f}"
            f":saturation={1 + 0.06 * m:.4f}:gamma={1 + 0.03 * m:.4f},"
            f"unsharp=5:5:{0.35 * m:.3f}:5:5:0"
        )
    if kieu == "am-ap":
        return (
            f"eq=contrast={1 + 0.06 * m:.4f}:brightness={0.015 * m:.4f}"
            f":saturation={1 + 0.10 * m:.4f}:gamma={1 + 0.04 * m:.4f},"
            f"colorbalance=rs={0.04 * m:.4f}:gs={0.01 * m:.4f}:bs={-0.05 * m:.4f}"
            f":rm={0.08 * m:.4f}:gm={0.03 * m:.4f}:bm={-0.08 * m:.4f}"
            f":rh={0.07 * m:.4f}:gh={0.03 * m:.4f}:bh={-0.06 * m:.4f}"
        )
    if kieu == "trong-treo":
        return (
            f"eq=contrast={1 + 0.07 * m:.4f}:brightness={0.035 * m:.4f}"
            f":saturation={1 + 0.05 * m:.4f}:gamma={1 + 0.06 * m:.4f},"
            f"colorbalance=rs={-0.03 * m:.4f}:gs={0.01 * m:.4f}:bs={0.05 * m:.4f}"
            f":rm={-0.02 * m:.4f}:gm={0.02 * m:.4f}:bm={0.05 * m:.4f}"
            f":rh={0.01 * m:.4f}:gh={0.02 * m:.4f}:bh={0.03 * m:.4f}"
        )
    if kieu == "phim-co":
        y0 = 0.05 * m
        y25 = 0.25 + 0.01 * m
        y75 = 0.75 - 0.01 * m
        y1 = 1.0 - 0.04 * m
        goc_vignette = max(0.05, 0.42 * m)
        return (
            f"curves=m='0/{y0:.4f} 0.25/{y25:.4f} 0.75/{y75:.4f} 1/{y1:.4f}',"
            f"eq=contrast={1 + 0.06 * m:.4f}:saturation={1 - 0.18 * m:.4f}:gamma={1 + 0.02 * m:.4f},"
            f"colorbalance=rs={-0.02 * m:.4f}:gs={0.03 * m:.4f}:bs={0.04 * m:.4f}"
            f":rm={0.05 * m:.4f}:gm={0.02 * m:.4f}:bm={-0.05 * m:.4f}"
            f":rh={0.09 * m:.4f}:gh={0.05 * m:.4f}:bh={-0.07 * m:.4f},"
            f"vignette=angle={goc_vignette:.4f}"
        )
    if kieu == "tuong-phan":
        y25 = 0.25 - 0.05 * m
        y75 = 0.75 + 0.05 * m
        return (
            f"curves=m='0/0 0.25/{y25:.4f} 0.75/{y75:.4f} 1/1',"
            f"eq=contrast={1 + 0.16 * m:.4f}:saturation={1 + 0.06 * m:.4f},"
            f"unsharp=5:5:{0.45 * m:.3f}:5:5:0"
        )
    if kieu == "den-trang":
        y25 = 0.25 - 0.04 * m
        y75 = 0.75 + 0.04 * m
        return (
            f"hue=s=0,"
            f"curves=m='0/0 0.25/{y25:.4f} 0.75/{y75:.4f} 1/1',"
            f"eq=contrast={1 + 0.22 * m:.4f}:brightness={0.01 * m:.4f}"
        )
    # tuoi-sang
    return (
        f"eq=contrast={1 + 0.09 * m:.4f}:brightness={0.045 * m:.4f}"
        f":saturation={1 + 0.26 * m:.4f}:gamma={1 + 0.08 * m:.4f},"
        f"colorbalance=rm={0.03 * m:.4f}:gm={0.02 * m:.4f}:bm={-0.02 * m:.4f}"
        f":rh={0.03 * m:.4f}:gh={0.02 * m:.4f}:bh=0"
    )


def _loc_mau_anh(f: Path, kieu: str, muc: float, vf: str) -> Path:
    """Áp bộ màu ffmpeg lên một ảnh (giữ nguyên định dạng jpg/png và kênh trong suốt nếu có)."""
    im = mo_anh(f)
    co_alpha = im.mode in ("RGBA", "LA", "P") and "A" in im.convert("RGBA").getbands()
    alpha = im.convert("RGBA").split()[-1] if co_alpha else None
    td = Path(tempfile.mkdtemp(prefix="studio_mau_"))
    try:
        vao = td / "vao.png"
        ra = td / "ra.png"
        im.convert("RGB").save(vao)
        chay_ffmpeg(["-i", "vao.png", "-vf", vf, "-frames:v", "1", "ra.png"], cwd=td)
        kq = Image.open(ra).convert("RGB")
        if alpha is not None:
            kq = kq.convert("RGBA")
            kq.putalpha(alpha)
        ext = _ext_ra(f)
        out = file_ra(f, f"mau-{kieu}", ext)
        luu_anh(kq, out)
        return out
    finally:
        shutil.rmtree(td, ignore_errors=True)


def lenh_loc_mau(a) -> None:
    vf = _loc_mau_filter(a.kieu, float(a.muc))
    p = tim_file(a.file)
    if p.is_dir():
        files = liet_ke(a.file, ANH_EXT)
        outs = []
        for f in files:
            outs.append(_loc_mau_anh(f, a.kieu, float(a.muc), vf))
            bao(f"✅ {f.name}")
        ket_qua(outs, kieu=a.kieu, muc=a.muc, so_anh=len(outs))
        return

    ext = p.suffix.lower()
    if ext in ANH_EXT:
        bao(f"⏳ Đang chỉnh màu ảnh kiểu '{a.kieu}' (mức {a.muc:g})...")
        out = _loc_mau_anh(p, a.kieu, float(a.muc), vf)
        ket_qua(out, kieu=a.kieu, muc=a.muc)
        return

    if ext in VIDEO_EXT:
        info = doc_thong_tin(p)
        if not info.co_hinh:
            raise LoiNguoiDung(f"File '{p.name}' không có hình ảnh để chỉnh màu.")
        out = file_ra(p, f"mau-{a.kieu}", ".mp4")
        maps = ["-map", "0:v"] + (["-map", "0:a"] if info.co_tieng else [])
        chay_ffmpeg(
            ["-i", str(p), "-vf", f"{vf},format=yuv420p", *maps, *MA_HOA, str(out)],
            mo_ta=f"Chỉnh màu video kiểu '{a.kieu}' (mức {a.muc:g})",
        )
        ket_qua(out, kieu=a.kieu, muc=a.muc, kich_thuoc=f"{info.rong}x{info.cao}")
        return

    raise LoiNguoiDung(f"File '{p.name}' không phải video hay ảnh (hỗ trợ mp4/mov/jpg/png/webp...).")


# ---------------------------------------------------------------- zoom nhấn (punch-in)
_TAM_Y = {"tren": 0.18, "giua": 0.5, "duoi": 0.82}


def _doc_cac_moc(tai: str, thoi_luong: float) -> list[float]:
    raw = (tai or "").strip()
    if not raw:
        raise LoiNguoiDung("Cần truyền ít nhất 1 mốc thời gian cho --tai, ví dụ: --tai \"2.5,7,12.3\".")
    mocs: list[float] = []
    for phan in raw.split(","):
        s = phan.strip()
        if not s:
            raise LoiNguoiDung(f"Danh sách mốc --tai '{tai}' có mục trống. Ví dụ đúng: \"2.5,7,12.3\".")
        t = thoi_gian(s)
        if t is None or t < 0:
            raise LoiNguoiDung(f"Mốc thời gian '{s}' không hợp lệ (phải >= 0).")
        if t >= thoi_luong:
            raise LoiNguoiDung(
                f"Mốc {dinh_dang_tg(t)} vượt quá độ dài video ({dinh_dang_tg(thoi_luong)})."
            )
        mocs.append(t)
    return sorted(mocs)


def lenh_zoom_nhan(a) -> None:
    p = _video(a.video)
    info = doc_thong_tin(p)
    if not info.co_hinh or info.thoi_luong <= 0:
        raise LoiNguoiDung(f"Không đọc được hình ảnh hoặc độ dài của '{p.name}'.")

    do = float(a.do)
    giu = float(a.giu)
    if not 1.02 <= do <= 3.0:
        raise LoiNguoiDung("Độ phóng --do phải nằm trong khoảng 1.02 đến 3.0 (mặc định 1.15).")
    if not 0.0 <= giu <= 30.0:
        raise LoiNguoiDung("Thời gian giữ --giu phải từ 0 đến 30 giây (mặc định 0.6).")
    if a.vi_tri not in _TAM_Y:
        raise LoiNguoiDung(f"Vị trí tâm '{a.vi_tri}' không hợp lệ. Chọn: giua, tren, duoi.")

    mocs = _doc_cac_moc(a.tai, info.thoi_luong)
    w, h = chan(info.rong), chan(info.cao)
    tin = 0.18   # phóng to nhanh nhưng mượt (cosine ease)
    tout = 0.25  # trả về khung gốc êm

    # Các khoảng nửa mở [t0, t1), [t1, t2), [t2, t3) rời nhau hoàn toàn để tránh nhảy khung ở điểm biên
    envs: list[str] = []
    for t0 in mocs:
        t1 = t0 + tin
        t2 = t1 + giu
        t3 = t2 + tout
        doan = [
            f"gte(t,{t0:.3f})*lt(t,{t1:.3f})*(0.5-0.5*cos(PI*(t-{t0:.3f})/{tin:.3f}))",
        ]
        if giu > 0:
            doan.append(f"gte(t,{t1:.3f})*lt(t,{t2:.3f})")
        doan.append(
            f"gte(t,{t2:.3f})*lt(t,{t3:.3f})*(0.5+0.5*cos(PI*(t-{t2:.3f})/{tout:.3f}))"
        )
        envs.append("+".join(doan))

    z_expr = f"1+{do - 1:.4f}*clip({'+'.join(envs)},0,1)"
    ay = _TAM_Y[a.vi_tri]
    vf = (
        f"format=yuv444p,"
        f"scale=w='max({w},ceil({w}*({z_expr})))':h='max({h},ceil({h}*({z_expr})))':eval=frame:flags=bicubic,"
        f"crop=w={w}:h={h}:x='(iw-{w})*0.5':y='(ih-{h})*{ay:g}',"
        f"format=yuv420p,setsar=1"
    )
    out = file_ra(p, "zoom-nhan", ".mp4")
    maps = ["-map", "0:v"] + (["-map", "0:a"] if info.co_tieng else [])
    chay_ffmpeg(
        ["-i", str(p), "-vf", vf, *maps, *MA_HOA, str(out)],
        mo_ta=f"Tạo hiệu ứng zoom nhấn x{do:g} tại {len(mocs)} mốc",
    )
    ket_qua(out, so_moc=len(mocs), do=do, giu=giu, vi_tri=a.vi_tri, kich_thuoc=f"{w}x{h}")


# ---------------------------------------------------------------- thanh tiến độ
def lenh_thanh_tien_do(a) -> None:
    p = _video(a.video)
    info = doc_thong_tin(p)
    if not info.co_hinh or info.thoi_luong <= 0:
        raise LoiNguoiDung(f"Không đọc được hình ảnh hoặc độ dài của '{p.name}'.")

    day = int(a.day)
    if day < 1 or day > max(2, info.cao // 5):
        raise LoiNguoiDung(f"Độ dày thanh --day phải từ 1 đến {max(2, info.cao // 5)} pixel (mặc định 8).")
    if a.vi_tri not in ("tren", "duoi"):
        raise LoiNguoiDung("Vị trí --vi-tri chỉ nhận: tren hoặc duoi.")

    r, g, b = mau_rgb(a.mau)
    hex_mau = f"0x{r:02X}{g:02X}{b:02X}"
    w, h = chan(info.rong), chan(info.cao)
    fps = info.fps if info.fps and info.fps > 0 else 30.0
    D = info.thoi_luong
    y = 0 if a.vi_tri == "tren" else max(0, h - day)

    fc = (
        f"[0:v]scale={w}:{h},setsar=1,drawbox=x=0:y={y}:w={w}:h={day}:color=black@0.35:t=fill[bg];"
        f"color=c={hex_mau}:s={w}x{day}:r={fps:g}[bar];"
        f"[bg][bar]overlay=x='-{w}+{w}*min(1,t/{D:.3f})':y={y}:shortest=1,format=yuv420p[v]"
    )
    out = file_ra(p, "tien-do", ".mp4")
    maps = ["-map", "[v]"] + (["-map", "0:a"] if info.co_tieng else [])
    chay_ffmpeg(
        ["-i", str(p), "-filter_complex", fc, *maps, *MA_HOA, str(out)],
        mo_ta=f"Thêm thanh tiến độ ở {a.vi_tri} (dày {day}px)",
    )
    ket_qua(out, vi_tri=a.vi_tri, mau=f"#{r:02X}{g:02X}{b:02X}", day=day, kich_thuoc=f"{w}x{h}")


# ---------------------------------------------------------------- đăng ký lệnh CLI
def them_lenh(L, VI_TRI) -> None:  # noqa: ARG001
    ghi_chu_mau = "\n".join(f"  {k:<11} {v}" for k, v in KIEU_MAU.items())

    p = L("loc-mau", lenh_loc_mau, "Chỉnh màu đồng bộ cho video hoặc ảnh (giữ màu da/sản phẩm tự nhiên)")
    p.formatter_class = argparse.RawDescriptionHelpFormatter
    p.epilog = f"Gợi ý chọn kiểu màu theo ngành:\n{ghi_chu_mau}"
    p.add_argument("file", help="file video, ảnh, hoặc thư mục ảnh")
    p.add_argument("--kieu", required=True, choices=list(KIEU_MAU),
                   help="kiểu màu (xem gợi ý ngành bên dưới)")
    p.add_argument("--muc", type=float, default=0.6,
                   help="độ mạnh bộ màu từ 0 đến 1 (mặc định 0.6)")

    p = L("zoom-nhan", lenh_zoom_nhan, "Phóng to nhấn mạnh (punch-in) mượt tại các mốc thời gian chỉ định")
    p.add_argument("video", help="file video đầu vào")
    p.add_argument("--tai", required=True,
                   help="các mốc giây cần zoom, ngăn bằng dấu phẩy, ví dụ: \"2.5,7,12.3\" hoặc \"0:02.5,0:07\"")
    p.add_argument("--do", type=float, default=1.15,
                   help="độ phóng to 1.02-3.0 (mặc định 1.15 = phóng 15%%)")
    p.add_argument("--giu", type=float, default=0.6,
                   help="thời gian giữ khung phóng to tính bằng giây (mặc định 0.6)")
    p.add_argument("--vi-tri", default="giua", choices=["giua", "tren", "duoi"],
                   help="tâm phóng to: giua (mặc định) | tren (mặt/tiêu đề) | duoi (sản phẩm/tay)")

    p = L("thanh-tien-do", lenh_thanh_tien_do, "Thêm thanh tiến độ chạy từ trái sang phải theo thời gian video")
    p.add_argument("video", help="file video đầu vào")
    p.add_argument("--vi-tri", default="tren", choices=["tren", "duoi"],
                   help="vị trí thanh: tren (mặc định, tránh nút TikTok) | duoi")
    p.add_argument("--mau", default="#FFD400",
                   help="màu thanh: mã #RRGGBB hoặc tên trang/den/vang/do/xanh... (mặc định #FFD400)")
    p.add_argument("--day", type=int, default=8,
                   help="độ dày thanh tính bằng pixel (mặc định 8)")
