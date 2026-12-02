"""Ca kiểm thử tự động cho module studio/am_thanh.py (am-hieu-ung, tao-am)."""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np

from studio.common import chay_ffmpeg, doc_thong_tin, ffmpeg_exe

TAN_SO = 44100


def _doc_am(path: Path) -> np.ndarray:
    """Trích âm thanh 44.1kHz dạng float32 (lấy trung bình 2 kênh nếu stereo để giữ đúng biên độ)."""
    r = subprocess.run(
        [ffmpeg_exe(), "-hide_banner", "-nostdin", "-loglevel", "error",
         "-i", str(path), "-vn", "-ac", "2", "-ar", str(TAN_SO), "-f", "f32le", "-"],
        capture_output=True, check=True,
    )
    arr = np.frombuffer(r.stdout, dtype=np.float32)
    return arr.reshape(-1, 2).mean(axis=1) if arr.size >= 2 else arr


def _kiem_tra_moc_nang_luong(path: Path, moc_ds: list[float], loc_440hz: bool = False) -> str | None:
    x = _doc_am(path)
    if x.size == 0:
        return "không trích được dữ liệu âm thanh"
    peak = float(np.max(np.abs(x)))
    if peak > 0.995:
        return f"âm thanh bị vỡ tiếng (peak={peak:.3f})"
    if peak < 0.05:
        return f"âm thanh quá nhỏ (peak={peak:.4f})"

    hop = int(TAN_SO * 0.01)
    win = int(TAN_SO * 0.02)
    n_b = (len(x) - win) // hop + 1
    if n_b <= 0:
        return "âm thanh quá ngắn để đo năng lượng"
    t_sig = (np.arange(n_b) * hop) / TAN_SO

    if loc_440hz:
        freqs = np.fft.rfftfreq(win, d=1.0 / TAN_SO)
        mask = np.abs(freqs - 440.0) > 80.0
        hann = np.hanning(win)
        e = np.array([
            float(np.sqrt(np.mean(np.abs(np.fft.rfft(x[i * hop:i * hop + win] * hann))[mask] ** 2)))
            for i in range(n_b)
        ])
        base_mask = (t_sig >= 1.5) & (t_sig <= 2.5)
        baseline = float(np.median(e[base_mask])) if np.any(base_mask) else float(np.percentile(e, 15))
    else:
        e = np.array([float(np.sqrt(np.mean(x[i * hop:i * hop + win] ** 2))) for i in range(n_b)])
        baseline = float(np.percentile(e, 15))

    for moc in moc_ds:
        vung = (t_sig >= max(0.0, moc - 0.08)) & (t_sig <= moc + 0.20)
        t_v, e_v = t_sig[vung], e[vung]
        if t_v.size == 0:
            return f"không có dữ liệu quanh mốc {moc}s"
        e_max = float(np.max(e_v))
        truoc_mask = (t_sig >= max(0.0, moc - 0.25)) & (t_sig < moc - 0.03)
        e_truoc = float(np.median(e[truoc_mask])) if (moc >= 0.3 and np.any(truoc_mask)) else baseline
        nguong = e_truoc + max(0.12 * (e_max - e_truoc), baseline * 1.5 + 1e-4)
        vuot = np.where(e_v > nguong)[0]
        if len(vuot) == 0:
            return f"không thấy năng lượng tăng tại mốc {moc}s"
        sai_so = float(t_v[vuot[0]]) - moc
        if abs(sai_so) > 0.055:
            return f"năng lượng tại {moc}s lệch {sai_so:+.3f}s (>0.05s)"
    return None


