---
name: phong-cach-edit
description: Áp dụng bộ 7 công thức dựng video ngắn chữ ký riêng của TTOMORROW STUDIO (đúc kết từ xu hướng TikTok/Reels 2025–2026) cùng bộ hiệu ứng studio (lọc màu, zoom nhấn, thanh tiến độ, chia đôi, đổi nhịp mượt, ghép theo nhịp nhạc, âm hiệu ứng, phụ đề karaoke/từ khóa, vùng an toàn) và phối hợp đúng công cụ khi cần. Dùng khi người dùng nói "edit theo trend TikTok", "edit kiểu viral", "phong cách edit nào hợp", "edit giống video đang hot", "làm theo phong cách riêng của shop", "edit cho cuốn", hoặc khi cần chọn nhịp dựng, kiểu chữ, phụ đề, màu sắc và cấu trúc cho video bán hàng, review, vlog, sự kiện.
---

# Phong cách edit TTOMORROW STUDIO

Bộ **7 công thức chữ ký riêng** của TTOMORROW STUDIO, chắt lọc từ 16 xu hướng dựng TikTok/Reels 2025–2026. Tài liệu tra cứu đi kèm:
- **Theo 9 ngành hàng:** `.claude/skills/phong-cach-edit/cong-thuc-nganh.md` (chi tiết hơn: `04-THU-VIEN-PROMPT/phong-cach-edit-nganh.md`).
- **Kho 75 hook, 30 CTA, 24 nhãn & lưu ý từ cấm:** `04-THU-VIEN-PROMPT/hook-chu-cta.md`.
- **Vùng an toàn 9:16 & 6 nguồn nhạc hợp pháp:** `04-THU-VIEN-PROMPT/vung-an-toan-va-nhac.md`.
- **Sổ tay 16 xu hướng:** `04-THU-VIEN-PROMPT/phong-cach-edit-tiktok.md`.

## Nguyên tắc bắt buộc (theo CLAUDE.md)

1. **Không sửa/xóa file gốc:** Mở dự án (`du-an moi`) để đưa file vào `Gốc/`; mọi lệnh xử lý đều thêm `--du-an "<dự án>"` để nối bước trong nháp.
2. **Đọc tư liệu và nhận diện trước:** Chạy `thong-tin` + `khung-hinh <file> --du-an "<dự án>" --kiem-tra` (xem `_TONG-HOP.jpg`), đọc `03-THUONG-HIEU/thuong-hieu.md` để lấy màu, logo, giọng văn shop.
3. **Font tiếng Việt:** Chữ trên video chỉ dùng font **Be Vietnam Pro** trong `assets/fonts/` (hoặc font riêng trong `03-THUONG-HIEU/`).
4. **Bản quyền nhạc:** Nhắc nhẹ khi người dùng đưa nhạc hit có bản quyền vào video bán hàng; ưu tiên nhạc sạch trong `assets/` hoặc nguồn hợp pháp theo `04-THU-VIEN-PROMPT/vung-an-toan-va-nhac.md` (Mixkit Free, Pixabay, TikTok CML khi đăng trực tiếp trên app). Hiệu ứng âm thanh từ `am-hieu-ung` / `tao-am` tự tổng hợp nên an toàn bản quyền 100%.
5. **Vùng an toàn & chống đè chữ (khung dọc 9:16):**
   - Các lệnh `chu`, `logo`, `anh-thanh-video`, `chia-doi`, `phu-de`, `dot-phu-de` mặc định bật `--vung-an-toan chung` (chừa lề trên 15%, dưới 35%, trái 8%, phải 18% — an toàn cho TikTok Shop có giỏ hàng, Reels, Shorts). Nếu chỉ đăng TikTok thường không giỏ hàng cần thoáng hơn → `--vung-an-toan tiktok`; muốn sát mép như cũ → `--vung-an-toan khong`.
   - **Quy tắc chống đè nhau:** `chu --vi-tri duoi` và phụ đề `dot-phu-de --vi-tri duoi` nằm cùng mép dưới vùng an toàn nên **sẽ đè lên nhau**. Video có phụ đề ở `duoi` → chữ hook, nhãn bước, giá và CTA **bắt buộc đặt `--vi-tri tren` hoặc `--vi-tri giua`**.
