"""Kiểm tra vị trí thực của chữ, logo, nhãn và phụ đề trên khung đã giải mã."""
import io
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from studio.common import chay_ffmpeg, ffmpeg_exe


def _kiem_vi_tri(*cac_vung, tach_o_giua=False, giay=0.4):
    """Mỗi vùng là khoảng x/y cho phép của lớp phủ trên nền trơn (phần khung)."""
    def kiem(files):
        video = next(p for p in files if p.suffix == ".mp4")
        frame = subprocess.check_output([
            ffmpeg_exe(), "-loglevel", "error", "-ss", str(giay), "-i", str(video),
            "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-",
        ])
        with Image.open(io.BytesIO(frame)) as im:
            w, h = im.size
            rgb = np.asarray(im.convert("RGB"), dtype=np.int16)
            lop_phu = np.abs(rgb - rgb[0, 0]).max(axis=2) > 70
        for i, (trai, tren, phai, duoi) in enumerate(cac_vung):
            y0 = h // 2 if tach_o_giua and i else 0
            y1 = h // 2 if tach_o_giua and not i else h
            y, x = np.nonzero(lop_phu[y0:y1])
            if x.size < 20:
                return "Không tìm thấy chữ hoặc logo trong khung đã giải mã."
            hop = x.min(), y.min() + y0, x.max(), y.max() + y0
            if not (hop[0] >= int(trai * w)-1 and hop[2] <= round(phai * w)+1 and
                    hop[1] >= int(tren * h)-1 and hop[3] <= round(duoi * h)+1):
                return f"Lớp phủ tại {hop} ra ngoài vùng mong đợi trên khung {w}×{h}."
        return None
    return kiem


def ca(m, kt):
    g = Path(m["video_doc"]).parent / "Vùng an toàn C6"
    g.mkdir(exist_ok=True)
    nen, anh, logo, srt = (g / ten for ten in ("Nền xám.mp4", "Nền.png", "Logo.png", "Lời.srt"))

    def tao_mau():
        if not nen.exists():
            chay_ffmpeg(["-f", "lavfi", "-i", "color=gray:s=360x640:r=10:d=1", "-c:v", "libx264", str(nen)])
        Image.new("RGB", (360, 640), "black").save(anh)
        Image.new("RGB", (120, 60), "white").save(logo)
        srt.write_text("1\n00:00:00,000 --> 00:00:01,000\nƯu đãi\n", encoding="utf-8")

    chu = ["chu", str(nen), "--noi-dung", "Ưu đãi"]
    logo_tren = ["logo", str(nen), str(logo), "--vung-an-toan", "tiktok"]
    album = ["anh-thanh-video", str(anh), "--chu", "Ưu đãi", "--giay-moi-anh", "1"]
    pd = ["dot-phu-de", str(nen), str(srt)]
    chia = ["chia-doi", str(nen), str(nen), "--vien", "0", "--nhan", "Trước|Sau"]
    cases = [
        ("chu-tren", [*chu, "--vi-tri", "tren"], _kiem_vi_tri((.08, .15, .82, .28))),
        ("chu-duoi", [*chu, "--vi-tri", "duoi"], _kiem_vi_tri((.08, .51, .82, .65))),
        ("chu-giua", [*chu, "--vi-tri", "giua"], _kiem_vi_tri((.08, .43, .82, .57))),
        ("chu-dai", [*chu[:2], "--noi-dung", "ƯUĐÃI" * 12, "--vi-tri", "duoi-phai"],
         _kiem_vi_tri((.08, .5, .82, .65))),
        ("logo-tiktok", logo_tren,
         _kiem_vi_tri((.78, .14, .94, .2))),
        ("anh-thanh-video", album,
         _kiem_vi_tri((.08, .5, .82, .65))),
        ("chia-doi", chia, _kiem_vi_tri((.08, .15, .82, .24), (.08, .51, .82, .65), tach_o_giua=True)),
        ("srt", pd, _kiem_vi_tri((.08, .5, .82, .65))),
        ("srt-tren", [*pd, "--vi-tri", "tren"], _kiem_vi_tri((.23, .15, .67, .30))),
        ("srt-giua", [*pd, "--vi-tri", "giua"], _kiem_vi_tri((.23, .40, .67, .60))),
        ("srt-tiktok", [*pd, "--vung-an-toan", "tiktok"], _kiem_vi_tri((.08, .65, .82, .75))),
        ("karaoke-tren", [*pd, "--kieu", "karaoke", "--tu-khoa", "đãi", "--vi-tri", "tren"],
         _kiem_vi_tri((.08, .15, .82, .26))),
    ]
    out = [("vung-an-toan-" + ten, args, kiem, 180, False, tao_mau) for ten, args, kiem in cases]
    for args in (chu, logo_tren, album, chia, pd, ["phu-de", str(nen)]):
        out.append(("vung-an-toan-sai-" + args[0], [*args, "--vung-an-toan", "sai"], "MA2", 30, False))
    if "giong" in m:
        noi = g / "Có lời.mp4"

        def tao_loi():
            chay_ffmpeg(["-f", "lavfi", "-i", "color=black:s=360x640:r=10", "-i", str(m["giong"]),
                         "-shortest", "-c:v", "libx264", "-c:a", "aac", str(noi)])

        def kiem_loi(files):
            # Đo giữa câu đầu để không phụ thuộc khoảng lặng đầu tệp giọng mẫu.
            from studio.subtitle import _doc_srt
            dau, cuoi, _ = _doc_srt(next(p for p in files if p.suffix == ".srt"))[0]
            return _kiem_vi_tri((.08, .12, .82, .5), giay=(dau + cuoi) / 2)(files)

        out.append(("vung-an-toan-nghe-va-dot", ["phu-de", str(noi), "--dot-vao", "--mo-hinh", "nhanh",
                    "--ngon-ngu", "en", "--vi-tri", "tren", "--vung-an-toan", "tiktok", "--kieu", "karaoke"],
                    kiem_loi, 900, False, tao_loi))
    return out
