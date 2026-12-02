"""Phụ đề: nghe giọng nói -> file .srt (+ .tu.json) và đốt phụ đề ASS vào video."""
from __future__ import annotations

import json
import math
import re
import shutil
import tempfile
import unicodedata
from bisect import bisect_left, bisect_right
from contextlib import ExitStack
from itertools import count
from pathlib import Path

from .common import (AM_THANH_EXT, FONT_TEN, FONTS, VIDEO_EXT, LoiNguoiDung, bao, chay_ffmpeg, doc_thong_tin,
                     file_ra, ket_qua, mau_rgb, tim_file)
from .image import dung_vung_an_toan, le_an_toan

MO_HINH = {"nhanh": "base", "vua": "small", "chuan": "medium", "tot-nhat": "large-v3"}

# Kiểu SRT gốc dùng hệ tọa độ mặc định của bộ đọc SRT trong FFmpeg.
KIEU_CU = {
    "tiktok": ("Bold=1,PrimaryColour=&H0000E5FF,OutlineColour=&H00000000,BorderStyle=1", 3, 0),
    "don-gian": ("Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1", 2, 1),
    "hop-den": ("Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H90000000,BackColour=&H90000000,BorderStyle=3", 5, 0),
    "trang-den": ("Bold=1,PrimaryColour=&H00000000,OutlineColour=&H00FFFFFF,BorderStyle=1", 3, 0),
}
KIEU = (*KIEU_CU, "vang-dam", "nen-mau", "karaoke")