6. **Tự kiểm tra trước khi chốt:** Chạy `thong-tin` và `khung-hinh <file> --du-an "<dự án>" --so 6 --kiem-tra` → xem `_TONG-HOP.jpg` rồi mới `du-an chot`, `du-an ghi` và mở `Thành phẩm/`.

---

## Bộ công cụ hiệu ứng mới của `studio`

| Muốn làm gì | Lệnh `studio` (thêm `--du-an "<dự án>"`) |
|---|---|
| Chỉnh màu đồng bộ video / ảnh / cả thư mục ảnh | `loc-mau <file> --kieu tu-nhien --muc 0.5` *(7 kiểu: `tu-nhien`, `am-ap`, `trong-treo`, `phim-co`, `tuong-phan`, `den-trang`, `tuoi-sang`)* |
| Phóng to nhấn mạnh (punch-in) mượt tại các mốc | `zoom-nhan <v> --tai "1,7,14" --do 1.15 --giu 0.6 --vi-tri giua` |
| Thêm thanh tiến độ chạy từ trái sang phải | `thanh-tien-do <v> --vi-tri tren --mau "#FFD400" --day 8` |
| Chia đôi màn hình so sánh A vs B có nhãn | `chia-doi <va> <vb> --huong doc --ti-le 9:16 --nhan "TRƯỚC|SAU"` *(hoặc `--huong ngang`)* |
| Đổi tốc độ nhiều đoạn (nhanh–chậm mượt) trong 1 clip | `doi-nhip <v> --doan "0-2:1.5, 2-3.5:0.5, 3.5-6:1.5" --muot` |
| Dò nhịp nhạc (BPM + mốc phách `.json`) | `do-nhip <nhac.mp3>` |
| Ghép nhiều clip cắt tự động khớp phách nhạc | `ghep-theo-nhip <thu-muc> --nhac <nhac.mp3> --moi 2 --ti-le 9:16 --dai 20` |
| Chèn tiếng vút / pop / ding / tick / boom / tiền (an toàn bản quyền) | `am-hieu-ung <v> --tai "0:whoosh, 18:tien" --am-luong 0.5` hoặc `--theo-chuyen-canh` *(xuất lẻ: `tao-am pop`)* |
| Phụ đề karaoke sáng từng từ / tô màu từ khóa / nền thương hiệu | `dot-phu-de <v> <file.srt> --kieu karaoke --tu-khoa "ưu đãi, miễn phí" --mau-nhan "#FFD400"` *(còn có `vang-dam`, `nen-mau`; `phu-de` tự lưu `.tu.json`)* |

---

## Chọn công thức nhanh theo mục tiêu

| Mục tiêu / Loại video | Công thức gợi ý hàng đầu | Lựa chọn thay thế |
|---|---|---|
| **Bán hàng** (TikTok Shop, giới thiệu sản phẩm, ưu đãi) | **1. Chốt Đơn Đời Thường** | **2. Khoảnh Khắc Biến Đổi** (nếu có trước–sau rõ) |
| **Review sản phẩm** (mỹ phẩm, gia dụng, đồ ăn, mở hộp) | **3. Review Thật Lòng Có Minh Họa** | **2. Khoảnh Khắc Biến Đổi** (nếu so sánh A vs B) |
| **Vlog / Hậu trường shop** (một ngày ở shop, đóng đơn, giải đáp khách) | **5. Nhật Ký Quầy Kệ** | **3. Review Thật Lòng Có Minh Họa** |
| **Sự kiện** (khai trương, hội chợ, workshop, tiệc, hỏi nhanh khách) | **6. Bùng Nổ Sự Kiện** | **5. Nhật Ký Quầy Kệ** (nếu muốn nhẹ nhàng) |
| **Người nói trước camera** (tư vấn, chia sẻ mẹo, hướng dẫn, cắt livestream) | **4. Chuyên Gia Gọn Nhịp** | **3. Review Thật Lòng Có Minh Họa** |
| **Chỉ có ảnh sản phẩm / Khuyến mãi chữ chạy** | **7. Album Kể Chuyện & Đồ Họa Nổi Bật** | **2. Khoảnh Khắc Biến Đổi** (ảnh trước–sau) |

