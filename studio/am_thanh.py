"""Hiệu ứng âm thanh tự tổng hợp bằng numpy (không dính bản quyền): whoosh, pop, ding, tick, boom, tiền, vút."""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

from .common import (LoiNguoiDung, bao, chay_ffmpeg, dinh_dang_tg, doc_thong_tin, ffmpeg_exe, file_ra, ket_qua,
                     ten_an_toan, thoi_gian)
from .video import MA_HOA, _video

TAN_SO = 44100  # 44.1 kHz
KHOANG_CACH_CHUYEN_CANH = 0.8  # tối đa 1 âm / 0.8 giây


# ------------------------------------------------------------------ tiện ích âm thanh
def _gioi_han(x: np.ndarray, nguong: float = 0.85, tran: float = 0.96) -> np.ndarray:
    """Giới hạn biên độ mềm để không bao giờ vỡ tiếng (clipping)."""
    ax = np.abs(x)
    vuot = ax > nguong
    if not np.any(vuot):
        return x
    y = x.copy()
    khoang = tran - nguong
    y[vuot] = np.sign(x[vuot]) * (nguong + khoang * np.tanh((ax[vuot] - nguong) / khoang))
    return np.clip(y, -tran, tran)


def _chuan_hoa(x: np.ndarray, dinh: float = 0.90) -> np.ndarray:
    m = float(np.max(np.abs(x))) if x.size else 0.0
    if m < 1e-9:
        return x
    return x * (dinh / m)