def ca(m, kt):
    v = str(m["video"])
    tam = m["video"].parent.parent / "tam-am-thanh"
    v_im = tam / "video im lang.mp4"
    v_cc = tam / "video chuyen canh.mp4"

    def tao_video_im() -> None:
        tam.mkdir(parents=True, exist_ok=True)
        chay_ffmpeg([
            "-f", "lavfi", "-i", "testsrc2=size=640x360:rate=30:duration=4",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v_im),
        ])

    def tao_video_chuyen_canh() -> None:
        tam.mkdir(parents=True, exist_ok=True)
        fc = (
            "color=c=#1a237e:s=640x360:r=30:d=1.5[v0];"
            "testsrc2=s=640x360:r=30:d=0.3[v1];"
            "color=c=#ffeb3b:s=640x360:r=30:d=1.7[v2];"
            "color=c=#c62828:s=640x360:r=30:d=1.5[v3];"
            "[v0][v1][v2][v3]concat=n=4:v=1:a=0[v]"
        )
        chay_ffmpeg([
            "-filter_complex", fc, "-map", "[v]",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v_cc),
        ])

    def kt_co_tieng(files: list[Path]) -> str | None:
        err = kt["video"](dai=8, rong=1280, cao=720, tieng=True)(files)
        if err:
            return err
        return _kiem_tra_moc_nang_luong(files[0], [0.0, 3.2, 7.0], loc_440hz=True)

    def kt_khong_tieng(files: list[Path]) -> str | None:
        err = kt["video"](dai=4, rong=640, cao=360, tieng=True)(files)
        if err:
            return err
        return _kiem_tra_moc_nang_luong(files[0], [0.5, 2.0, 3.0], loc_440hz=False)

    def kt_chuyen_canh(files: list[Path]) -> str | None:
        err = kt["video"](dai=5, rong=640, cao=360, tieng=True)(files)
        if err:
            return err
        err = _kiem_tra_moc_nang_luong(files[0], [1.5, 3.5], loc_440hz=False)
        if err:
            return err
        # Kiểm tra giới hạn tối đa 1 âm / 0.8s: cảnh 1.8s không được chèn thêm âm
        x = _doc_am(files[0])
        e_15 = float(np.sqrt(np.mean(x[int(1.52 * TAN_SO):int(1.72 * TAN_SO)] ** 2)))
        e_185 = float(np.sqrt(np.mean(x[int(1.80 * TAN_SO):int(2.05 * TAN_SO)] ** 2)))
        if e_185 > e_15 * 0.2:
            return f"chèn thừa âm ở mốc 1.8s (vi phạm giới hạn 0.8s: {e_185:.4f} vs {e_15:.4f})"
        return None

    def kt_wav(dai_mong_doi: float):
        def check(files: list[Path]) -> str | None:
            err = kt["file"](".wav")(files)
            if err:
                return err
            info = doc_thong_tin(files[0])
            if not info.co_tieng:
                return "file wav không có âm thanh"
            if abs(info.thoi_luong - dai_mong_doi) > 0.25:
                return f"độ dài {info.thoi_luong:.2f}s, mong đợi ~{dai_mong_doi:.2f}s"
            x = _doc_am(files[0])
            peak = float(np.max(np.abs(x)))
            if peak < 0.2 or peak > 0.995:
                return f"biên độ không hợp lệ (peak={peak:.3f})"
            return None
        return check

    return [
        ("am-hieu-ung-co-tieng",
         ["am-hieu-ung", v, "--tai", "0:whoosh, 3.2:pop, 7:ding", "--am-luong", "0.7"],
         kt_co_tieng, 180, False),
        ("am-hieu-ung-khong-tieng",
         ["am-hieu-ung", str(v_im), "--tai", "0.5:boom, 2.0:tick, 3.0:tien"],
         kt_khong_tieng, 180, False, tao_video_im),
        ("am-hieu-ung-theo-chuyen-canh",
         ["am-hieu-ung", str(v_cc), "--theo-chuyen-canh"],
         kt_chuyen_canh, 180, False, tao_video_chuyen_canh),
        ("am-hieu-ung-loi-ten-am (mong đợi mã 2)",
         ["am-hieu-ung", v, "--tai", "1:khong-co"],
         "MA2", 60, False),
        ("am-hieu-ung-thieu-moc (mong đợi mã 2)",
         ["am-hieu-ung", v],
         "MA2", 60, False),
        ("tao-am-whoosh",
         ["tao-am", "whoosh"],
         kt_wav(0.45), 60, False),
        ("tao-am-tien-lap-3",
         ["tao-am", "tien", "--lap", "3"],
         kt_wav(2.75), 60, False),
        ("tao-am-loi-ten (mong đợi mã 2)",
         ["tao-am", "am-khong-co"],
         "MA2", 60, False),
        ("tao-am-loi-lap (mong đợi mã 2)",
         ["tao-am", "pop", "--lap", "0"],
         "MA2", 60, False),
    ]