*(Nếu biết rõ ngành của shop → xem thêm biến tấu và chốt an toàn trong `cong-thuc-nganh.md`.)*

## Cách hỏi người dùng (khớp skill `hoi-y-tuong`)

Sau khi xem tư liệu (`thong-tin` + `_TONG-HOP.jpg`), **không dùng thuật ngữ** (không nói "UGC", "B-roll", "LUFS", "punch-in", "speed ramp", "BPM"). Đưa **2–3 công thức hợp nhất** thành lựa chọn bấm được, **đặt gợi ý lên đầu**, giải thích bằng 1 câu đời thường:

> Ví dụ với video quay sản phẩm có người nói:
> - **Chốt Đơn Đời Thường (gợi ý):** Dựng gọn 25–30 giây, phóng nhẹ nhấn 3 giây đầu kèm dòng tiêu đề lớn, phụ đề chữ đậm nổi từ khóa, thêm tiếng bật vui mắt lúc hiện giá.
> - **Review Thật Lòng Có Minh Họa:** Giữ cảm giác trò chuyện thật, chỉnh màu nhẹ giữ đúng màu sản phẩm, chèn cảnh cận lúc bạn đang giải thích.
> - **Khoảnh Khắc Biến Đổi:** Đưa cảnh kết quả lên ngay 2 giây đầu hoặc chia đôi màn hình so sánh Trước – Sau trực diện.
> - **Bạn quyết giúp mình:** Mình tự chọn kiểu hợp nhất và dựng luôn bản đầu cho bạn xem.

Chốt bản yêu cầu → lưu bằng `uv run python -m studio du-an ghi "<dự án>" "<bản yêu cầu>"` → làm theo công thức.

---

## 7 Công thức chữ ký TTOMORROW

*(Mọi lệnh đều chạy với tiền tố `uv run python -m studio`, kèm `--du-an "<dự án>"` và truyền `KET QUA` bước trước sang bước sau. Chọn câu hook/CTA/nhãn từ `04-THU-VIEN-PROMPT/hook-chu-cta.md`.)*

### 1. Chốt Đơn Đời Thường
*Cảm hứng: Chân thực đời thường & Nỗi đau → Giải pháp.*
- **Dùng khi:** Bán hàng TikTok Shop/Reels, sản phẩm giải quyết vấn đề rõ, video quay điện thoại thật.
- **Cấu trúc (20–35s):** `0–3s` Cảnh vấn đề/dùng thật + zoom nhẹ + chữ hook → `3–20s` Cắt gọn 1,5–2,5s/cảnh nêu công dụng → `20–30s` Thành quả + giá/ưu đãi + 1 CTA duy nhất + tiếng "ka-ching".
- **Các bước bằng `studio`:**
  1. Cắt bỏ đoạn chào dài, ghép dọc: `cat <v> --tu 0:02 --den 0:10 --du-an "<dự án>"` → `ghep <d1> <d2> <d3> --ti-le 9:16 --kieu cat --du-an "<dự án>"` *(dùng `--kieu nen-mo` nếu clip ngang sợ mất sản phẩm)*.
  2. Chỉnh màu tự nhiên + phóng nhấn ở giây mở đầu và điểm chốt:
     - `loc-mau <v_ghep> --kieu tu-nhien --muc 0.5 --du-an "<dự án>"`
     - `zoom-nhan <v_mau> --tai "0.4,12" --do 1.15 --giu 0.6 --vi-tri giua --du-an "<dự án>"`
  3. Chuẩn âm & phụ đề nổi bật (sửa chính tả `.srt` trước khi đốt):
     - `chuan-am <v_zoom> --du-an "<dự án>"` → `phu-de <v_am> --du-an "<dự án>"`
     - `dot-phu-de <v_am> <file.srt> --kieu vang-dam --vi-tri duoi --co lon --tu-khoa "<từ khóa công dụng>" --du-an "<dự án>"` *(hoặc `--kieu nen-mau --mau-nen "<màu shop>"`)*.
  4. Chèn chữ Hook 0–3s và Giá/CTA cuối ở vùng trên (tránh đè phụ đề dưới):
     - `chu <v_sub> --noi-dung "<Hook ≤8 chữ>" --tu 0 --den 3 --vi-tri tren --co lon --mau trang --mau-nen "#E53935" --do-mo-nen 0.85 --du-an "<dự án>"`
     - `chu <v_hook> --noi-dung "<Giá / CTA>" --tu 24 --den 30 --vi-tri tren --co vua --mau vang --mau-nen "#111111" --do-mo-nen 0.85 --du-an "<dự án>"`
  5. Thêm âm hiệu ứng + nhạc sạch + logo:
     - `am-hieu-ung <v_chu> --tai "0:pop, 24:tien" --am-luong 0.45 --du-an "<dự án>"`
     - `nhac <v_sfx> <nhac.mp3> --am-luong 0.2 --du-an "<dự án>"`
     - `logo <v_nhac> <logo.png> --vi-tri tren-phai --ti-le 0.14 --do-mo 0.85 --du-an "<dự án>"`
