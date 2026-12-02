"""Bố cục và nhịp dựng nâng cao: chia đôi màn hình (A vs B) và đổi nhịp tốc độ (speed ramp) trong 1 clip."""
from __future__ import annotations

import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from .common import (
    LoiNguoiDung,
    bao,
    chay_ffmpeg,
    dinh_dang_tg,
    doc_thong_tin,
    file_ra,
    ket_qua,
    kich_thuoc_ti_le,
    mau_rgb,
    thoi_gian,
)
from .image import dung_vung_an_toan, le_an_toan, them_vung_an_toan, ve_khoi_chu
from .video import MA_HOA, _atempo, _video, chan, loc_khung

MA_HOA_HINH = [
    "-c:v", "libx264", "-preset", "medium", "-crf", "20",
    "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart",
]


def _mau_hex(rgb: tuple[int, int, int]) -> str:
    return f"0x{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def _fps_chung(*infos) -> float:
    ds = [i.fps for i in infos if i.fps and 15.0 <= i.fps <= 60.0]
    if not ds:
        return 30.0
    if len(ds) == 1 or max(ds) - min(ds) < 0.5:
        return round(ds[0], 3)
    return 30.0


# ---------------------------------------------------------------- chia-doi
def _tach_nhan(raw: str | None) -> tuple[str, str]:
    if not raw:
        return "", ""
    parts = [p.strip() for p in raw.split("|")]
    if len(parts) > 2:
        raise LoiNguoiDung("Nhãn chỉ gồm tối đa 2 phần ngăn bằng dấu |, ví dụ: 'TRƯỚC|SAU'.")
    if len(parts) == 1:
        return parts[0], ""
    return parts[0], parts[1]


def _tao_anh_nhan(text: str, w_nua: int, h_nua: int, out: Path, gioi_han: tuple[int, int] | None) -> None:
    co = max(22, int(min(w_nua, h_nua) * 0.055))
    rong = max(80, int(w_nua * 0.85))
    lop = ve_khoi_chu(
        text,
        rong_toi_da=min(rong, gioi_han[0]) if gioi_han else rong,
        co_chu=co,
        mau=(255, 255, 255),
        vien=(0, 0, 0),
        nen=(0, 0, 0, 185),
        dam="rat-dam",
    )
    if gioi_han:
        lop.thumbnail(gioi_han, Image.Resampling.LANCZOS)
    lop.save(out)


