"""Ca kiểm thử tự động cho module studio/bo_cuc.py (chia-doi, doi-nhip)."""
from __future__ import annotations


def ca(m, kt):
    v, vd = str(m["video"]), str(m["video_doc"])  # v: 1280x720 8s có tiếng; vd: 720x1280 5s có tiếng
    return [
        # --- chia-doi
        (
            "chia-doi-doc-nhan",
            ["chia-doi", v, vd, "--huong", "doc", "--ti-le", "9:16", "--nhan", "TRƯỚC|SAU", "--tieng", "a", "--vien", "6", "--mau-vien", "#FFFFFF"],
            kt["video"](dai=8, rong=1080, cao=1920, tieng=True),
            180,
            True,
        ),
        (
            "chia-doi-ngang-cat-ngan",
            ["chia-doi", v, vd, "--huong", "ngang", "--ti-le", "16:9", "--tieng", "khong", "--cat-ngan"],
            kt["video"](dai=5, rong=1920, cao=1080, tieng=False),
            180,
            False,
        ),
        (
            "chia-doi-tieng-ca-hai",
            ["chia-doi", v, vd, "--huong", "doc", "--ti-le", "1:1", "--tieng", "ca-hai"],
            kt["video"](dai=8, rong=1080, cao=1080, tieng=True),
            180,
            False,
        ),
        (
            "chia-doi-loi-vien (mong đợi mã 2)",
            ["chia-doi", v, vd, "--vien", "-5"],
            "MA2",
            60,
            False,
        ),
        # --- doi-nhip
        (
            "doi-nhip-co-ban",
            # v dài 8s: 0-2@1 (2s) + 2-4@0.5 (4s) + 4-6@2 (1s) + 6-8@1 (2s) = 9s
            ["doi-nhip", v, "--doan", "0-2:1, 2-4:0.5, 4-6:2"],
            kt["video"](dai=9, rong=1280, cao=720, tieng=True),
            180,
            False,
        ),
        (
            "doi-nhip-muot-bo-tieng",
            # vd dài 5s: 0-1.5@1 (1.5s) + 1.5-3@0.4 (3.75s) + 3-5@2 (1s) = 6.25s
            ["doi-nhip", vd, "--doan", "0-1.5:1, 1.5-3:0.4, 3-5:2", "--muot", "--bo-tieng"],
            kt["video"](dai=6.25, rong=720, cao=1280, tieng=False),
            180,
            False,
        ),
        (
            "doi-nhip-chong-doan (mong đợi mã 2)",
            ["doi-nhip", v, "--doan", "0-3:1, 2-5:2"],
            "MA2",
            60,
            False,
        ),
        (
            "doi-nhip-vuot-do-dai (mong đợi mã 2)",
            ["doi-nhip", vd, "--doan", "0-2:1, 2-9:2"],
            "MA2",
            60,
            False,
        ),
    ]
