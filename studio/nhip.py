"""Dò phách từ PCM mono 22050 Hz đọc qua stdout của ffmpeg.

Spectral flux trên STFT cho biết lúc âm thanh khởi phát. Tự tương quan ước lượng
chu kỳ trong khoảng 70–180 BPM, rồi quy hoạch động Ellis tìm dãy phách gần chu kỳ
đó. Khi dựng, làm tròn các mốc tích lũy ở 30 fps để điểm cắt không bị trôi.
"""
from __future__ import annotations

import json
import subprocess
from math import isfinite
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from .common import (AM_THANH_EXT, VIDEO_EXT, LoiNguoiDung, ThongTinMedia, bao, chay_ffmpeg, doc_thong_tin,
                     ffmpeg_exe, file_ra, ket_qua, kich_thuoc_ti_le, liet_ke, tim_file)
from .video import MA_HOA, loc_khung

SR = 22050
HOP = 256
N_FFT = 1024
FPS_XUAT = 30
BPM_MIN = 70.0
BPM_MAX = 180.0


def _giai_ma_pcm(path: Path) -> np.ndarray:
    """Giải mã âm thanh sang mảng float32 mono 22050 Hz qua stdout pipe của ffmpeg."""
    r = subprocess.run(
        [ffmpeg_exe(), "-hide_banner", "-nostdin", "-loglevel", "error",
         "-xerror", "-i", str(path), "-map", "0:a:0", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
        capture_output=True,
    )
    if r.returncode != 0 or not r.stdout:
        raise LoiNguoiDung(f"Không đọc được âm thanh trong '{path.name}'. File có tiếng không?")
    y = np.frombuffer(r.stdout, dtype="<i2").astype(np.float32) / 32768.0
    if len(y) < SR:
        raise LoiNguoiDung(f"Âm thanh trong '{path.name}' quá ngắn (dưới 1 giây), không đủ để dò nhịp.")
    return y


def _onset_strength(y: np.ndarray) -> np.ndarray:
    """Tính đường bao khởi âm (spectral flux trên phổ biên độ logarit STFT)."""
    fps_env = SR / HOP
    y_pad = np.pad(y, (N_FFT // 2, N_FFT // 2))
    win = np.hanning(N_FFT).astype(np.float32)
    n_frames = 1 + (len(y_pad) - N_FFT) // HOP
    flux = np.empty(n_frames, dtype=np.float32)
    prev_spec = np.zeros(N_FFT // 2 + 1, dtype=np.float32)
    prev_rms = 0.0

    for start in range(0, n_frames, 4096):
        end = min(n_frames, start + 4096)
        seg = y_pad[start * HOP : (end - 1) * HOP + N_FFT]
        frames = np.lib.stride_tricks.sliding_window_view(seg, N_FFT)[::HOP]
        frames = frames * win
        spec = np.log1p(10.0 * np.abs(np.fft.rfft(frames, axis=1)))
        flux[start] = np.maximum(0.0, spec[0] - prev_spec).mean()
        if end - start > 1:
            flux[start + 1 : end] = np.maximum(0.0, spec[1:] - spec[:-1]).mean(axis=1)
        prev_spec = spec[-1]
        # Khi tiếng gõ ngắt đột ngột, phổ cũng có thể lóe lên. Ưu tiên
        # khởi âm có năng lượng tăng, vẫn giữ spectral flux cho nhạc nhiều lớp.
        rms = np.sqrt(np.mean(frames**2, axis=1))
        tang = np.maximum(0, np.diff(rms, prepend=prev_rms))
        flux[start:end] *= 0.35 + 0.65 * tang / np.maximum(rms, 1e-9)
        prev_rms = rms[-1]

    if n_frames > 4:
        flux[-2:] = 0.0  # bỏ nhiễu cắt cụt cuối file

    k_local = max(3, int(round(0.25 * fps_env)) | 1)
    mean_k = np.ones(k_local, dtype=np.float32) / k_local
    onset = np.maximum(0.0, flux - np.convolve(flux, mean_k, mode="same"))

    g_idx = np.arange(-4, 5, dtype=np.float32)
    g_win = np.exp(-0.5 * (g_idx / 1.5) ** 2)
    g_win /= g_win.sum()
    return np.convolve(onset, g_win, mode="same")


def phan_tich_nhip(path: Path) -> tuple[float, list[float], float]:
    """Trả về ``(bpm, danh_sách_phách_giây, thời_lượng_âm_thanh)``."""
    y = _giai_ma_pcm(path)
    thoi_luong = len(y) / SR
    fps_env = SR / HOP
    onset_s = _onset_strength(y)
    n = len(onset_s)

    n_pad = 1 << (2 * n - 1).bit_length()
    ac = np.fft.irfft(np.abs(np.fft.rfft(onset_s, n=n_pad)) ** 2, n=n_pad)[:n]
    ac = ac / np.maximum(1.0, np.arange(n, 0, -1, dtype=np.float64))
    if ac[0] > 1e-12:
        ac = ac / ac[0]

    bpms = np.linspace(BPM_MIN, BPM_MAX, 1101)
    scores = np.zeros_like(bpms)
    lags = np.arange(n, dtype=np.float64)
    for m, w in ((1, 1.0), (2, 0.5), (3, 0.33), (4, 0.25)):
        pos = m * 60.0 * fps_env / bpms
        valid = pos < (n - 1)
        scores[valid] += w * np.interp(pos[valid], lags, ac)

    half_pos = 0.5 * 60.0 * fps_env / bpms
    valid_h = (half_pos >= 1.0) & (half_pos < (n - 1)) & (bpms * 2.0 <= BPM_MAX)
    scores[valid_h] -= 0.25 * np.interp(half_pos[valid_h], lags, ac)

    p95 = float(np.percentile(onset_s, 95))
    if scores.max() < 0.01 or p95 < 1e-5:
        raise LoiNguoiDung(f"Không tìm được nhịp rõ trong '{path.name}'. Hãy chọn đoạn nhạc có tiếng gõ đều.")

    prior = np.exp(-0.5 * (np.log2(bpms / 120.0) / 1.0) ** 2)
    scores = np.maximum(0.0, scores) * prior
    bpm_est = float(bpms[int(np.argmax(scores))])

    # Quy hoạch động kiểu Ellis (2007)
    P = 60.0 * fps_env / bpm_est
    o_norm = onset_s / (p95 + 1e-9)
    d_min = max(1, int(round(0.5 * P)))
    d_max = max(d_min + 1, int(round(2.0 * P)))
    d_arr = np.arange(d_min, d_max + 1)
    pen_arr = -180.0 * (np.log(d_arr / P)) ** 2

    C = o_norm.copy()
    back = np.full(n, -1, dtype=np.int32)
    for t in range(d_min, n):
        d_valid = d_arr[d_arr <= t]
        cand = C[t - d_valid] + pen_arr[: len(d_valid)]
        best_i = int(np.argmax(cand))
        if cand[best_i] > 0.0:
            C[t] = o_norm[t] + cand[best_i]
            back[t] = t - int(d_valid[best_i])

    max_end = max(1, int((thoi_luong - 0.04) * fps_env))
    tail_start = max(0, max_end - int(round(1.15 * P)))
    cur = tail_start + int(np.argmax(C[tail_start:max_end]))
    beats_idx: list[int] = []
    while cur >= 0:
        beats_idx.append(cur)
        cur = int(back[cur])
    beats_idx.reverse()

    beats_raw = np.array([i / fps_env for i in beats_idx if i / fps_env < thoi_luong - 0.04], dtype=np.float64)
    if len(beats_raw) < 2:
        raise LoiNguoiDung(f"Không tìm đủ hai phách trong '{path.name}'. Hãy chọn đoạn nhạc dài hơn.")

    if len(beats_raw) >= 4:
        diffs = np.diff(beats_raw)
        t_est = 60.0 / bpm_est
        good = diffs[(diffs > 0.8 * t_est) & (diffs < 1.2 * t_est)]
        if len(good) >= 2:
            bpm_fit = 60.0 / float(np.mean(good))
            if BPM_MIN <= bpm_fit <= BPM_MAX:
                bpm_est = bpm_fit

    phach = [round(float(t), 3) for t in beats_raw]
    return round(bpm_est, 1), phach, thoi_luong


def lenh_do_nhip(a) -> None:
    p = tim_file(a.file, AM_THANH_EXT | VIDEO_EXT)
    bao(f"⏳ Đang phân tích nhịp nhạc trong '{p.name}'...")
    bpm, phach, thoi_luong = phan_tich_nhip(p)
    phach_manh = phach[::4]

    moc_20 = ", ".join(f"{t:.2f}s" for t in phach[:20])
    bao(f"🎵 Nhịp ước lượng: {bpm:.1f} BPM")
    bao(f"🥁 Tổng số phách: {len(phach)} phách ({len(phach_manh)} phách mạnh)")
    bao(f"⏱️  20 mốc phách đầu: {moc_20}")

    out = file_ra(p, "nhip", ".json")
    du_lieu = {
        "bpm": bpm,
        "so_phach": len(phach),
        "thoi_luong": round(thoi_luong, 3),
        "phach": phach,
        "phach_manh": phach_manh,
    }
    out.write_text(json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8")
    ket_qua(out, bpm=bpm, so_phach=len(phach), so_phach_manh=len(phach_manh))


def _cat_canh(info: ThongTinMedia, n_khung: int, w: int, h: int, kieu: str, cwd: Path, ten: str) -> None:
    """Mã hóa đoạn giữa clip, lặp clip ngắn để lấy đủ số khung."""
    d_canh = n_khung / FPS_XUAT
    bat_dau = max(0.0, (info.thoi_luong - d_canh) / 2)
    loc = f"[0:V:0]fps={FPS_XUAT},setpts=PTS-STARTPTS[r];" + loc_khung(w, h, kieu, "r", "v")
    # Container có thể dài hơn phần hình. Thử lại từ đầu nếu seek vượt phần hình.
    for bd in dict.fromkeys((bat_dau, 0.0)):
        try:
            chay_ffmpeg(["-xerror", "-stream_loop", "-1", "-ss", f"{bd:.6f}", "-t", f"{d_canh + 1:.6f}",
                         "-i", str(info.path), "-filter_complex", loc, "-map", "[v]", "-frames:v", str(n_khung),
                         "-an", *MA_HOA, ten], cwd=cwd)
        except RuntimeError as e:
            loi = str(e).lower()
            if any(s in loi for s in ("decod", "corrupt", "invalid data", "demux", "input packet")):
                raise LoiNguoiDung(f"Không giải mã được hình từ '{info.path.name}'. Hãy kiểm tra lại clip.") from e
            raise
        try:
            canh = doc_thong_tin(cwd / ten)
        except LoiNguoiDung:
            continue
        if canh.co_hinh and abs(canh.thoi_luong - d_canh) < 0.01:
            return
    raise LoiNguoiDung(f"Không đọc đủ hình từ '{info.path.name}'. Hãy kiểm tra lại clip.")


def lenh_ghep_theo_nhip(a) -> None:
    if not isfinite(a.dai) or a.dai <= 0:
        raise LoiNguoiDung("Độ dài tối đa (--dai) phải là số hữu hạn lớn hơn 0.")
    if not isfinite(a.bat_dau_giay) or a.bat_dau_giay < 0:
        raise LoiNguoiDung("Mốc bỏ đoạn đầu nhạc (--bat-dau-giay) phải là số hữu hạn từ 0 trở lên.")
    if not isfinite(a.am_luong) or a.am_luong < 0:
        raise LoiNguoiDung("Âm lượng nhạc (--am-luong) phải là số hữu hạn từ 0 trở lên.")

    files: list[Path] = []
    for x in a.video:
        files += liet_ke(x, VIDEO_EXT)
    if not files:
        raise LoiNguoiDung("Chưa có video nào để ghép.")

    infos = [doc_thong_tin(f) for f in files]
    for inf in infos:
        if not inf.co_hinh:
            raise LoiNguoiDung(f"File '{inf.path.name}' không có hình ảnh.")

    nhac = tim_file(a.nhac, AM_THANH_EXT | VIDEO_EXT)
    w, h = kich_thuoc_ti_le(a.ti_le)

    bao(f"⏳ Đang dò nhịp nhạc '{nhac.name}'...")
    bpm, phach, d_nhac = phan_tich_nhip(nhac)
    if a.bat_dau_giay >= d_nhac:
        raise LoiNguoiDung(f"Nhạc chỉ dài {d_nhac:.1f}s, không thể bắt đầu từ giây {a.bat_dau_giay:g}.")

    t_phach = 60.0 / bpm
    # Chỉ bổ sung mốc kết thúc nếu còn đủ một chu kỳ (dung sai một khung STFT).
    cuoi = phach[-1] + t_phach
    if cuoi <= d_nhac + HOP / SR:
        phach.append(min(cuoi, d_nhac))
    moc = [t for t in phach if t >= a.bat_dau_giay][::a.moi]
    khung_moc = [round((t - moc[0]) * FPS_XUAT) for t in moc]
    khung_moc = [k for k in khung_moc if k / FPS_XUAT <= min(a.dai, d_nhac - moc[0])]
    if len(khung_moc) < 2:
        raise LoiNguoiDung(
            f"Độ dài tối đa ({a.dai:g}s) hoặc phần nhạc còn lại quá ngắn để tạo ít nhất 1 cảnh "
            f"({a.moi} phách ≈ {a.moi * t_phach:.1f}s)."
        )

    n_canh = len(khung_moc) - 1
    d_tong = khung_moc[-1] / FPS_XUAT
    fade = min(0.5, d_tong)
    bao(f"⏳ Ghép {n_canh} cảnh theo nhịp {bpm:.1f} BPM ({a.moi} phách/cảnh, tổng {d_tong:.2f}s)...")
    out = file_ra(files[0], f"theo-nhip-{round(bpm)}bpm", ".mp4")
    with TemporaryDirectory(dir=out.parent) as tmp:
        cwd = Path(tmp)
        danh_sach = []
        da_dung = {}
        for i, (dau, cuoi_khung) in enumerate(zip(khung_moc, khung_moc[1:])):
            idx = i % len(files)
            n_khung = cuoi_khung - dau
            khoa = (files[idx], n_khung)
            if khoa not in da_dung:
                ten = f"clip{len(da_dung)}.mp4"
                _cat_canh(infos[idx], n_khung, w, h, a.kieu, cwd, ten)
                da_dung[khoa] = ten
            # MP4 làm tròn thời lượng container tới mili giây. Khai báo theo số
            # khung thật để concat không tích lũy sai số khi lặp nhiều cảnh.
            danh_sach.extend([f"file '{da_dung[khoa]}'", f"duration {n_khung / FPS_XUAT:.9f}"])
        (cwd / "clips.txt").write_text("\n".join(danh_sach) + "\n", encoding="ascii")

        loc_am = (f"asetpts=N/SR/TB,atrim=start={moc[0]:.6f}:duration={d_tong:.9f},asetpts=PTS-STARTPTS,"
                  f"volume={a.am_luong},afade=t=out:st={d_tong - fade:.9f}:d={fade:.9f}")
        chay_ffmpeg(["-f", "concat", "-i", "clips.txt", "-i", str(nhac), "-map", "0:v:0", "-map", "1:a:0",
                     "-c:v", "copy", "-af", loc_am, "-c:a", "aac", "-b:a", "160k",
                     "-movflags", "+faststart", "video.mp4"], cwd=cwd)
        (cwd / "video.mp4").replace(out)
    ket_qua(out, bpm=bpm, so_canh=n_canh, moi=a.moi, thoi_luong=round(d_tong, 2), kich_thuoc=f"{w}x{h}")


def them_lenh(L, vi_tri=None) -> None:
    p = L("do-nhip", lenh_do_nhip, "Dò nhịp nhạc (BPM và vị trí từng phách) từ file nhạc hoặc video")
    p.add_argument("file", help="file nhạc hoặc video có tiếng")

    p = L("ghep-theo-nhip", lenh_ghep_theo_nhip, "Ghép các video cắt khớp theo nhịp nhạc (recap sự kiện, bắt nhịp)")
    p.add_argument("video", nargs="+", help="thư mục chứa clip hoặc các file video theo thứ tự")
    p.add_argument("--nhac", required=True, help="file nhạc (hoặc video có nhạc) dùng để bắt nhịp")
    p.add_argument("--moi", type=int, default=2, choices=[1, 2, 4],
                   help="số phách mỗi cảnh: 1 (nhanh), 2 (mặc định) hoặc 4 (chậm)")
    p.add_argument("--ti-le", default="9:16", help="9:16 | 16:9 | 1:1 | 4:5 (mặc định 9:16)")
    p.add_argument("--kieu", default="cat", choices=["cat", "vua", "nen-mo"],
                   help="cách đưa clip về khung: cat (lấp đầy) | vua (viền đen) | nen-mo (nền mờ)")
    p.add_argument("--dai", type=float, default=15.0, help="độ dài tối đa tính bằng giây (mặc định 15)")
    p.add_argument("--bat-dau-giay", type=float, default=0.0, help="bỏ đoạn dạo đầu nhạc, tính từ giây thứ... (mặc định 0)")
    p.add_argument("--am-luong", type=float, default=1.0, help="âm lượng nhạc nền (mặc định 1.0)")