- **Skill hỗ trợ:** Cần bảng giá động/chữ chạy mạnh 3 giây đầu → **`video-dong-html`** rồi ghép bằng `ghep`.
- **Kiểm tra:** Hook/CTA ở vùng an toàn không đè mặt hay phụ đề; màu sản phẩm trung thực; nhạc sạch bản quyền.

### 2. Khoảnh Khắc Biến Đổi
*Cảm hứng: Biến hình Trước/Sau & So sánh đối đầu A vs B.*
- **Dùng khi:** Phối đồ, dọn dẹp/tân trang, phục hồi đồ, so sánh mẫu A vs mẫu B *(tránh dùng Trước–Sau phóng đại cho da mụn/giảm cân)*.
- **Cấu trúc (15–25s):** `0–2s` Cảnh kết quả đẹp nhất (hoặc chia đôi ngay từ đầu) → `2–7s` Cảnh "Trước"/Mẫu A → `7–20s` Thao tác đổi nhanh → Cảnh "Sau"/Mẫu B + tiếng nhấn + CTA.
- **Các bước bằng `studio` (chọn 1 trong 2 kiểu):**
  - **Kiểu A — Chia đôi màn hình trực diện (A vs B song song):**
    1. `chia-doi <truoc> <sau> --huong doc --ti-le 9:16 --nhan "TRƯỚC|SAU" --tieng a --du-an "<dự án>"` *(dùng `--huong ngang` nếu so sánh 2 dáng đứng song song)*.
    2. `chu <v_chia> --noi-dung "<Hook so sánh>" --tu 0 --den 3 --vi-tri giua --co vua --mau vang --mau-nen "#111111" --do-mo-nen 0.85 --du-an "<dự án>"`
  - **Kiểu B — Kết quả trước rồi cắt nối luân phiên:**
    1. Cắt cảnh Kết quả (2s), Trước, Quá trình (tua nhanh `doi-nhip <qua_trinh> --doan "0-3:2" --muot --du-an "<dự án>"` hoặc `toc-do --he-so 1.5`), Sau → `ghep <ket_qua> <truoc> <qua_trinh> <sau> --ti-le 9:16 --kieu cat --du-an "<dự án>"`.
    2. Gắn nhãn cùng 1 vị trí: `chu <v> --noi-dung "TRƯỚC" --tu 2 --den 7 --vi-tri tren-trai --co vua --mau trang --mau-nen "#222222" --do-mo-nen 0.8 --du-an "<dự án>"` rồi nhãn `"SAU"` ở `tren-trai` màu vàng.
  - **Hoàn thiện chung:** Thêm tiếng nhấn lúc biến đổi (`am-hieu-ung <v> --tai "0:whoosh, 7:boom" --am-luong 0.45 --du-an "<dự án>"`), phụ đề `hop-den` nếu có thoại (`chuan-am` + `phu-de` + `dot-phu-de`), và nhạc (`nhac <v> <nhac.mp3> --am-luong 0.35 --bo-tieng-goc --du-an "<dự án>"` nếu không thoại).
