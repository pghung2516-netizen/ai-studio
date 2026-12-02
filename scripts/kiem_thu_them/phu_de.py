"""Ca kiểm thử C4 cho phụ đề bán hàng và karaoke tiếng Việt."""
import json
import subprocess
from pathlib import Path

import numpy as np

from studio.common import chay_ffmpeg, ffmpeg_exe


def ca(m, kt):
    ngang, doc = str(m["video"]), str(m["video_doc"])
    thu_muc = Path(doc).parent / "Phụ đề C4"
    thu_muc.mkdir(exist_ok=True)
    nen = thu_muc / "Nền tối.mp4"
    srt = thu_muc / "Có mốc.srt"
    uoc_luong = thu_muc / "Ước lượng.srt"
    sai = thu_muc / "Sai mốc.srt"
    loi = "Hôm nay giảm giá\nÁo thun miễn phí"
    for p in (srt, uoc_luong, sai):
        p.write_text(f"1\n00:00:00,000 --> 00:00:06,000\n{loi}\n", encoding="utf-8")
    moc = [(0.9, 1.2), (1.2, 1.4), (2.8, 3.1), (3.1, 3.4),
           (3.6, 3.85), (3.85, 4.05), (4.25, 4.6), (4.6, 4.95)]
    ds = [dict(word=w, start=a, end=b) for w, (a, b) in zip(loi.split(), moc)]
    srt.with_suffix(".tu.json").write_text(json.dumps(ds, ensure_ascii=False, indent=2), encoding="utf-8")
    sai.with_suffix(".tu.json").write_text('[{"word":"giá","start":2,"end":1}]', encoding="utf-8")

    def tao_nen():
        if not nen.exists():
            chay_ffmpeg(["-f", "lavfi", "-i", "color=c=0x202020:s=512x896:r=25:d=6",
                         "-c:v", "libx264", "-pix_fmt", "yuv420p", str(nen)])

    def khung_rgb(file, t):
        frame = subprocess.check_output([
            ffmpeg_exe(), "-loglevel", "error", "-ss", str(t), "-i", str(file),
            "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ])
        return np.frombuffer(frame, dtype=np.uint8).reshape(896, 512, 3)

    def diem_vang(rgb):
        r, g, b = rgb.transpose(2, 0, 1)
        return (r > 190) & (g > 150) & (b < 70)

    def kt_tu_khoa(files):
        loi_video = kt["video"](dai=6, rong=512, cao=896, tieng=False)(files)
        if loi_video:
            return loi_video
        hinh = khung_rgb(files[0], 1)
        vang = diem_vang(hinh)
        trang = hinh.min(axis=2) > 200
        # Cả hai dòng của mẫu đều có phần thường bên trái và cụm từ khóa bên phải.
        if vang[:, :230].any() or trang[:, 280:].any() or min(vang[:, 280:].sum(), trang[:, :230].sum()) < 100:
            return "Hai cụm từ khóa hoặc phần chữ thường bị tô sai màu."

    def kt_chu_vang(co_moc):
        def kiem(files):
            loi_video = kt["video"](dai=6, rong=512, cao=896, tieng=False)(files)
            if loi_video:
                return loi_video
            # Đếm điểm vàng ở đầu câu, hai đầu khoảng nghỉ, rồi cuối câu.
            dem = []
            for t in (0.48, 1.52, 2.52, 5.52):
                dem.append(np.count_nonzero(diem_vang(khung_rgb(files[0], t))))
            a, b, c, d = dem
            if co_moc:
                if not (a == 0 and b > 100 and abs(b - c) <= b * 0.05 and d > 2 * c):
                    return f"Chữ chưa sáng theo mốc và khoảng nghỉ: {dem}"
            elif not (0 < a < b < c < d):
                return f"Chữ chưa sáng dần theo độ dài từng từ: {dem}"
            return None
        return kiem

    k = ["dot-phu-de", str(nen)]
    cac_ca = [
        ("dot-phu-de-tu-khoa", [*k, str(srt), "--tu-khoa", "GIẢM GIÁ, miễn phí"],
         kt_tu_khoa, 180, True, tao_nen),
        ("dot-phu-de-karaoke-co-moc", [*k, str(srt), "--kieu", "karaoke"], kt_chu_vang(True), 180, True, tao_nen),
        ("dot-phu-de-karaoke-uoc-luong", [*k, str(uoc_luong), "--kieu", "karaoke"],
         kt_chu_vang(False), 180, True, tao_nen),
        ("dot-phu-de-vang-dam", ["dot-phu-de", doc, str(srt), "--kieu", "vang-dam", "--in-hoa"],
         kt["video"](rong=720, cao=1280, tieng=True), 180, True),
        ("dot-phu-de-nen-mau", ["dot-phu-de", ngang, str(srt), "--kieu", "nen-mau", "--mau-nen", "#174568",
                                "--tu-khoa", "hôm nay", "--mau-nhan", "#70FFAB", "--vi-tri", "tren"],
         kt["video"](dai=8, rong=1280, cao=720, tieng=True), 180, True),
        ("dot-phu-de-kieu-cu", ["dot-phu-de", ngang, str(srt), "--kieu", "hop-den", "--co", "nho",
                                "--vi-tri", "giua", "--in-hoa"],
         kt["video"](dai=8, rong=1280, cao=720, tieng=True), 180, True),
        ("dot-phu-de-moc-sai", ["dot-phu-de", doc, str(sai), "--kieu", "karaoke"], "MA2", 30, False),
        ("dot-phu-de-mau-sai", ["dot-phu-de", doc, str(srt), "--tu-khoa", "áo", "--mau-nhan", "sai"],
         "MA2", 30, False),
        ("phu-de-thieu-video", ["phu-de", str(thu_muc / "Không tồn tại.mp4"), "--dot-vao"], "MA2", 30, False),
    ]
    if "giong" in m:
        video_giong = thu_muc / "Có lời.mp4"

        def tao_video_giong():
            chay_ffmpeg(["-i", ngang, "-i", str(m["giong"]), "-map", "0:v:0", "-map", "1:a:0",
                         "-c:v", "copy", "-c:a", "aac", "-shortest", str(video_giong)])

        def kt_nghe(files):
            if [p.suffix for p in files] != [".srt", ".txt", ".mp4", ".json"]:
                return "Thiếu phụ đề, lời thoại, video hoặc mốc từng từ."
            if files[-1] != files[0].with_suffix(".tu.json"):
                return "File mốc từng từ chưa đi cùng tên phụ đề."
            words = json.loads(files[-1].read_text(encoding="utf-8"))
            if not words or any(not w["word"].strip() or not 0 <= w["start"] <= w["end"] for w in words):
                return "File mốc thiếu chữ hoặc thời gian."
            if " ".join(w["word"] for w in words) != files[1].read_text(encoding="utf-8"):
                return "Lời thoại khác danh sách từ."
            return kt["video"](rong=1280, cao=720, tieng=True)([files[2]])

        cac_ca.append(("phu-de-nghe-va-dot-karaoke", ["phu-de", str(video_giong), "--ngon-ngu", "en",
                       "--mo-hinh", "nhanh", "--dot-vao", "--kieu", "karaoke", "--tu-khoa", "discount"],
                       kt_nghe, 900, False, tao_video_giong))
    return cac_ca