def _tg_srt(t: float) -> str:
    t = max(0.0, t)
    h, r = divmod(int(t * 1000), 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _tg_ass(t: float) -> str:
    t = max(0.0, t)
    cs_tong = int(round(t * 100))
    h, r = divmod(cs_tong, 360000)
    m, r = divmod(r, 6000)
    s, cs = divmod(r, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _doc_srt(p: Path) -> list[tuple[float, float, str]]:
    def to_s(x: str) -> float:
        h, m, s = x.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)

    try:
        raw = unicodedata.normalize("NFC", p.read_text(encoding="utf-8-sig")).strip()
    except (OSError, UnicodeError) as e:
        raise LoiNguoiDung(f"Không đọc được file phụ đề '{p.name}': {e}")
    if not raw:
        return []
    cues = []
    for block in re.split(r"\n\s*\n", raw):
        lines = block.strip().splitlines()
        for i, l in enumerate(lines):
            if "-->" in l:
                try:
                    a, b = (x.strip() for x in l.split("-->", 1))
                    txt = "\n".join(lines[i + 1:]).strip()
                    bd, kt = to_s(a), to_s(b.split()[0])
                    if not (math.isfinite(bd) and math.isfinite(kt) and 0 <= bd < kt):
                        raise ValueError
                    if txt:
                        cues.append((bd, kt, txt))
                except (ValueError, IndexError) as e:
                    raise LoiNguoiDung(f"Mốc thời gian trong '{p.name}' chưa đúng: {l}") from e
                break
    return cues


def _noi_dung_srt(cues: list[tuple[float, float, str]]) -> str:
    return "\n".join(f"{i}\n{_tg_srt(a)} --> {_tg_srt(b)}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1))


def _luu_ban_chep(p: Path, cues, ds_tu) -> tuple[Path, Path, Path]:
    noi_dung = (_noi_dung_srt(cues), " ".join(t for _, _, t in cues),
                json.dumps(ds_tu, ensure_ascii=False, indent=2))
    for lan in count(1):
        srt = file_ra(p, "phu-de" if lan == 1 else f"phu-de-{lan}", ".srt")
        files = (srt, srt.with_suffix(".txt"), srt.with_suffix(".tu.json"))
        try:
            # Cả ba file phải cùng tên gốc, kể cả khi người dùng đã dời riêng .srt.
            with ExitStack() as don_do_dang, ExitStack() as mo:
                for file, text in zip(files, noi_dung):
                    f = mo.enter_context(file.open("x", encoding="utf-8"))
                    don_do_dang.callback(file.unlink)
                    f.write(text)
                mo.close()
                don_do_dang.pop_all()
            return files
        except FileExistsError:
            continue


def _chia_moc(cac_tu: list[str], bd: float, kt: float):
    """Chia một khoảng theo số ký tự, làm tròn khi ghi ASS để tránh lệch tích lũy."""
    tong = sum(map(len, cac_tu))
    da_chia = 0
    dau = bd
    for tu in cac_tu:
        da_chia += len(tu)
        cuoi = bd + (kt - bd) * da_chia / tong
        yield tu, dau, cuoi
        dau = cuoi


def _doc_tu_json(p: Path) -> list[tuple[str, float, float]]:
    try:
        data = json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        raise LoiNguoiDung(f"Không đọc được file mốc từng từ '{p.name}': {e}") from e
    if not isinstance(data, list):
        raise LoiNguoiDung(f"File '{p.name}' cần chứa danh sách từ với word, start, end.")

    ds = []
    for i, muc in enumerate(data, 1):
        try:
            chu = muc["word"]
            bd, kt = float(muc["start"]), float(muc["end"])
            if not (isinstance(chu, str) and chu.strip() and math.isfinite(kt) and 0 <= bd <= kt):
                raise ValueError
        except (KeyError, TypeError, ValueError, OverflowError) as e:
            raise LoiNguoiDung(f"Từ thứ {i} trong '{p.name}' cần có chữ và mốc đầu, cuối hợp lệ.") from e
        # Một mục Whisper đôi khi chứa nhiều tiếng viết cách nhau.
        cac_tu = unicodedata.normalize("NFC", chu).split()
        ds.extend(_chia_moc(cac_tu, bd, kt))
    return sorted(ds, key=lambda tu: tu[1])


def _gom_cau(words, toi_da_ky_tu: int) -> list[tuple[float, float, str]]:
    """Gom từng từ thành câu phụ đề ngắn, dễ đọc."""
    cues, cur, bd, kt = [], [], None, None
    for w in words:
        txt = unicodedata.normalize("NFC", w.word.strip())
        if not txt:
            continue
        nghi = bd is not None and kt is not None and w.start - kt > 0.7
        dai = len(" ".join(cur + [txt])) > toi_da_ky_tu
        if cur and (nghi or dai):
            cues.append((bd, kt, " ".join(cur)))
            cur, bd = [], None
        if bd is None:
            bd = w.start
        cur.append(txt)
        kt = w.end
        do_dai = len(" ".join(cur))
        if txt[-1] in ".?!…" or (txt[-1] in ",;:" and do_dai > toi_da_ky_tu * 0.5):
            cues.append((bd, kt, " ".join(cur)))
            cur, bd = [], None
    if cur:
        cues.append((bd, kt, " ".join(cur)))
    # gộp "từ mồ côi" (1 từ lẻ loi cuối câu) vào câu trước cho dễ đọc
    gon: list = []
    for a, b, t in cues:
        if gon and len(t.split()) == 1 and len(gon[-1][2]) + len(t) + 1 <= toi_da_ky_tu + 10 \
                and gon[-1][2][-1] not in ".?!…" and a - gon[-1][1] < 0.5:
            pa, _, pt = gon.pop()
            gon.append((pa, b, f"{pt} {t}"))
        else:
            gon.append((a, b, t))
    cues = gon
    # nối liền mạch: phụ đề hiện tới khi câu sau bắt đầu (nếu khoảng trống ngắn)
    out = []
    for i, (a, b, t) in enumerate(cues):
        if i + 1 < len(cues) and cues[i + 1][0] - b < 0.4:
            b = cues[i + 1][0]
        out.append((a, max(b, a + 0.4), t))
    return out


def _doc_am_thanh(p: Path):
    """Dùng ffmpeg đóng gói sẵn tách âm thanh 16kHz mono -> mảng số (không phụ thuộc thư viện PyAV)."""
    import subprocess

    import numpy as np

    from .common import ffmpeg_exe

    r = subprocess.run([ffmpeg_exe(), "-hide_banner", "-nostdin", "-loglevel", "error", "-i", str(p), "-vn",
                        "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise LoiNguoiDung(f"Không đọc được âm thanh trong '{p.name}'. File có tiếng không?")
    return np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768.0


def _trich_tu(segments) -> tuple[list, list[dict]]:
    """Trích danh sách từ có mốc thời gian từ segment.words của faster-whisper."""
    words, ds_tu = [], []
    for s in segments:
        for w in (s.words or []):
            chu = (w.word or "").strip()
            if not chu:
                continue
            words.append(w)
            ds_tu.append({
                "word": unicodedata.normalize("NFC", chu),
                "start": round(float(w.start), 3),
                "end": round(float(w.end), 3),
            })
    return words, ds_tu


def _nghe_kem_tu(p: Path, ngon_ngu: str | None, muc: str, toi_da_ky_tu: int):
    try:
        from faster_whisper import WhisperModel
    except Exception as e:
        raise LoiNguoiDung(f"Chưa cài xong bộ nhận giọng nói ({e}). Hãy chạy lại CAI-DAT.bat.")
    ten = MO_HINH.get(muc, muc)
    bao(f"⏳ Đang nạp mô hình nghe giọng nói '{ten}' (lần đầu phải tải về, có thể mất vài phút)...")
    model = WhisperModel(ten, device="cpu", compute_type="int8")
    bao("⏳ Đang nghe và chép lời (video 1 phút mất khoảng 20-60 giây)...")
    segments, info = model.transcribe(_doc_am_thanh(p), language=ngon_ngu, vad_filter=True, word_timestamps=True,
                                      beam_size=5)
    words, ds_tu = _trich_tu(segments)
    if not words:
        raise LoiNguoiDung("Không nghe thấy giọng nói nào trong file này.")
    return _gom_cau(words, toi_da_ky_tu), ds_tu, info.language


def nghe_thanh_chu(p: Path, ngon_ngu: str | None, muc: str, toi_da_ky_tu: int):
    cues, _, lang = _nghe_kem_tu(p, ngon_ngu, muc, toi_da_ky_tu)
    return cues, lang


def _mau_ass(rgb: tuple[int, int, int], alpha: int = 0) -> str:
    r, g, b = rgb
    return f"&H{alpha:02X}{b:02X}{g:02X}{r:02X}"


def _tag_mau_ass(rgb: tuple[int, int, int]) -> str:
    r, g, b = rgb
    return f"&H{b:02X}{g:02X}{r:02X}&"


def _ass_escape(s: str) -> str:
    # Tách dấu gạch chéo gốc khỏi các mã điều khiển ASS như \N, \h.
    return s.replace("\\", "\\\u2060").replace("{", r"\{").replace("}", r"\}").replace("\n", r"\N")


def _mau_tu_khoa(tu_khoa: str | None) -> re.Pattern | None:
    raw = unicodedata.normalize("NFC", tu_khoa or "")
    ds = {" ".join(cum.split()) for cum in raw.split(",") if cum.strip()}
    if not ds:
        return None
    cac_mau = []
    for cum in sorted(ds, key=len, reverse=True):
        phan = r"\s+".join(re.escape(tu) for tu in cum.split())
        dau = r"(?<!\w)" if re.match(r"\w", cum[0]) else ""
        cuoi = r"(?!\w)" if re.match(r"\w", cum[-1]) else ""
        cac_mau.append(dau + phan + cuoi)
    return re.compile("|".join(cac_mau), re.IGNORECASE)


def _to_mau_tu_khoa(text, cac_vung, tag_nhan):
    out = []
    pos = 0
    for a, b in cac_vung:
        out.append(_ass_escape(text[pos:a]))
        out.append(f"{{\\c{tag_nhan}}}{_ass_escape(text[a:b])}{{\\c}}")
        pos = b
    return "".join(out) + _ass_escape(text[pos:])


def _dong_karaoke(ca, cb, text, tu_cau, vung, tag_nhan):
    tokens = list(re.finditer(r"\S+", text))
    # Các câu đã sửa số từ cũng dùng phép chia theo độ dài của văn bản mới.
    if len(tu_cau) != len(tokens):
        tu_cau = _chia_moc([m[0] for m in tokens], ca, cb)

    goc_cs = round(ca * 100)
    cuoi_cs = round(cb * 100) - goc_cs
    out = []
    pos = cur_cs = 0
    for m, (_, a, b) in zip(tokens, tu_cau):
        out.append(_ass_escape(text[pos:m.start()]))
        bd = min(cuoi_cs, max(cur_cs, round(a * 100) - goc_cs))
        kt = min(cuoi_cs, max(bd, round(b * 100) - goc_cs))
        if bd > cur_cs:
            # Một âm tiết vô hình giữ khoảng nghỉ trước từ kế tiếp.
            out.append(f"{{\\k{bd - cur_cs}}}\u200b")
        # Giữ một thẻ thời gian cho cả từ kể cả khi màu đổi ở dấu câu.
        vung_trong_tu = ((max(a, m.start()) - m.start(), min(b, m.end()) - m.start())
                         for a, b in vung if a < m.end() and b > m.start())
        chu = _to_mau_tu_khoa(m[0], vung_trong_tu, tag_nhan)
        out.append(f"{{\\kf{kt - bd}}}{chu}")
        pos, cur_cs = m.end(), kt
    return "".join(out) + _ass_escape(text[pos:])


def _khoang_cach_mau(c1: tuple[int, int, int], c2: tuple[int, int, int]) -> int:
    return abs(c1[0] - c2[0]) + abs(c1[1] - c2[1]) + abs(c1[2] - c2[2])


def _le_phu_de(rong, cao, che_do, vi_tri, play_x, play_y, le_ngang_cu, le_doc_cu, vien, bong):
    if not dung_vung_an_toan(rong, cao, che_do):
        return le_ngang_cu, le_ngang_cu, le_doc_cu
    tren, duoi, _, _ = le_an_toan(rong, cao, che_do, 0)
    doc = {"tren": tren, "duoi": duoi, "giua": 0}[vi_tri]
    # Phụ đề giữ cùng bề rộng đọc được ở cả hai chế độ.
    # libass đặt lề theo dòng chữ, phần viền và bóng có thể vẽ ra ngoài.
    # Độ dày viền SRT phóng theo chiều cao cả khi tính lề ngang.
    ti_le_x = (cao / play_y) * (play_x / rong)
    trai = round(play_x * 0.08) + math.ceil(vien * ti_le_x)
    phai = round(play_x * 0.18) + math.ceil((vien + bong) * ti_le_x)
    dem_doc = {"tren": vien, "duoi": vien + bong, "giua": 0}[vi_tri]
    return trai, phai, round(doc * play_y / cao) + dem_doc


def tao_ass(cues: list[tuple[float, float, str]], rong: int, cao: int, kieu: str, vi_tri: str, co: str,
            tu_khoa: str | None = None, mau_nhan: str = "#FFD400", mau_nen: str = "#E53935",
            ds_tu: list[tuple[str, float, float]] | None = None, vung_an_toan: str = "chung") -> str:
    if kieu not in KIEU:
        raise LoiNguoiDung(f"Kiểu phụ đề '{kieu}' không hợp lệ. Chọn: {', '.join(KIEU)}.")
    rgb_nhan = mau_rgb(mau_nhan)
    rgb_nen = mau_rgb(mau_nen)
    mau_tk = _mau_tu_khoa(tu_khoa)

    doc = cao > rong
    canh_ngan = min(rong, cao)
    he_so_co = {"nho": 0.8, "vua": 1.0, "lon": 1.25}[co]
    size = max(22, int(round(canh_ngan * (0.075 if doc else 0.072) * he_so_co)))
    if kieu == "vang-dam":
        size = int(round(size * 1.08))
    ti_le_vien = size / 52.0

    align = {"duoi": 2, "giua": 5, "tren": 8}[vi_tri]
    if vi_tri == "duoi":
        # Video dọc: lề dưới 18% chiều cao (>= 15%) để tránh vùng nút và mô tả TikTok
        margin_v = int(round(cao * (0.18 if doc else 0.07)))
    elif vi_tri == "tren":
        margin_v = int(round(cao * (0.12 if doc else 0.08)))
    else:
        margin_v = 0
    margin_lr = max(24, int(round(rong * 0.06)))

    rgb_goc = (255, 255, 255)
    font_name = FONT_TEN
    bold = -1
    border_style = 1
    outline = max(2, int(round(5 * ti_le_vien)))
    shadow = 0
    sec_col = "&H00FFFFFF"
    out_col = "&H00000000"
    back_col = "&H80000000"

    if kieu == "tiktok":
        rgb_goc = (255, 229, 0)
        if mau_tk and _khoang_cach_mau(rgb_goc, rgb_nhan) < 80:
            rgb_goc = (255, 255, 255)
    elif kieu == "don-gian":
        outline = max(2, int(round(3.5 * ti_le_vien)))
        shadow = max(1, int(round(2 * ti_le_vien)))
    elif kieu == "hop-den":
        border_style = 3
        outline = max(6, int(round(10 * ti_le_vien)))
        alpha_hop = 0x18 if mau_tk else 0x68
        out_col = _mau_ass((0, 0, 0), alpha=alpha_hop)
        back_col = out_col
    elif kieu == "trang-den":
        rgb_goc = (0, 0, 0)
        out_col = "&H00FFFFFF"
    elif kieu == "vang-dam":
        font_name = f"{FONT_TEN} ExtraBold"
        bold = 0
        rgb_goc = (255, 208, 0)
        if mau_tk and _khoang_cach_mau(rgb_goc, rgb_nhan) < 80:
            rgb_goc = (255, 255, 255)
        outline = max(4, int(round(8.5 * ti_le_vien)))
        shadow = max(2, int(round(3 * ti_le_vien)))
        back_col = "&H60000000"
    elif kieu == "nen-mau":
        do_sang = 0.299 * rgb_nen[0] + 0.587 * rgb_nen[1] + 0.114 * rgb_nen[2]
        rgb_goc = (0, 0, 0) if do_sang > 185 else (255, 255, 255)
        border_style = 3
        outline = max(6, int(round(11 * ti_le_vien)))
        out_col = _mau_ass(rgb_nen, alpha=0)
        back_col = "&H00000000"
    else:  # karaoke
        if mau_tk:
            sec_col = "&H00808080"
        else:
            rgb_goc = rgb_nhan
            sec_col = "&H009E9E9E" if _khoang_cach_mau(rgb_nhan, (255, 255, 255)) < 60 else "&H00FFFFFF"
        outline = max(3, int(round(5.5 * ti_le_vien)))
        shadow = max(1, int(round(2 * ti_le_vien)))

    margin_l, margin_r, margin_v = _le_phu_de(
        rong, cao, vung_an_toan, vi_tri, rong, cao, margin_lr, margin_v, outline, shadow)
    pri_col = _mau_ass(rgb_goc)
    header = [
        "[Script Info]",
        "ScriptType: v4.00+",
        f"PlayResX: {rong}",
        f"PlayResY: {cao}",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Default,{font_name},{size},{pri_col},{sec_col},{out_col},{back_col},"
        f"{bold},0,0,0,100,100,0,0,{border_style},{outline},{shadow},{align},{margin_l},{margin_r},{margin_v},1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]

    ds_tu = ds_tu or []
    bat_dau = [a for _, a, _ in ds_tu]
    # Một từ thuộc câu bắt đầu gần nhất, kể cả khi hai câu SRT chồng nhau.
    dau_cau = sorted({a for a, _, _ in cues}) if ds_tu else []
    ke_tiep = dict(zip(dau_cau, dau_cau[1:]))
    tag_nhan = _tag_mau_ass(rgb_nhan)
    for ca, cb, txt in cues:
        vung = [m.span() for m in mau_tk.finditer(txt)] if mau_tk else []
        if kieu == "karaoke":
            i = bisect_left(bat_dau, ca)
            j = bisect_right(bat_dau, cb)
            if ca in ke_tiep:
                j = bisect_left(bat_dau, ke_tiep[ca], i, j)
            noi_dung = _dong_karaoke(ca, cb, txt, ds_tu[i:j], vung, tag_nhan)
        elif mau_tk:
            noi_dung = _to_mau_tu_khoa(txt, vung, tag_nhan)
        else:
            noi_dung = _ass_escape(txt)
        header.append(f"Dialogue: 0,{_tg_ass(ca)},{_tg_ass(cb)},Default,,0,0,0,,{noi_dung}")
    return "\n".join(header) + "\n"


def dot_phu_de(video: Path, srt: Path, kieu: str, vi_tri: str, co: str, in_hoa: bool,
               tu_khoa: str | None = None, mau_nhan: str = "#FFD400", mau_nen: str = "#E53935",
               vung_an_toan: str = "chung") -> Path:
    info = doc_thong_tin(video)
    if not info.co_hinh:
        raise LoiNguoiDung(f"File '{video.name}' không có hình ảnh để đốt phụ đề.")
    cues = _doc_srt(srt)
    if not cues:
        raise LoiNguoiDung(f"File phụ đề '{srt.name}' đang trống hoặc không có câu hợp lệ.")
    if in_hoa:
        cues = [(a, b, t.upper()) for a, b, t in cues]

    td = Path(tempfile.mkdtemp(prefix="studio_sub_"))
    try:
        if kieu in KIEU_CU and not tu_khoa:
            # FFmpeg chuyển SRT sang hệ tọa độ ASS 384 × 288.
            doc = info.cao > info.rong
            size = {"nho": 0.8, "vua": 1.0, "lon": 1.25}[co] * (15 if doc else 22)
            align = {"duoi": 2, "giua": 5, "tren": 8}[vi_tri]
            if dung_vung_an_toan(info.rong, info.cao, vung_an_toan):
                # force_style diễn giải Alignment theo SSA (khác bảng số của file ASS).
                align = {"duoi": 2, "giua": 10, "tren": 6}[vi_tri]
            margin = (70 if doc else 18) if vi_tri == "duoi" else (40 if vi_tri == "tren" else 0)
            kieu_chu, vien, bong = KIEU_CU[kieu]
            trai, phai, margin = _le_phu_de(info.rong, info.cao, vung_an_toan, vi_tri, 384, 288, 20, margin,
                                            vien, bong)
            style = (f"FontName={FONT_TEN},FontSize={size:.0f},{kieu_chu},Outline={vien},Shadow={bong},Alignment={align},"
                     f"MarginV={margin},MarginL={trai},MarginR={phai}")
            (td / "sub.srt").write_text(_noi_dung_srt(cues), encoding="utf-8")
            loc = f"subtitles=sub.srt:fontsdir=fonts:force_style='{style}'"
        else:
            tu_path = srt.with_suffix(".tu.json")
            ds_tu = _doc_tu_json(tu_path) if kieu == "karaoke" and tu_path.is_file() else []
            ass = tao_ass(cues, info.rong, info.cao, kieu, vi_tri, co, tu_khoa, mau_nhan, mau_nen, ds_tu,
                          vung_an_toan)
            (td / "sub.ass").write_text(ass, encoding="utf-8")
            loc = "subtitles=sub.ass:fontsdir=fonts"
        shutil.copytree(FONTS, td / "fonts", ignore=shutil.ignore_patterns("*.txt"))
        out = file_ra(video, "phu-de", ".mp4")
        maps = ["-map", "0:v"] + (["-map", "0:a"] if info.co_tieng else [])
        chay_ffmpeg(["-i", str(video.resolve()), "-vf", loc, *maps,
                     "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                     "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out.resolve())],
                    cwd=td, mo_ta="Đốt phụ đề vào video")
        return out
    finally:
        shutil.rmtree(td, ignore_errors=True)


def lenh_phu_de(a) -> None:
    p = tim_file(a.video, VIDEO_EXT | AM_THANH_EXT)
    info = doc_thong_tin(p)
    doc = info.cao > info.rong
    toi_da = a.toi_da_ky_tu or (26 if doc else 42)
    cues, ds_tu, lang = _nghe_kem_tu(p, None if a.ngon_ngu == "tu-dong" else a.ngon_ngu, a.mo_hinh, toi_da)
    srt, txt, tu_json = _luu_ban_chep(p, cues, ds_tu)
    bao(f"✅ Đã chép lời {len(cues)} câu, {len(ds_tu)} từ (ngôn ngữ: {lang}).")
    outs = [srt, txt]
    if a.dot_vao and info.co_hinh:
        outs.append(dot_phu_de(
            p, srt, a.kieu, a.vi_tri, a.co, a.in_hoa,
            tu_khoa=a.tu_khoa, mau_nhan=a.mau_nhan, mau_nen=a.mau_nen,
            vung_an_toan=getattr(a, "vung_an_toan", "chung"),
        ))
    outs.append(tu_json)
    ket_qua(outs, so_cau=len(cues), so_tu=len(ds_tu), ngon_ngu=lang)


def lenh_dot_phu_de(a) -> None:
    v = tim_file(a.video, VIDEO_EXT)
    s = tim_file(a.srt, {".srt"})
    ket_qua(dot_phu_de(
        v, s, a.kieu, a.vi_tri, a.co, a.in_hoa,
        tu_khoa=a.tu_khoa, mau_nhan=a.mau_nhan, mau_nen=a.mau_nen,
        vung_an_toan=getattr(a, "vung_an_toan", "chung"),
    ))