- **Skill hỗ trợ:** Cần hiệu ứng trượt vạch kéo Trước–Sau động → **`video-dong-html`**; ảnh Trước–Sau tĩnh → `ghep-anh --kieu truoc-sau`.
- **Kiểm tra:** Nhãn `TRƯỚC`/`SAU` nằm gọn trong vùng an toàn; góc quay 2 bên cân xứng, không đổi ánh sáng quá lố.

### 3. Review Thật Lòng Có Minh Họa
*Cảm hứng: Review trung thực & Mở hộp cận cảnh / ASMR.*
- **Dùng khi:** Review mỹ phẩm, đồ ăn, phụ kiện, công nghệ, mở hộp cần độ tin cậy cao.
- **Cấu trúc (25–45s):** `0–3s` Mở thẳng trải nghiệm thật hoặc tay bóc hộp cận cảnh → `3–30s` Giọng kể liên mạch, cứ 3–4s chèn cảnh cận đè hình (giữ nguyên tiếng nói) → `30–40s` Chốt hợp với ai + CTA nhẹ.
- **Các bước bằng `studio`:**
  1. Đưa về khung dọc, chỉnh màu nhẹ giữ nguyên màu thật của sản phẩm/da, chuẩn âm:
     - `khung <v_chinh> --ti-le 9:16 --kieu cat --du-an "<dự án>"`
     - `loc-mau <v_doc> --kieu tu-nhien --muc 0.4 --du-an "<dự án>"` → `chuan-am <v_mau> --du-an "<dự án>"`
  2. Chèn cảnh cận/mở hộp đè hình giữ tiếng nói (nếu 1 cảnh cận cần lúc nhanh lúc chậm khoe kết cấu → chạy `doi-nhip <canh> --doan "0-1:1.2, 1-3:0.6" --muot --du-an "<dự án>"` trước):
     - `chen-canh <v_am> <canh_can_1> --tu 4 --den 8 --kieu cat --du-an "<dự án>"`
     - `chen-canh <v_truoc> <canh_can_2> --tu 14 --den 18 --kieu cat --du-an "<dự án>"`
     *(Bản Mở hộp ASMR không lời: giữ tiếng gốc bằng `chuan-am`, bỏ SFX, bỏ nhạc hoặc `--am-luong 0.08`.)*
  3. Phụ đề sạch, nhấn từ khóa công dụng/lưu ý: `phu-de <v> --du-an "<dự án>"` → sửa `.srt` → `dot-phu-de <v> <file.srt> --kieu hop-den --vi-tri duoi --co vua --tu-khoa "<từ khóa>" --du-an "<dự án>"`.
  4. Chữ tiêu đề 0–3s ở `--vi-tri tren` + nhạc nhẹ (`nhac <v> <nhac.mp3> --am-luong 0.15 --du-an "<dự án>"`).
- **Skill hỗ trợ:** Thiếu cảnh minh họa thật → **`broll-cat-dan`** tạo cảnh cắt dán giấy rồi chèn bằng `chen-canh`.
- **Kiểm tra:** Giọng nói sạch rõ hơn nhạc; cảnh chèn đúng lúc nhắc sản phẩm; màu không lệch so với đồ thật.

