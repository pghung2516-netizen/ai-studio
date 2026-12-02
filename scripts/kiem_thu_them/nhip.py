"""Ca kiểm thử do-nhip, ghep-theo-nhip qua CLI và các khung hình đã mã hóa."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np

from studio.common import chay_ffmpeg, doc_thong_tin, ffmpeg_exe


def kt_nhip(bpm, so_phach):
    def kiem(files):
        if files[0].suffix != ".json":
            return "Thiếu file JSON."
        d = json.loads(files[0].read_text(encoding="utf-8"))
        phach = d["phach"]
        if abs(d["bpm"] - bpm) > 2 or len(phach) != so_phach:
            return f"Dò được {d['bpm']} BPM và {len(phach)} phách, mong đợi {bpm} BPM và {so_phach} phách."
        if d["phach_manh"] != phach[::4]:
            return "Danh sách phách mạnh lệch nhịp đếm mỗi bốn phách."
        lech = max(abs(t - i * 60 / bpm) for i, t in enumerate(phach))
        if lech > 1 / 30:
            return f"Mốc phách lệch tiếng gõ tới {lech:.3f}s."
        return None
    return kiem


def kt_cat_140(files):
    # Đọc màu giữa mỗi khung. Hai clip đen/trắng luân phiên, kể cả khi clip
    # ngắn hơn cảnh. Lưới tham chiếu tính từ nhạc tổng hợp, độc lập với bộ dò.
    r = subprocess.run([ffmpeg_exe(), "-loglevel", "error", "-i", str(files[0]),
                        "-vf", "crop=16:16,scale=1:1,format=gray", "-an", "-f", "rawvideo", "-"],
                       check=True, capture_output=True)
    trang = np.frombuffer(r.stdout, dtype=np.uint8) > 128
    cat = np.flatnonzero(trang[1:] != trang[:-1]) + 1
    moc = np.rint(np.arange(12) * 30 * 60 / 140).astype(int)
    if not trang.size or trang[0] or len(cat) != len(moc) - 2:
        return f"Sai thứ tự hoặc số điểm cắt: {cat.tolist()}."
    if max(abs(cat - moc[1:-1])) > 1 or abs(len(trang) - moc[-1]) > 1:
        return f"Đo được điểm cắt {cat.tolist()} và {len(trang)} khung, mong đợi {moc.tolist()}."
    return None


def ca(m: dict[str, Path], kt: dict) -> list[tuple]:
    v, vd = str(m["video"]), str(m["video_doc"])
    mau = m["nhac"].parent
    nhac_120 = mau / "nhạc 120bpm.mp3"
    nhac_96 = mau / "nhạc 96bpm.wav"
    video_140 = mau / "nhạc 140bpm.mp4"
    canh_cam = mau / "cảnh 2.mp4"
    im_lang = mau / "im lặng.wav"
    clip = mau / "clip ngắn"

    def tao_nhac(path, bpm, dai, video=False):
        if path.exists():
            return
        tieng = f"aevalsrc='if(lt(mod(t,60/{bpm}),0.045),0.8*sin(2*PI*920*t),0)':s=44100:d={dai}"
        args = ["-f", "lavfi", "-i", tieng]
        if video:
            args += ["-f", "lavfi", "-i", f"color=red:s=64x64:r=30:d={dai}", "-c:v", "libx264", "-c:a", "aac"]
        chay_ffmpeg([*args, str(path)])

    def chuan_bi_mau():
        tao_nhac(nhac_120, 120, 20)
        tao_nhac(nhac_96, 96, 10)
        tao_nhac(video_140, 140, 12, video=True)
        if not canh_cam.exists():
            chay_ffmpeg(["-f", "lavfi", "-i", "color=blue:s=128x96:r=30:d=2", str(canh_cam)])
        if not im_lang.exists():
            chay_ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "3", str(im_lang)])
        clip.mkdir(exist_ok=True)
        for ten, mau_clip in (("1 đen.mp4", "black"), ("2 trắng.mp4", "white")):
            if not (clip / ten).exists():
                chay_ffmpeg(["-f", "lavfi", "-i", f"color={mau_clip}:s=64x64:r=30:d=0.2", str(clip / ten)])

    def kt_ghep(dai, vuong=False):
        co_ban = kt["video"](dai=dai, rong=1080, cao=1080 if vuong else 1920, tieng=True)

        def kiem(files):
            loi = co_ban(files)
            if loi:
                return loi
            info = doc_thong_tin(files[0])
            if info.fps != 30 or abs(info.thoi_luong - dai) > 1 / 30:
                return f"Video dài {info.thoi_luong}s ở {info.fps} fps, mong đợi {dai:.3f}s ở 30 fps."
            return kt_cat_140(files) if vuong else None
        return kiem

    ghep = ["ghep-theo-nhip", v, vd, str(canh_cam), "--nhac", str(nhac_120)]
    return [
        ("do-nhip-120bpm", ["do-nhip", str(nhac_120)], kt_nhip(120, 40), 120, False, chuan_bi_mau),
        ("do-nhip-96bpm", ["do-nhip", str(nhac_96)], kt_nhip(96, 16), 120, False, chuan_bi_mau),
        ("do-nhip-tu-video-140bpm", ["do-nhip", str(video_140)], kt_nhip(140, 28), 120, False, chuan_bi_mau),
        ("do-nhip-loi-khong-tieng", ["do-nhip", str(canh_cam)], "MA2", 60, False, chuan_bi_mau),
        ("do-nhip-loi-im-lang", ["do-nhip", str(im_lang)], "MA2", 60, False, chuan_bi_mau),
        ("ghep-theo-nhip-2-phach", [*ghep, "--dai", "10"], kt_ghep(10), 300, True, chuan_bi_mau),
        ("ghep-theo-nhip-4-phach-nen-mo", [*ghep, "--moi", "4", "--kieu", "nen-mo", "--dai", "8",
                                           "--bat-dau-giay", "1", "--am-luong", "0.8"],
         kt_ghep(8), 300, False, chuan_bi_mau),
        ("ghep-theo-nhip-140bpm", ["ghep-theo-nhip", str(clip), "--nhac", str(video_140), "--ti-le", "1:1",
                                   "--kieu", "vua", "--moi", "1", "--bat-dau-giay", "0.2", "--dai", "5.10"],
         kt_ghep(11 * 60 / 140, vuong=True), 300, False, chuan_bi_mau),
        ("ghep-theo-nhip-gioi-han", [*ghep, "--dai", "0.99"], "MA2", 60, False, chuan_bi_mau),
        ("ghep-theo-nhip-loi-qua-ngan", [*ghep, "--moi", "4", "--dai", "0.5"], "MA2", 60, False, chuan_bi_mau),
        ("ghep-theo-nhip-loi-am-luong", [*ghep, "--am-luong", "nan"], "MA2", 60, False, chuan_bi_mau),
    ]