def lenh_chia_doi(a) -> None:
    pa = _video(a.video_a)
    pb = _video(a.video_b)
    W, H = kich_thuoc_ti_le(a.ti_le)
    W, H = chan(W), chan(H)

    vien = int(a.vien)
    if vien < 0:
        raise LoiNguoiDung("Độ dày viền (--vien) phải lớn hơn hoặc bằng 0.")
    gioi_han_vien = min(W, H) // 4
    if vien >= gioi_han_vien:
        raise LoiNguoiDung(f"Độ dày viền ({vien}px) quá lớn so với khung {W}x{H} (nên nhỏ hơn {gioi_han_vien}px).")
    mau_v = mau_rgb(a.mau_vien)
    nhan_a, nhan_b = _tach_nhan(a.nhan)

    ia, ib = doc_thong_tin(pa), doc_thong_tin(pb)
    if ia.thoi_luong <= 0 or ib.thoi_luong <= 0:
        raise LoiNguoiDung("Không đọc được độ dài của một trong hai video.")

    T = min(ia.thoi_luong, ib.thoi_luong) if a.cat_ngan else max(ia.thoi_luong, ib.thoi_luong)
    fps = _fps_chung(ia, ib)

    if a.huong == "doc":
        w1, h1 = W, chan(H / 2)
        w2, h2 = W, H - h1
        x_b0, y_b0 = 0, h1
        ghep_filter = "vstack=inputs=2"
        vien_y = max(0, h1 - vien // 2)
        draw_vien = f"drawbox=x=0:y={vien_y}:w={W}:h={vien}:color={_mau_hex(mau_v)}:t=fill"
    else:
        w1, h1 = chan(W / 2), H
        w2, h2 = W - w1, H
        x_b0, y_b0 = w1, 0
        ghep_filter = "hstack=inputs=2"
        vien_x = max(0, w1 - vien // 2)
        draw_vien = f"drawbox=x={vien_x}:y=0:w={vien}:h={H}:color={_mau_hex(mau_v)}:t=fill"

    def _chuan_hinh(idx: int, w: int, h: int, dur: float, nhan: str) -> str:
        buoc = [loc_khung(w, h, "cat", f"{idx}:v", f"k{idx}")]
        chuoi = f"[k{idx}]fps={fps:g}"
        if not a.cat_ngan and dur < T - 0.02:
            bu = T - dur + 0.5
            chuoi += f",tpad=stop_mode=clone:stop_duration={bu:.3f}"
        chuoi += f",trim=duration={T:.3f},setpts=PTS-STARTPTS,format=yuv420p[{nhan}]"
        buoc.append(chuoi)
        return ";".join(buoc)

    td = Path(tempfile.mkdtemp(prefix="studio_"))
    try:
        args: list[str] = ["-i", str(pa), "-i", str(pb)]
        loc: list[str] = [
            _chuan_hinh(0, w1, h1, ia.thoi_luong, "va"),
            _chuan_hinh(1, w2, h2, ib.thoi_luong, "vb"),
        ]
        cur_v = "v_ghep"
        loc.append(f"[va][vb]{ghep_filter}[{cur_v}]")
        if vien > 0:
            loc.append(f"[{cur_v}]{draw_vien}[v_vien]")
            cur_v = "v_vien"

        so_vao = 2
        nua_vien = vien - vien // 2
        che_do = getattr(a, "vung_an_toan", "chung")
        for chu, w, h, x0, y0 in ((nhan_a, w1, h1, 0, 0), (nhan_b, w2, h2, x_b0, y_b0)):
            if not chu:
                continue
            le = max(16, int(min(w, h) * 0.04))
            x = x0 + le + (nua_vien if x0 else 0)
            y = y0 + le + (nua_vien if y0 else 0)
            gioi_han = None
            if dung_vung_an_toan(W, H, che_do):
                tren, duoi, trai, phai = le_an_toan(W, H, che_do, le)
                x, y = max(x, trai), max(y, tren)
                # Giao của vùng an toàn và nửa khung đang chứa nhãn, trừ vạch chia.
                x_cuoi = min(W - phai, x0 + w - (vien // 2 if x0 + w < W else 0))
                y_cuoi = min(H - duoi, y0 + h - (vien // 2 if y0 + h < H else 0))
                gioi_han = (x_cuoi - x, y_cuoi - y)
            png = td / f"nhan{so_vao}.png"
            _tao_anh_nhan(chu, w, h, png, gioi_han)
            args += ["-i", str(png)]
            ra = f"v_n{so_vao}"
            loc.append(f"[{cur_v}][{so_vao}:v]overlay={x}:{y}[{ra}]")
            cur_v = ra
            so_vao += 1

        loc.append(f"[{cur_v}]format=yuv420p[v]")

        # Xử lý âm thanh
        def _am(idx: int, nhan: str) -> str:
            return (
                f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"apad=whole_dur={T:.3f},atrim=0:{T:.3f},asetpts=PTS-STARTPTS[{nhan}]"
            )

        co_tieng_ra = False
        if a.tieng == "a":
            if ia.co_tieng:
                loc.append(_am(0, "a"))
                co_tieng_ra = True
            else:
                bao("ℹ️ Video A không có tiếng — video kết quả sẽ không có tiếng.")
        elif a.tieng == "b":
            if ib.co_tieng:
                loc.append(_am(1, "a"))
                co_tieng_ra = True
            else:
                bao("ℹ️ Video B không có tiếng — video kết quả sẽ không có tiếng.")
        elif a.tieng == "ca-hai":
            if ia.co_tieng and ib.co_tieng:
                loc.append(_am(0, "aa"))
                loc.append(_am(1, "ab"))
                loc.append("[aa][ab]amix=inputs=2:duration=first:dropout_transition=0[a]")
                co_tieng_ra = True
            elif ia.co_tieng:
                loc.append(_am(0, "a"))
                co_tieng_ra = True
            elif ib.co_tieng:
                loc.append(_am(1, "a"))
                co_tieng_ra = True
            else:
                bao("ℹ️ Cả hai video đều không có tiếng — video kết quả sẽ không có tiếng.")

        maps = ["-map", "[v]"] + (["-map", "[a]"] if co_tieng_ra else [])
        codec = MA_HOA if co_tieng_ra else MA_HOA_HINH
        out = file_ra(pa, f"chia-doi-{a.huong}", ".mp4")
        chay_ffmpeg(
            [*args, "-filter_complex", ";".join(loc), *maps, "-t", f"{T:.3f}", *codec, str(out)],
            mo_ta=f"Chia đôi màn hình ({'trên/dưới' if a.huong == 'doc' else 'trái/phải'}, {W}x{H})",
        )
        ket_qua(out, kich_thuoc=f"{W}x{H}", thoi_luong=round(T, 2), huong=a.huong, co_tieng=co_tieng_ra)
    finally:
        shutil.rmtree(td, ignore_errors=True)


# ---------------------------------------------------------------- doi-nhip
@dataclass
class _DoanTocDo:
    bd: float
    kt: float
    he_so: float


@dataclass
class _ManhPTS:
    """Một đoạn trên trục thời gian gốc: độ chậm p(t) chạy tuyến tính từ p1 -> p2."""
    bd: float
    kt: float
    p1: float
    p2: float
    tau_bd: float

    @property
    def thoi_luong_ra(self) -> float:
        return 0.5 * (self.p1 + self.p2) * (self.kt - self.bd)

    def bieu_thuc(self) -> str:
        dt = self.kt - self.bd
        if abs(self.p2 - self.p1) < 1e-6 or dt <= 1e-6:
            return f"({self.tau_bd:.6f}+{self.p1:.6f}*(T-{self.bd:.6f}))"
        he_so_b2 = (self.p2 - self.p1) / (2.0 * dt)
        return (
            f"({self.tau_bd:.6f}+{self.p1:.6f}*(T-{self.bd:.6f})"
            f"+({he_so_b2:.6f})*(T-{self.bd:.6f})*(T-{self.bd:.6f}))"
        )


def _doc_doan(raw: str, tong_dai: float) -> list[_DoanTocDo]:
    if not raw or not raw.strip():
        raise LoiNguoiDung('Chưa nhập danh sách đoạn. Ví dụ: --doan "0-2:1, 2-3.5:0.4, 3.5-6:2"')
    ds: list[_DoanTocDo] = []
    for muc in raw.replace(";", ",").split(","):
        muc = muc.strip()
        if not muc:
            continue
        if ":" not in muc:
            raise LoiNguoiDung(f"Không hiểu đoạn '{muc}'. Đúng mẫu: 'bắt_đầu-kết_thúc:tốc_độ', ví dụ '2-3.5:0.4'.")
        khoang, hs_raw = muc.rsplit(":", 1)
        if "-" not in khoang:
            raise LoiNguoiDung(f"Thiếu dấu '-' trong đoạn '{muc}'. Đúng mẫu: 'bắt_đầu-kết_thúc:tốc_độ'.")
        phan = khoang.split("-")
        if len(phan) != 2 or not phan[0].strip() or not phan[1].strip():
            raise LoiNguoiDung(f"Khoảng thời gian '{khoang.strip()}' không hợp lệ. Ví dụ đúng: '2-3.5:0.4'.")
        bd = thoi_gian(phan[0].strip())
        kt = thoi_gian(phan[1].strip())
        if bd is None or kt is None or bd < 0:
            raise LoiNguoiDung(f"Mốc thời gian trong đoạn '{muc}' không hợp lệ.")
        if kt <= bd:
            raise LoiNguoiDung(f"Đoạn '{muc}' không hợp lệ: mốc kết thúc phải lớn hơn mốc bắt đầu.")
        try:
            hs = float(hs_raw.strip().rstrip("xX"))
        except ValueError:
            raise LoiNguoiDung(f"Hệ số tốc độ '{hs_raw.strip()}' trong đoạn '{muc}' không phải số hợp lệ.")
        if not 0.25 <= hs <= 4.0:
            raise LoiNguoiDung(f"Hệ số tốc độ {hs:g} ở đoạn '{muc}' phải nằm trong khoảng 0.25 đến 4.")
        if bd >= tong_dai - 0.01:
            raise LoiNguoiDung(
                f"Đoạn {dinh_dang_tg(bd)}–{dinh_dang_tg(kt)} nằm ngoài độ dài video ({dinh_dang_tg(tong_dai)})."
            )
        if kt > tong_dai + 0.05:
            raise LoiNguoiDung(
                f"Đoạn {dinh_dang_tg(bd)}–{dinh_dang_tg(kt)} vượt quá độ dài video ({dinh_dang_tg(tong_dai)})."
            )
        kt = min(kt, tong_dai)
        ds.append(_DoanTocDo(bd, kt, hs))

    if not ds:
        raise LoiNguoiDung('Chưa có đoạn nào hợp lệ. Ví dụ: --doan "0-2:1, 2-3.5:0.4, 3.5-6:2"')

    ds.sort(key=lambda x: x.bd)
    for truoc, sau in zip(ds, ds[1:]):
        if truoc.kt > sau.bd + 1e-4:
            raise LoiNguoiDung(
                f"Hai đoạn bị chồng nhau: {dinh_dang_tg(truoc.bd)}–{dinh_dang_tg(truoc.kt)} "
                f"và {dinh_dang_tg(sau.bd)}–{dinh_dang_tg(sau.kt)}."
            )
    return ds


def _lap_day_doan(khai_bao: list[_DoanTocDo], tong_dai: float) -> list[_DoanTocDo]:
    """Lấp các khoảng chưa khai báo bằng tốc độ 1.0 và gộp đoạn liền kề cùng tốc độ."""
    day: list[_DoanTocDo] = []
    pos = 0.0
    for d in khai_bao:
        if d.bd - pos >= 0.02:
            day.append(_DoanTocDo(pos, d.bd, 1.0))
        elif day:
            day[-1].kt = d.bd
        else:
            d = _DoanTocDo(0.0, d.kt, d.he_so)
        day.append(_DoanTocDo(d.bd, d.kt, d.he_so))
        pos = d.kt
    if tong_dai - pos >= 0.02:
        day.append(_DoanTocDo(pos, tong_dai, 1.0))
    elif day:
        day[-1].kt = tong_dai

    # Gộp đoạn kề nhau có cùng tốc độ
    gop: list[_DoanTocDo] = []
    for d in day:
        if gop and abs(gop[-1].he_so - d.he_so) < 1e-6:
            gop[-1].kt = d.kt
        else:
            gop.append(d)
    return gop


def _tao_manh_muot(doan: list[_DoanTocDo], muot: bool) -> tuple[list[_ManhPTS], list[_DoanTocDo]]:
    """Sinh danh sách mảnh PTS cho video (mượt bậc 2 nếu muot=True) và đoạn âm thanh đồng bộ."""
    if not muot or len(doan) == 1:
        manh_v: list[_ManhPTS] = []
        tau = 0.0
        for d in doan:
            p = 1.0 / d.he_so
            m = _ManhPTS(d.bd, d.kt, p, p, tau)
            manh_v.append(m)
            tau += m.thoi_luong_ra
        return manh_v, doan

    # Với mỗi ranh giới i giữa doan[i] và doan[i+1], lấy nửa vùng chuyển tối đa 0.15s (tổng ~0.3s)
    n = len(doan)
    nua_vung = [0.0] * (n - 1)
    for i in range(n - 1):
        d1 = doan[i].kt - doan[i].bd
        d2 = doan[i + 1].kt - doan[i + 1].bd
        h = min(0.15, d1 * 0.4, d2 * 0.4)
        nua_vung[i] = h if h >= 0.03 else 0.0

    # Xây chuỗi mảnh video và âm thanh khớp tổng thời lượng từng mili-giây
    manh_v = []
    doan_a: list[_DoanTocDo] = []
    tau = 0.0

    for i, d in enumerate(doan):
        trai = nua_vung[i - 1] if i > 0 else 0.0
        phai = nua_vung[i] if i < n - 1 else 0.0
        s_giua = d.bd + trai
        e_giua = d.kt - phai
        p = 1.0 / d.he_so

        if e_giua - s_giua > 1e-4:
            m = _ManhPTS(s_giua, e_giua, p, p, tau)
            manh_v.append(m)
            tau += m.thoi_luong_ra
            doan_a.append(_DoanTocDo(s_giua, e_giua, d.he_so))

        if phai > 0.0:
            r_bd = d.kt - phai
            r_kt = d.kt + phai
            p1 = p
            p2 = 1.0 / doan[i + 1].he_so
            m_ramp = _ManhPTS(r_bd, r_kt, p1, p2, tau)
            manh_v.append(m_ramp)
            tau += m_ramp.thoi_luong_ra

            # Âm thanh trong vùng chuyển: chia 2 bước trung bình điều hòa (nếu đủ rộng) để đổi mượt & khớp thời lượng
            if 2.0 * phai >= 0.20:
                r_giua = d.kt
                p_giua = 0.5 * (p1 + p2)
                v_a = 2.0 / (p1 + p_giua)
                v_b = 2.0 / (p_giua + p2)
                doan_a.append(_DoanTocDo(r_bd, r_giua, v_a))
                doan_a.append(_DoanTocDo(r_giua, r_kt, v_b))
            else:
                v_tb = 2.0 / (p1 + p2)
                doan_a.append(_DoanTocDo(r_bd, r_kt, v_tb))

    return manh_v, doan_a


def _cay_setpts(manh: list[_ManhPTS]) -> str:
    """Dựng cây điều kiện cân bằng if(lt(T,...), ..., ...) để tránh lồng sâu khi nhiều đoạn."""
    if len(manh) == 1:
        return manh[0].bieu_thuc()
    mid = len(manh) // 2
    moc = manh[mid].bd
    trai = _cay_setpts(manh[:mid])
    phai = _cay_setpts(manh[mid:])
    return f"if(lt(T,{moc:.6f}),{trai},{phai})"


def lenh_doi_nhip(a) -> None:
    p = _video(a.video)
    info = doc_thong_tin(p)
    if info.thoi_luong <= 0:
        raise LoiNguoiDung(f"Không đọc được độ dài của video '{p.name}'.")

    khai_bao = _doc_doan(a.doan, info.thoi_luong)
    day_du = _lap_day_doan(khai_bao, info.thoi_luong)
    manh_v, doan_a = _tao_manh_muot(day_du, bool(a.muot))

    tong_ra = sum(m.thoi_luong_ra for m in manh_v)
    fps = _fps_chung(info)

    pts_expr = _cay_setpts(manh_v)
    loc: list[str] = [
        f"[0:v]setpts=PTS-STARTPTS,setpts='({pts_expr})/TB',fps={fps:g},format=yuv420p[v]"
    ]

    co_tieng_ra = info.co_tieng and not a.bo_tieng
    if co_tieng_ra:
        # Lọc bỏ đoạn âm thanh quá ngắn (< 0.02s) để atempo không lỗi buffer rỗng
        am_hop_le = [d for d in doan_a if d.kt - d.bd >= 0.02]
        if not am_hop_le:
            co_tieng_ra = False
        elif len(am_hop_le) == 1:
            d = am_hop_le[0]
            tem = f",{_atempo(d.he_so)}" if abs(d.he_so - 1.0) > 1e-4 else ""
            loc.append(
                f"[0:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"atrim=start={d.bd:.4f}:end={d.kt:.4f},asetpts=PTS-STARTPTS{tem}[a]"
            )
        else:
            n = len(am_hop_le)
            nhanh = "".join(f"[as{i}]" for i in range(n))
            loc.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit={n}{nhanh}")
            noi = ""
            for i, d in enumerate(am_hop_le):
                tem = f",{_atempo(d.he_so)}" if abs(d.he_so - 1.0) > 1e-4 else ""
                loc.append(f"[as{i}]atrim=start={d.bd:.4f}:end={d.kt:.4f},asetpts=PTS-STARTPTS{tem}[ao{i}]")
                noi += f"[ao{i}]"
            loc.append(f"{noi}concat=n={n}:v=0:a=1[a]")

    maps = ["-map", "[v]"] + (["-map", "[a]"] if co_tieng_ra else [])
    codec = MA_HOA if co_tieng_ra else MA_HOA_HINH
    hau_to = "doi-nhip-muot" if a.muot else "doi-nhip"
    out = file_ra(p, hau_to, ".mp4")
    chay_ffmpeg(
        ["-i", str(p), "-filter_complex", ";".join(loc), *maps, *codec, str(out)],
        mo_ta=f"Đổi nhịp tốc độ ({len(day_du)} đoạn" + (", chuyển mượt" if a.muot else "") + f", ~{tong_ra:.1f}s)",
    )
    ket_qua(
        out,
        thoi_luong_goc=round(info.thoi_luong, 2),
        thoi_luong_du_kien=round(tong_ra, 2),
        so_doan=len(day_du),
        muot=bool(a.muot),
        co_tieng=co_tieng_ra,
    )


# ---------------------------------------------------------------- đăng ký lệnh CLI
def them_lenh(L, VI_TRI) -> None:
    p = L("chia-doi", lenh_chia_doi, "Chia đôi màn hình so sánh 2 video (trên/dưới hoặc trái/phải)")
    them_vung_an_toan(p)
    p.add_argument("video_a", help="video thứ nhất (nửa trên hoặc nửa trái)")
    p.add_argument("video_b", help="video thứ hai (nửa dưới hoặc nửa phải)")
    p.add_argument("--huong", default="doc", choices=["doc", "ngang"],
                   help="doc = trên/dưới (hợp khung dọc) | ngang = trái/phải (mặc định: doc)")
    p.add_argument("--ti-le", default="9:16",
                   help="khung hình đầu ra: 9:16 | 16:9 | 1:1 | 4:5 (mặc định: 9:16)")
    p.add_argument("--nhan", help="nhãn chữ tiếng Việt cho 2 nửa, ngăn bằng dấu |, ví dụ: 'TRƯỚC|SAU'")
    p.add_argument("--tieng", default="a", choices=["a", "b", "ca-hai", "khong"],
                   help="chọn âm thanh: a | b | ca-hai | khong (mặc định: a)")
    p.add_argument("--vien", type=int, default=6,
                   help="độ dày đường viền ngăn cách giữa 2 nửa theo pixel (0 = không viền, mặc định: 6)")
    p.add_argument("--mau-vien", default="#FFFFFF",
                   help="màu đường viền ngăn cách: #RRGGBB hoặc trang/den/vang/do... (mặc định: #FFFFFF)")
    p.add_argument("--cat-ngan", action="store_true",
                   help="cắt theo video ngắn hơn (mặc định: theo video dài hơn, video ngắn giữ khung cuối)")

    p = L("doi-nhip", lenh_doi_nhip, "Đổi tốc độ nhiều đoạn trong cùng 1 video (speed ramp nhanh–chậm–nhanh)")
    p.add_argument("video", help="video cần đổi nhịp tốc độ")
    p.add_argument("--doan", required=True,
                   help="các đoạn mốc-tốc độ, vd: '0-2:1, 2-3.5:0.4, 3.5-6:2' (hệ số 0.25–4; ngoài mốc giữ tốc độ 1)")
    p.add_argument("--bo-tieng", action="store_true", help="bỏ âm thanh của video")
    p.add_argument("--muot", action="store_true",
                   help="chuyển tốc độ mượt dần trong khoảng 0.3 giây ở mỗi mốc đổi nhịp")