### 4. Chuyên Gia Gọn Nhịp
*Cảm hứng: Người nói nhịp nhanh + B-Roll & Hướng dẫn từng bước.*
- **Dùng khi:** Tư vấn, chia sẻ mẹo 3 bước, giải đáp chuyên môn, cắt clip từ livestream/video dài.
- **Cấu trúc (30–60s):** `0–3s` Nêu thẳng kết quả/câu hỏi + tiêu đề lớn → `3–50s` Trình bày Bước 1–2–3, cắt sạch khoảng lặng, cứ 5–8s zoom nhẹ hoặc chèn minh họa → `50–60s` Tóm tắt 1 câu + kêu gọi Lưu/Bình luận.
- **Các bước bằng `studio` + `openmontage`:**
  1. Nếu nhiều khoảng lặng hoặc quay ngang cần bám mặt → chạy **`openmontage`** trước (`silence_cutter`, `auto_reframe`, `audio_enhance`). Video đã gọn → `cat` + `khung <v> --ti-le 9:16 --kieu cat --du-an "<dự án>"`.
  2. Chèn minh họa từng bước (`chen-canh`) và zoom nhẹ tại các câu đinh tránh nhàm mắt:
     - `zoom-nhan <v> --tai "2,12,24" --do 1.12 --giu 0.6 --vi-tri tren --du-an "<dự án>"`
  3. Gắn nhãn bước ở vùng trên (tránh đè phụ đề dưới) + thêm thanh tiến độ giữ người xem đi hết các bước:
     - `chu <v> --noi-dung "BƯỚC 1: ..." --tu 4 --den 15 --vi-tri tren --co vua --mau vang --mau-nen "#111111" --do-mo-nen 0.85 --du-an "<dự án>"`
     - `thanh-tien-do <v_chu> --vi-tri tren --mau "#FFD400" --day 6 --du-an "<dự án>"`
  4. Chuẩn âm, nghe lời (tự tạo `.srt` + `.tu.json`), sửa chính tả `.srt`, đốt phụ đề karaoke nhấn từ khóa:
     - `chuan-am <v_bar> --du-an "<dự án>"` → `phu-de <v_am> --du-an "<dự án>"`
     - `dot-phu-de <v_am> <file.srt> --kieu karaoke --vi-tri duoi --co lon --tu-khoa "<từ khóa>" --mau-nhan "#FFD400" --du-an "<dự án>"`
  5. Thêm tiếng `ding` nhẹ khi sang bước mới + nhạc nền rất nhỏ:
     - `am-hieu-ung <v_sub> --tai "4:ding, 16:ding" --am-luong 0.35 --du-an "<dự án>"`
     - `nhac <v_sfx> <nhac.mp3> --am-luong 0.12 --du-an "<dự án>"`
- **Skill hỗ trợ:** Cắt khoảng lặng tự động & bám mặt → **`openmontage`**; sơ đồ/biểu đồ chạy số → **`video-giai-thich`**.
- **Kiểm tra:** Mặt người nói giữa khung; nhãn Bước ở `tren` không đè phụ đề `karaoke` ở `duoi`; thanh tiến độ gọn gàng.

### 5. Nhật Ký Quầy Kệ
*Cảm hứng: Nhật ký ngắn trong ngày & Hậu trường thật / Theo bình luận.*
- **Dùng khi:** Vlog một ngày ở shop/quán/xưởng, đóng gói đơn hàng, pha chế/làm bánh, trả lời bình luận khách.
- **Cấu trúc (20–45s):** `0–3s` 2 cảnh đẹp nhất hoặc hộp chữ câu hỏi của khách → `3–35s` Trình tự thật (1,5–2,5s/cảnh), đổi nhịp nhanh đoạn lặp lại → `35–45s` Thành phẩm + câu hỏi mở mời bình luận.
- **Các bước bằng `studio`:**
  1. Cắt cảnh đắt (`cat`); đoạn gói hàng/thao tác dài dùng `doi-nhip <v> --doan "0-1:1, 1-5:2.2, 5-7:0.8" --muot --du-an "<dự án>"` (hoặc `toc-do --he-so 2`).
  2. Ghép dọc + chỉnh màu ấm áp đồng bộ toàn vlog:
     - `ghep <c1> <c2> <c3> --ti-le 9:16 --kieu cat --du-an "<dự án>"`
     - `loc-mau <v_ghep> --kieu am-ap --muc 0.6 --du-an "<dự án>"` *(hoặc `--kieu phim-co --muc 0.5` cho chất hoài niệm)*.
  3. Chèn mốc giờ / câu hỏi khách ở đầu + thanh tiến độ nhẹ trên cùng:
     - `chu <v_mau> --noi-dung "8:00 Sáng — Chuẩn bị đơn cho khách" --tu 0 --den 3.5 --vi-tri tren --co vua --mau trang --mau-nen "#000000" --do-mo-nen 0.65 --du-an "<dự án>"`
     - `thanh-tien-do <v_chu> --vi-tri tren --mau "#FFD400" --day 6 --du-an "<dự án>"`
  4. Nếu có lời kể: `chuan-am` → `phu-de` → sửa `.srt` → `dot-phu-de <v> <file.srt> --kieu don-gian --vi-tri duoi --co vua --du-an "<dự án>"`.
  5. Nhạc lofi sạch (`nhac <v> <nhac.mp3> --am-luong 0.25 --du-an "<dự án>"`, thêm `--bo-tieng-goc` nếu nền ồn); có thể đệm 1 tiếng `pop` lúc hiện câu hỏi khách (`am-hieu-ung <v> --tai "0:pop" --am-luong 0.35 --du-an "<dự án>"`).
