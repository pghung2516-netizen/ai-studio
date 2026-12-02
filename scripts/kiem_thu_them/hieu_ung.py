"""Ca kiểm thử tự động cho module studio/hieu_ung.py (loc-mau, zoom-nhan, thanh-tien-do)."""
from __future__ import annotations


def ca(m, kt):
    v = str(m["video"])
    vd = str(m["video_doc"])
    anh = str(m["anh"])
    logo = str(m["logo"])
    return [
        # loc-mau
        ("loc-mau-video-am-ap", ["loc-mau", v, "--kieu", "am-ap"],
         kt["video"](dai=8, rong=1280, cao=720, tieng=True), 180, True),
        ("loc-mau-video-doc-phim-co", ["loc-mau", vd, "--kieu", "phim-co", "--muc", "0.7"],
         kt["video"](dai=5, rong=720, cao=1280, tieng=True), 180, True),
        ("loc-mau-anh-jpg", ["loc-mau", anh, "--kieu", "tuoi-sang"],
         kt["anh"](1200, 900, alpha=False, ext=".jpg"), 120, True),
        ("loc-mau-anh-png-alpha", ["loc-mau", logo, "--kieu", "den-trang"],
         kt["anh"](400, 400, alpha=True, ext=".png"), 120, False),
        ("loc-mau-loi-muc (mong đợi mã 2)", ["loc-mau", v, "--kieu", "am-ap", "--muc", "1.5"],
         "MA2", 60, False),
        # zoom-nhan
        ("zoom-nhan-ngang", ["zoom-nhan", v, "--tai", "1.5,4.5", "--do", "1.2", "--giu", "0.6"],
         kt["video"](dai=8, rong=1280, cao=720, tieng=True), 180, True),
        ("zoom-nhan-doc-tren", ["zoom-nhan", vd, "--tai", "1.2,3.0", "--vi-tri", "tren"],
         kt["video"](dai=5, rong=720, cao=1280, tieng=True), 180, False),
        ("zoom-nhan-moc-vuot (mong đợi mã 2)", ["zoom-nhan", v, "--tai", "2.0,99.0"],
         "MA2", 60, False),
        # thanh-tien-do
        ("thanh-tien-do-ngang-tren", ["thanh-tien-do", v],
         kt["video"](dai=8, rong=1280, cao=720, tieng=True), 180, True),
        ("thanh-tien-do-doc-duoi", ["thanh-tien-do", vd, "--vi-tri", "duoi", "--mau", "do", "--day", "10"],
         kt["video"](dai=5, rong=720, cao=1280, tieng=True), 180, True),
        ("thanh-tien-do-loi-day (mong đợi mã 2)", ["thanh-tien-do", v, "--day", "0"],
         "MA2", 60, False),
    ]