def _mem_dau_cuoi(x: np.ndarray, dau_ms: float = 3.0, cuoi_ms: float = 10.0) -> np.ndarray:
    """Làm mượt đầu/cuối tránh tiếng tách đột ngột."""
    n = len(x)
    if n == 0:
        return x
    y = x.copy()
    n_dau = min(n // 2, int(TAN_SO * dau_ms / 1000.0))
    n_cuoi = min(n // 2, int(TAN_SO * cuoi_ms / 1000.0))
    if n_dau > 1:
        y[:n_dau] *= np.linspace(0.0, 1.0, n_dau)
    if n_cuoi > 1:
        y[-n_cuoi:] *= np.linspace(1.0, 0.0, n_cuoi)
    return y


def _ghi_wav(path: Path, mau: np.ndarray, tan_so: int = TAN_SO) -> None:
    """Ghi mảng float [-1, 1] ra file WAV 16-bit PCM mono bằng module wave chuẩn."""
    s = _gioi_han(np.asarray(mau, dtype=np.float64), nguong=0.85, tran=0.96)
    pcm = np.round(np.clip(s, -1.0, 1.0) * 32767.0).astype("<i2")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(tan_so)
        wf.writeframes(pcm.tobytes())


def _loc_dai_quet(thoi_luong: float, f_bat_dau: float, f_dinh: float, f_ket: float,
                  do_rong_oct: float, ti_le_dinh: float, hat_giong: int) -> np.ndarray:
    """Nhiễu trắng lọc dải quét tần số mượt bằng STFT overlap-add (thuần numpy)."""
    n = max(512, int(round(thoi_luong * TAN_SO)))
    rng = np.random.default_rng(hat_giong)
    win = 512
    hop = 128
    pad = win
    nhieu = rng.standard_normal(n + 2 * pad)
    cua_so = np.hanning(win)
    so_khung = (len(nhieu) - win) // hop + 1

    # Cắt khung vector hóa
    chi_so = np.arange(win)[None, :] + np.arange(so_khung)[:, None] * hop
    khung = nhieu[chi_so] * cua_so[None, :]
    pho = np.fft.rfft(khung, axis=1)
    freqs = np.fft.rfftfreq(win, d=1.0 / TAN_SO)
    freqs_safe = np.maximum(freqs, 1.0)

    # Đường quét tần số trung tâm theo thời gian u in [0, 1]
    u = np.linspace(0.0, 1.0, so_khung)
    u_len = np.clip(u / max(ti_le_dinh, 1e-6), 0.0, 1.0)
    u_xuong = np.clip((u - ti_le_dinh) / max(1.0 - ti_le_dinh, 1e-6), 0.0, 1.0)
    fc = np.where(
        u <= ti_le_dinh,
        f_bat_dau * (f_dinh / f_bat_dau) ** u_len,
        f_dinh * (f_ket / f_dinh) ** u_xuong,
    )
    # Bộ lọc thông dải Gaussian theo thang log2 tần số
    log_dist = np.log2(freqs_safe[None, :] / fc[:, None])
    mat_na = np.exp(-0.5 * (log_dist / do_rong_oct) ** 2)
    mat_na[:, 0] = 0.0  # bỏ DC

    khung_loc = np.fft.irfft(pho * mat_na, n=win, axis=1) * cua_so[None, :]
    ra = np.zeros(len(nhieu), dtype=np.float64)
    tong_w = np.zeros(len(nhieu), dtype=np.float64)
    w2 = cua_so ** 2
    for i in range(so_khung):
        bd = i * hop
        ra[bd:bd + win] += khung_loc[i]
        tong_w[bd:bd + win] += w2
    ra = ra / np.maximum(tong_w, 1e-8)
    y = ra[pad:pad + n]

    # Bao biên độ lên nhanh, xuống êm để điểm bắt đầu rõ năng lượng
    t = np.linspace(0.0, 1.0, n)
    t_len = np.clip(t / max(ti_le_dinh, 1e-6), 0.0, 1.0)
    t_xuong = np.clip((t - ti_le_dinh) / max(1.0 - ti_le_dinh, 1e-6), 0.0, 1.0)
    bao_amp = np.where(
        t <= ti_le_dinh,
        np.sin(0.5 * np.pi * t_len) ** 0.85,
        np.cos(0.5 * np.pi * t_xuong) ** 1.35,
    )
    return _mem_dau_cuoi(y * bao_amp, dau_ms=4.0, cuoi_ms=15.0)


# ------------------------------------------------------------------ 7 hiệu ứng âm thanh
def tao_whoosh() -> np.ndarray:
    """Tiếng gió lướt mượt ~0.45s (nhiễu trắng lọc dải quét tần số + bao biên độ lên-xuống)."""
    y = _loc_dai_quet(0.45, f_bat_dau=280.0, f_dinh=2600.0, f_ket=520.0,
                      do_rong_oct=0.75, ti_le_dinh=0.35, hat_giong=101)
    # Thêm lớp trầm nhẹ tạo độ dày
    t = np.arange(len(y)) / TAN_SO
    f_tram = 110.0 + 120.0 * np.sin(np.pi * (t / 0.45))
    phi = 2.0 * np.pi * np.cumsum(f_tram) / TAN_SO
    tram = np.sin(phi) * (np.sin(np.pi * (t / 0.45)) ** 1.4) * 0.12
    return _chuan_hoa(_mem_dau_cuoi(y + tram, dau_ms=5.0, cuoi_ms=20.0), 0.90)


def tao_vut() -> np.ndarray:
    """Tiếng vút gọn nhanh ~0.25s, hợp cho chuyển cảnh tốc độ cao."""
    y = _loc_dai_quet(0.25, f_bat_dau=360.0, f_dinh=3400.0, f_ket=680.0,
                      do_rong_oct=0.70, ti_le_dinh=0.30, hat_giong=202)
    return _chuan_hoa(_mem_dau_cuoi(y, dau_ms=3.0, cuoi_ms=12.0), 0.90)


def tao_pop() -> np.ndarray:
    """Tiếng bật (pop) gọn ~0.12s: sin quét nhanh xuống + decay."""
    n = int(round(0.12 * TAN_SO))
    t = np.arange(n) / TAN_SO
    freq = 140.0 + 780.0 * np.exp(-t / 0.016)
    phi = 2.0 * np.pi * np.cumsum(freq) / TAN_SO
    env = np.exp(-t / 0.024)
    y = (np.sin(phi) + 0.18 * np.sin(2.0 * phi) * np.exp(-t / 0.012)) * env
    return _chuan_hoa(_mem_dau_cuoi(y, dau_ms=1.5, cuoi_ms=10.0), 0.92)


def _chuong_don(f0: float, thoi_luong: float, tau: float, hat_giong: int) -> np.ndarray:
    """Tạo 1 tiếng chuông trong trẻo từ nhiều họa âm suy giảm dần."""
    n = int(round(thoi_luong * TAN_SO))
    t = np.arange(n) / TAN_SO
    # (bội số tần số, biên độ, hệ số decay so với tau)
    hoa_am = [
        (1.00, 1.00, 1.00),
        (2.00, 0.45, 0.65),
        (3.01, 0.25, 0.42),
        (4.18, 0.14, 0.28),
        (5.43, 0.08, 0.18),
    ]
    y = np.zeros(n, dtype=np.float64)
    for boi, amp, k in hoa_am:
        y += amp * np.sin(2.0 * np.pi * (f0 * boi) * t) * np.exp(-t / (tau * k))
    # Một chút tiếng gõ kim loại đầu nốt (5ms)
    rng = np.random.default_rng(hat_giong)
    go = rng.standard_normal(n) * np.exp(-t / 0.003) * 0.08
    return _mem_dau_cuoi(y + go, dau_ms=2.0, cuoi_ms=30.0)


def tao_ding() -> np.ndarray:
    """Tiếng chuông ding sáng trong ~0.80s."""
    y = _chuong_don(1046.5, 0.80, tau=0.25, hat_giong=303)
    return _chuan_hoa(y, 0.88)


def tao_tick() -> np.ndarray:
    """Tiếng click/tick ngắn gọn ~0.045s."""
    n = int(round(0.045 * TAN_SO))
    t = np.arange(n) / TAN_SO
    freq = 1200.0 + 1800.0 * np.exp(-t / 0.004)
    phi = 2.0 * np.pi * np.cumsum(freq) / TAN_SO
    tone = np.sin(phi) * np.exp(-t / 0.0055)
    rng = np.random.default_rng(404)
    click = rng.standard_normal(n) * np.exp(-t / 0.0025)
    # Lọc cao sơ bộ bằng sai phân bậc 1 để click sắc nét
    click = np.diff(click, prepend=0.0) * 0.45
    y = tone + click
    return _chuan_hoa(_mem_dau_cuoi(y, dau_ms=0.8, cuoi_ms=5.0), 0.90)


def tao_boom() -> np.ndarray:
    """Tiếng trầm bùng nổ ~0.60s: sin trầm quét xuống + ấm tai trên loa điện thoại."""
    n = int(round(0.60 * TAN_SO))
    t = np.arange(n) / TAN_SO
    freq = 38.0 + 118.0 * np.exp(-t / 0.085)
    phi = 2.0 * np.pi * np.cumsum(freq) / TAN_SO
    env = np.exp(-t / 0.19)
    # Họa âm bậc 2 và 3 nhẹ giúp nghe rõ lực trầm cả trên loa điện thoại
    y = (np.sin(phi)
         + 0.28 * np.sin(2.0 * phi) * np.exp(-t / 0.11)
         + 0.10 * np.sin(3.0 * phi) * np.exp(-t / 0.05)) * env
    # Cú đấm ngắn đầu âm
    rng = np.random.default_rng(505)
    thump = rng.standard_normal(n) * np.exp(-t / 0.008)
    # Làm mượt thump bằng trung bình trượt ngắn (low-pass)
    k = 18
    thump = np.convolve(thump, np.ones(k) / k, mode="same") * 0.25
    y = np.tanh((y + thump) * 1.25)
    return _chuan_hoa(_mem_dau_cuoi(y, dau_ms=3.0, cuoi_ms=35.0), 0.92)


def tao_tien() -> np.ndarray:
    """Tiếng ka-ching ~0.75s: 2 tiếng ding cao liên tiếp (chốt đơn, báo giá)."""
    tong_n = int(round(0.75 * TAN_SO))
    y = np.zeros(tong_n, dtype=np.float64)
    # Chuông 1 (E6 = 1318.5 Hz)
    c1 = _chuong_don(1318.5, 0.35, tau=0.11, hat_giong=606)
    y[:len(c1)] += c1 * 0.85
    # Chuông 2 (B6 = 1975.5 Hz) nối sau 0.11s, ngân lâu và sáng hơn
    tre = int(round(0.11 * TAN_SO))
    c2 = _chuong_don(1975.5, 0.64, tau=0.22, hat_giong=607)
    n2 = min(len(c2), tong_n - tre)
    y[tre:tre + n2] += c2[:n2] * 1.0
    # Tiếng lách cách xu rất ngắn ở đầu
    t = np.arange(tong_n) / TAN_SO
    rng = np.random.default_rng(608)
    xu = np.diff(rng.standard_normal(tong_n), prepend=0.0) * np.exp(-t / 0.008) * 0.08
    return _chuan_hoa(_mem_dau_cuoi(y + xu, dau_ms=1.5, cuoi_ms=25.0), 0.90)


HIEU_UNG = {
    "whoosh": (tao_whoosh, "tiếng gió lướt mượt (~0.45s)"),
    "vut": (tao_vut, "tiếng vút ngắn cho chuyển cảnh (~0.25s)"),
    "pop": (tao_pop, "tiếng bật nổ gọn khi hiện chữ/icon (~0.12s)"),
    "ding": (tao_ding, "tiếng chuông sáng trong (~0.8s)"),
    "tick": (tao_tick, "tiếng click/tích ngắn (~0.05s)"),
    "boom": (tao_boom, "tiếng trầm bùng nổ nhấn mạnh (~0.6s)"),
    "tien": (tao_tien, "tiếng ka-ching 2 chuông cao liên tiếp (~0.75s)"),
}

BIET_DANH = {
    "kaching": "tien",
    "ka-ching": "tien",
    "xu": "tien",
    "chuong": "ding",
    "click": "tick",
    "luot": "whoosh",
    "gio": "whoosh",
}


def _chuan_ten_am(ten: str) -> str:
    goc = ten_an_toan(ten.strip()).lower()
    goc = BIET_DANH.get(goc, goc)
    if goc not in HIEU_UNG:
        ds = ", ".join(HIEU_UNG)
        raise LoiNguoiDung(f"Không có hiệu ứng âm thanh '{ten}'. Chọn một trong: {ds}.")
    return goc


def _doc_danh_sach_tai(chuoi: str, thoi_luong_video: float) -> list[tuple[float, str]]:
    """Đọc chuỗi kiểu '0:whoosh, 3.2:pop, 0:07:ding' -> [(0.0, 'whoosh'), ...]."""
    muc_ds = [x.strip() for x in re.split(r"[,;]", chuoi) if x.strip()]
    if not muc_ds:
        raise LoiNguoiDung("Danh sách --tai đang trống. Ví dụ đúng: --tai \"0:whoosh, 3.2:pop, 7:ding\".")
    ket: list[tuple[float, str]] = []
    for muc in muc_ds:
        if ":" not in muc:
            raise LoiNguoiDung(f"Không hiểu mốc '{muc}'. Viết dạng <giây>:<tên âm>, ví dụ 3.2:pop hoặc 0:12:ding.")
        tg_str, ten_str = muc.rsplit(":", 1)
        t = thoi_gian(tg_str.strip())
        if t is None or t < 0:
            raise LoiNguoiDung(f"Mốc thời gian '{tg_str.strip()}' phải lớn hơn hoặc bằng 0.")
        if t >= thoi_luong_video:
            raise LoiNguoiDung(
                f"Mốc {dinh_dang_tg(t)} vượt quá độ dài video ({dinh_dang_tg(thoi_luong_video)})."
            )
        ket.append((t, _chuan_ten_am(ten_str)))
    ket.sort(key=lambda x: x[0])
    return ket


def _do_chuyen_canh(video: Path, thoi_luong: float, nguong: float = 0.35,
                    khoang_toi_thieu: float = KHOANG_CACH_CHUYEN_CANH) -> list[float]:
    """Tự dò các mốc chuyển cảnh bằng ffmpeg select='gt(scene,...)' + showinfo."""
    bao(f"⏳ Đang dò điểm chuyển cảnh (ngưỡng {nguong:g})...")
    cmd = [
        ffmpeg_exe(), "-hide_banner", "-nostdin", "-loglevel", "info",
        "-i", str(video),
        "-vf", f"select='gt(scene,{nguong:.3f})',showinfo",
        "-f", "null", "-",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        chi_tiet = (r.stderr or "").strip().splitlines()[-6:]
        raise RuntimeError("Lỗi khi dò chuyển cảnh:\n" + "\n".join(chi_tiet))
    raw = [float(m) for m in re.findall(r"pts_time:\s*([0-9]+(?:\.[0-9]+)?)", r.stderr or "")]
    raw.sort()
    diem: list[float] = []
    for t in raw:
        if t < 0.0 or t >= thoi_luong:
            continue
        if not diem or (t - diem[-1]) >= khoang_toi_thieu:
            diem.append(round(t, 3))
    return diem


def _ghep_kenh_hieu_ung(su_kien: list[tuple[float, str]], thoi_luong: float, am_luong: float) -> np.ndarray:
    """Trộn sẵn tất cả hiệu ứng âm thanh vào 1 mảng numpy dài đúng bằng video."""
    tong_mau = max(1, int(round(thoi_luong * TAN_SO)))
    bo_dem = np.zeros(tong_mau, dtype=np.float64)
    cache: dict[str, np.ndarray] = {}
    for t, ten in su_kien:
        if ten not in cache:
            cache[ten] = HIEU_UNG[ten][0]()
        am = cache[ten]
        bd = int(round(t * TAN_SO))
        if bd >= tong_mau:
            continue
        con = min(len(am), tong_mau - bd)
        bo_dem[bd:bd + con] += am[:con] * am_luong
    # Làm mượt nhẹ 10ms cuối track để tránh bị cắt ngang gây tiếng tách
    bo_dem = _mem_dau_cuoi(bo_dem, dau_ms=0.0, cuoi_ms=10.0)
    return _gioi_han(bo_dem, nguong=0.80, tran=0.92)


# ------------------------------------------------------------------ lệnh CLI
def lenh_am_hieu_ung(a) -> None:
    p = _video(a.video)
    info = doc_thong_tin(p)
    if not (0.05 <= a.am_luong <= 2.0):
        raise LoiNguoiDung("Âm lượng hiệu ứng nên trong khoảng 0.05 đến 2.0 (mặc định 0.6).")
    if not (0.05 <= a.nguong_canh <= 0.95):
        raise LoiNguoiDung("Ngưỡng chuyển cảnh nên trong khoảng 0.05 đến 0.95 (mặc định 0.35).")
    if not a.tai and not a.theo_chuyen_canh:
        raise LoiNguoiDung(
            'Hãy chỉ định mốc chèn bằng --tai (ví dụ: --tai "0:whoosh, 3.2:pop") hoặc bật --theo-chuyen-canh.'
        )

    su_kien: list[tuple[float, str]] = []
    if a.tai:
        su_kien += _doc_danh_sach_tai(a.tai, info.thoi_luong)

    diem_canh: list[float] = []
    if a.theo_chuyen_canh:
        am_canh = _chuan_ten_am(a.am_chuyen_canh)
        diem_canh = _do_chuyen_canh(p, info.thoi_luong, nguong=a.nguong_canh)
        for t in diem_canh:
            su_kien.append((t, am_canh))
        if diem_canh:
            bao(f"🔎 Tìm thấy {len(diem_canh)} điểm chuyển cảnh: {', '.join(dinh_dang_tg(t) for t in diem_canh)}")
        else:
            bao("⚠️ Không phát hiện điểm chuyển cảnh rõ rệt nào (có thể thử hạ --nguong-canh xuống 0.2).")

    su_kien.sort(key=lambda x: x[0])
    out = file_ra(p, "am-hieu-ung", ".mp4")

    if not su_kien:
        maps = ["-map", "0:v:0"] + (["-map", "0:a:0"] if info.co_tieng else [])
        chay_ffmpeg(["-i", str(p), *maps, *MA_HOA, str(out)], mo_ta="Xuất video (không có mốc hiệu ứng)")
        ket_qua(out, so_hieu_ung=0, diem_chuyen_canh=[])
        return

    # Trộn sẵn toàn bộ hiệu ứng vào 1 file WAV tạm tên đơn giản rồi ghép một lần với ffmpeg
    td = Path(tempfile.mkdtemp(prefix="studio_sfx_"))
    try:
        # Đệm thêm 0.1s khi video có tiếng để amix duration=first không bị hụt cuối
        dai_wav = info.thoi_luong + (0.1 if info.co_tieng else 0.0)
        kenh = _ghep_kenh_hieu_ung(su_kien, dai_wav, a.am_luong)
        _ghi_wav(td / "sfx.wav", kenh)
        if info.co_tieng:
            loc = (
                "[0:a:0]aresample=44100,aformat=channel_layouts=stereo[g];"
                "[1:a]aresample=44100,aformat=channel_layouts=stereo[s];"
                "[g][s]amix=inputs=2:duration=first:normalize=0,"
                "alimiter=limit=0.89:attack=5:release=50:level=disabled:latency=1[a]"
            )
        else:
            loc = (
                f"[1:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{info.thoi_luong:.3f},"
                "alimiter=limit=0.89:attack=5:release=50:level=disabled:latency=1[a]"
            )
        chay_ffmpeg(
            ["-i", str(p), "-i", "sfx.wav", "-filter_complex", loc,
             "-map", "0:v:0", "-map", "[a]", *MA_HOA, str(out)],
            cwd=td,
            mo_ta=f"Chèn {len(su_kien)} hiệu ứng âm thanh vào video",
        )
    finally:
        shutil.rmtree(td, ignore_errors=True)

    bao(f"✅ Đã chèn {len(su_kien)} hiệu ứng âm thanh.")
    ket_qua(out, so_hieu_ung=len(su_kien), diem_chuyen_canh=diem_canh)


def lenh_tao_am(a) -> None:
    ten = _chuan_ten_am(a.ten)
    if not (1 <= a.lap <= 20):
        raise LoiNguoiDung("Số lần lặp (--lap) phải từ 1 đến 20.")
    if not (0.05 <= a.am_luong <= 1.0):
        raise LoiNguoiDung("Âm lượng phải từ 0.05 đến 1.0.")

    am = HIEU_UNG[ten][0]() * a.am_luong
    if a.lap > 1:
        nghi = np.zeros(int(round(0.25 * TAN_SO)), dtype=np.float64)
        phan: list[np.ndarray] = []
        for i in range(a.lap):
            if i > 0:
                phan.append(nghi)
            phan.append(am)
        ket = np.concatenate(phan)
    else:
        ket = am

    hau_to = f"lap-{a.lap}" if a.lap > 1 else "mau"
    out = file_ra(Path(f"am-{ten}.wav"), hau_to, ".wav")
    _ghi_wav(out, ket)
    thoi_luong = len(ket) / TAN_SO
    bao(f"✅ Đã tạo file âm '{ten}' ({HIEU_UNG[ten][1]}), dài {thoi_luong:.2f}s.")
    ket_qua(out, hieu_ung=ten, lap=a.lap, thoi_luong=round(thoi_luong, 2))


def them_lenh(L, VI_TRI) -> None:
    ds_am = ", ".join(HIEU_UNG)
    p = L("am-hieu-ung", lenh_am_hieu_ung,
          "Chèn hiệu ứng âm thanh tự tạo (whoosh, pop, ding, tick, boom, tien, vut) vào video")
    p.add_argument("video", help="video đầu vào (có tiếng hoặc không tiếng đều chạy được)")
    p.add_argument("--tai", help=f'mốc chèn dạng "giây:tên âm", vd "0:whoosh, 3.2:pop, 7:ding". Âm có sẵn: {ds_am}')
    p.add_argument("--am-luong", type=float, default=0.6, help="âm lượng hiệu ứng 0.05-2.0 (mặc định 0.6)")
    p.add_argument("--theo-chuyen-canh", action="store_true",
                   help="tự dò điểm chuyển cảnh và đặt tiếng vút tại mỗi điểm (tối đa 1 âm/0.8s)")
    p.add_argument("--nguong-canh", type=float, default=0.35,
                   help="độ nhạy dò chuyển cảnh 0.05-0.95 (mặc định 0.35, số nhỏ dễ bắt hơn)")
    p.add_argument("--am-chuyen-canh", default="vut",
                   help=f"hiệu ứng dùng cho chuyển cảnh (mặc định: vut; chọn: {ds_am})")

    p2 = L("tao-am", lenh_tao_am, "Xuất riêng 1 file hiệu ứng âm thanh (.wav) để nghe thử hoặc dùng nơi khác")
    p2.add_argument("ten", help=f"tên hiệu ứng: {ds_am}")
    p2.add_argument("--lap", type=int, default=1, help="số lần lặp lại (mặc định 1)")
    p2.add_argument("--am-luong", type=float, default=1.0, help="âm lượng 0.05-1.0 (mặc định 1.0)")