- **Kiểm tra:** Soi kỹ `_TONG-HOP.jpg` **không để lộ SĐT, địa chỉ, thông tin đơn hàng của khách**; tông màu đều giữa các cảnh.

### 6. Bùng Nổ Sự Kiện
*Cảm hứng: Tóm tắt sự kiện bắt nhịp nhạc & Phỏng vấn nhanh.*
- **Dùng khi:** Khai trương, workshop, hội chợ, tiệc công ty, ra mắt sản phẩm, hỏi nhanh cảm nhận khách.
- **Cấu trúc (15–30s):** `0–2s` Khoảnh khắc bùng nổ nhất (hoặc câu khen bất ngờ) + tên sự kiện → `2–22s` Cắt nhanh khớp phách nhạc, xen 1–2 đoạn chậm mượt ở nụ cười/vỗ tay → `22–30s` Toàn cảnh + logo + lời hẹn.
- **Các bước bằng `studio`:**
  1. Nếu có 1–2 clip khoảnh khắc cảm xúc cần nhanh–chậm–nhanh trong cùng clip: `doi-nhip <clip> --doan "0-1.5:1.8, 1.5-3:0.5, 3-4.5:1.8" --muot --bo-tieng --du-an "<dự án>"`.
  2. Ghép tự động toàn bộ clip cắt sát phách nhạc (có thể chạy `do-nhip <nhac.mp3> --du-an "<dự án>"` trước để xem BPM và mốc phách):
     - `ghep-theo-nhip <c1> <c2> <c3> --nhac <nhac_soi_dong.mp3> --moi 2 --ti-le 9:16 --kieu cat --dai 22 --am-luong 0.7 --du-an "<dự án>"` *(dùng `--moi 1` cho đoạn cao trào nhanh, `--bat-dau-giay` để bỏ dạo đầu nhạc)*.
  3. Chỉnh màu rực rỡ nổi khối + thêm tiếng vút tự động ở mỗi điểm chuyển cảnh:
     - `loc-mau <v_nhip> --kieu tuoi-sang --muc 0.5 --du-an "<dự án>"` *(hoặc `--kieu tuong-phan`)*
     - `am-hieu-ung <v_mau> --theo-chuyen-canh --am-chuyen-canh vut --am-luong 0.45 --du-an "<dự án>"`
  4. Chèn tên sự kiện đầu video, lời hẹn cuối video + logo:
     - `chu <v_sfx> --noi-dung "<Tên sự kiện>" --tu 0 --den 2.5 --vi-tri giua --co lon --mau trang --mau-nen "#000000" --do-mo-nen 0.7 --du-an "<dự án>"`
     - `chu <v_ten> --noi-dung "Hẹn gặp bạn lần tới!" --tu 18 --den 22 --vi-tri giua --co vua --mau vang --mau-nen "#111111" --do-mo-nen 0.8 --du-an "<dự án>"`
     - `logo <v_cuoi> <logo.png> --vi-tri tren-phai --ti-le 0.15 --du-an "<dự án>"`
  *(Nếu là phỏng vấn nhanh ngoài phố có thoại: lọc ồn/bỏ khoảng lặng bằng **`openmontage`** → `chuan-am` → `phu-de` → `dot-phu-de --kieu tiktok` → `nhac --am-luong 0.15`.)*
- **Skill hỗ trợ:** Phỏng vấn ngoài trời ồn/cắt khoảng lặng → **`openmontage`**; chữ intro chuyển động mạnh → **`video-dong-html`**.
- **Kiểm tra:** 2 giây đầu bùng nổ; nhịp cắt khớp phách không chóng mặt; đã xin phép khách nếu quay cận phỏng vấn.

### 7. Album Kể Chuyện & Đồ Họa Nổi Bật
*Cảm hứng: Trình chiếu bộ ảnh kể chuyện & Cắt dán giấy / Chữ chuyển động.*
- **Dùng khi:** Shop chỉ có 5–7 ảnh sản phẩm/lookbook/menu/phản hồi khách đẹp, hoặc cần video khuyến mãi chữ chạy 10–20 giây.
- **Cấu trúc (12–22s, 5–7 ảnh):** Ảnh 1 (Hook) → Ảnh 2–5 (5–8 chữ/ảnh nêu điểm đắt) → Ảnh cuối (Ưu đãi + CTA + logo).
- **Các bước bằng `studio`:**
  1. Đồng bộ tông màu cho cả thư mục ảnh trước khi dựng (tùy chọn, giúp bộ ảnh liền mạch):
     - `loc-mau <thu-muc-anh> --kieu tu-nhien --muc 0.5 --du-an "<dự án>"`
  2. Dựng video trực tiếp từ 5–7 ảnh (mặc định `--vung-an-toan chung` giữ chữ an toàn trên khung dọc):
     - `anh-thanh-video <a1> <a2> <a3> <a4> <a5> --ti-le 9:16 --giay-moi-anh 2.2 --kieu nen-mo --hieu-ung zoom --chuyen-canh slideleft --chu "Câu 1|Câu 2|Câu 3|Câu 4|Nhắn tin đặt ngay" --vi-tri duoi --co lon --mau trang --mau-nen "#111111" --do-mo-nen 0.8 --nhac <nhac.mp3> --am-luong 0.45 --du-an "<dự án>"` *(dùng `--kieu cat` nếu toàn bộ là ảnh dọc)*.
  3. Điểm thêm tiếng chuyển nhẹ + logo shop (nếu cần):
     - `am-hieu-ung <v_anh> --theo-chuyen-canh --am-chuyen-canh pop --am-luong 0.35 --du-an "<dự án>"`
     - `logo <v_sfx> <logo.png> --vi-tri tren-phai --ti-le 0.15 --du-an "<dự án>"`
- **Skill hỗ trợ:** Chữ chạy nảy theo nhịp, đếm số giảm giá, đồ họa 3D → **`video-dong-html`**; nền cắt dán giấy tạp chí → **`broll-cat-dan`**.
- **Kiểm tra:** Mỗi ảnh ≤ 10 chữ kịp đọc trong 2 giây; không mất đầu/sản phẩm khi cắt khung; chữ nằm gọn trong vùng an toàn.

---

## Hoàn tất & Chốt bản

Sau khi tự kiểm tra bằng `thong-tin` và `khung-hinh <file_cuoi> --du-an "<dự án>" --so 6 --kiem-tra`:
1. Chốt bản vào `Thành phẩm/`: `uv run python -m studio du-an chot "<dự án>" <file_nhap_cuoi> --ten "<Tên công thức - TikTok>"` (thêm `--kem-phu-de` nếu có `.srt`).
2. Ghi nhật ký để lần sau làm lại đồng bộ: `uv run python -m studio du-an ghi "<dự án>" "Áp dụng công thức <tên>: ..."`.
3. Mở thư mục `Thành phẩm/` và gợi ý chỉnh bản 2 bằng lựa chọn bấm được (đổi tông màu, chỉnh kiểu phụ đề karaoke/từ khóa, đổi nhịp nhanh hơn, thêm/bớt âm hiệu ứng).
