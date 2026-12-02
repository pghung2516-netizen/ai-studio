# Công thức edit theo 9 ngành hàng (bản tác nghiệp cho trợ lý)

> Dùng kèm `.claude/skills/phong-cach-edit/SKILL.md` (7 công thức chữ ký 1–7). Tra cứu chi tiết hook, lỗi hay gặp và nguồn tham khảo tại `04-THU-VIEN-PROMPT/phong-cach-edit-nganh.md`. Kho hook/CTA/nhãn: `04-THU-VIEN-PROMPT/hook-chu-cta.md`. Vùng an toàn & nhạc hợp pháp: `04-THU-VIEN-PROMPT/vung-an-toan-va-nhac.md`.
>
> **Quy tắc trợ lý:** Không đọc tên thuật ngữ với người dùng; đọc `03-THUONG-HIEU/thuong-hieu.md` trước khi chọn màu chữ; mọi lệnh `studio` đều thêm `--du-an "<dự án>"`; khung dọc mặc định bật `--vung-an-toan chung` (nếu có phụ đề `--vi-tri duoi` thì chữ hook/CTA/nhãn đặt `--vi-tri tren` hoặc `giua` để không đè nhau); kiểm tra kỹ `_TONG-HOP.jpg` bằng `khung-hinh <file> --so 6 --kiem-tra` trước khi chốt bản.

---

## Bảng chọn công thức chữ ký theo ngành hàng

| Ngành hàng | Công thức ưu tiên (SKILL.md) | Thay thế khi hợp tư liệu | Màu gợi ý (`loc-mau`) | Thời lượng | Nhạc & âm lượng |
|---|---|---|---|---|---|
| **1. Thời trang** | **2. Khoảnh Khắc Biến Đổi** | **1. Chốt Đơn** / **7. Album** (bộ ảnh) | `tu-nhien` (`0.4`) | 15–30s | Sôi động nhẹ: `0.45` (không thoại) / `0.15` (có thoại) |
| **2. Mỹ phẩm / Skincare** | **3. Review Thật Lòng** | **1. Chốt Đơn** *(tránh Trước–Sau phóng đại)* | `tu-nhien` (`0.35`, nhẹ tay) | 20–40s | Nhẹ hiện đại: `0.12–0.18` (giữ rõ giọng nói) |
| **3. Đồ ăn – Quán ăn – Đồ uống** | **3. Review Thật Lòng** (ASMR) | **5. Nhật Ký Quầy Kệ** / **6. Sự Kiện** (khai trương) | `am-ap` (`0.6`) | 15–30s | Giữ tiếng giòn/rót + nhạc nhẹ `0.10–0.20` (hoặc `0.45` nếu không thoại) |
| **4. Gia dụng – Nhà cửa** | **1. Chốt Đơn Đời Thường** | **2. Khoảnh Khắc Biến Đổi** (`chia-doi`) | `tu-nhien` / `tuoi-sang` (`0.5`) | 20–35s | Năng động nhẹ: `0.15–0.22` |
| **5. Mẹ & Bé** | **3. Review Thật Lòng** | **4. Chuyên Gia Gọn Nhịp** (mẹo nuôi con) | `trong-treo` / `tu-nhien` (`0.4`) | 25–45s | Acoustic/lofi êm dịu: `0.10–0.15` |
| **6. Spa – Salon – Làm đẹp** | **5. Nhật Ký Quầy Kệ** (êm) | **2. Biến Đổi** *(chỉ tóc/móng)* | `trong-treo` / `am-ap` (`0.5`) | 18–35s | Spa/lofi thư giãn `0.25–0.30`; tóc/móng `0.40` (không thoại) |
| **7. Điện thoại – Phụ kiện CN** | **1. Chốt Đơn Đời Thường** | **3. Review** / **2. Biến Đổi** (`chia-doi` A–B) | `tuong-phan` (`0.5`) | 15–30s | Nhịp hiện đại nhẹ `0.12–0.18` (ASMR: `0.08` hoặc bỏ) |
| **8. Khóa học – Tư vấn** | **4. Chuyên Gia Gọn Nhịp** | **3. Review Thật Lòng** (ca thực tế) | `tu-nhien` (`0.4`) | 30–60s | Rất nhẹ `0.08–0.12` (hoặc không nhạc) |
| **9. Đồ handmade – Quà tặng** | **5. Nhật Ký Quầy Kệ** (gói đơn) | **3. Review** (ASMR) / **7. Album** (gợi ý quà) | `am-ap` / `phim-co` (`0.5`) | 15–30s | Lofi ấm `0.18–0.25` (ASMR: `0.08–0.12`) |

*(Sự kiện, khai trương, workshop của mọi ngành → dùng **Công thức 6** với `ghep-theo-nhip` + `doi-nhip --muot` + `am-hieu-ung --theo-chuyen-canh`.)*

---

## Biến tấu từng ngành & lệnh `studio` mẫu

*(Tiền tố mọi lệnh: `uv run python -m studio` kèm `--du-an "<dự án>"`. Chỉ dùng lệnh và tùy chọn có thật trong `studio`.)*

### 1. Thời trang
- **Cảnh nên có:** 0–2s dáng mặc đẹp nhất (toàn thân 360°) → cảnh cận kéo thử chất vải/đường may → 1–2 cách phối (hoặc chia đôi so sánh 2 cách phối/2 màu).
- **Chữ hook mẫu & vị trí:** `"1m55 mặc quần ống rộng sao cho chân dài?"` ở `--vi-tri tren` (0–3s), kèm cỡ/cân nặng mẫu ở `--vi-tri tren-trai` (3–10s) để không che dáng đồ.
- **Lệnh tiêu biểu:**
  - Clip quay: `ghep <c1> <c2> <c3> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu tu-nhien --muc 0.4` → `zoom-nhan <v> --tai "2.5" --do 1.15 --vi-tri giua` (nhấn chất vải) → `chu <v> --noi-dung "58kg mặc size M — soi kỹ form" --tu 0 --den 3 --vi-tri tren --co lon --mau trang --mau-nen "#111111" --do-mo-nen 0.8` → `am-hieu-ung <v> --tai "0:whoosh" --am-luong 0.4` → `nhac <v> <nhac.mp3> --am-luong 0.45 --bo-tieng-goc`.
  - So sánh 2 cách phối/2 dáng: `chia-doi <cach_1> <cach_2> --huong ngang --ti-le 9:16 --nhan "ĐI LÀM|ĐI CHƠI"`.
  - Bộ 5–7 ảnh lookbook: `loc-mau <thu-muc-anh> --kieu tu-nhien --muc 0.4` → `anh-thanh-video <a1> <a2> <a3> <a4> <a5> --ti-le 9:16 --giay-moi-anh 2.2 --kieu cat --hieu-ung zoom --chuyen-canh slideleft --chu "1 áo 3 cách phối|Đi làm gọn gàng|Đi chơi năng động|Vải đứng form|Nhắn shop tư vấn size" --vi-tri duoi --co lon --mau trang --mau-nen "#111111" --do-mo-nen 0.8 --nhac <nhac.mp3> --am-luong 0.45`.
- **Chốt an toàn:** Kiểm tra không lệch màu vải (tránh tăng `--muc` màu quá mạnh), không lộ/che dán logo hãng khác.

### 2. Mỹ phẩm / Skincare
- **Cảnh nên có:** 0–3s cận tay tán chất kem dưới ánh sáng tự nhiên → cảnh người nói tư vấn loại da + chèn cận kết cấu bằng `chen-canh`.
- **Chữ hook mẫu & vị trí:** `"Da dầu vùng chữ T thử chất gel mỏng này"` ở `--vi-tri tren` (0–3s); phụ đề `--kieu hop-den --vi-tri duoi --co vua --tu-khoa "<từ khóa>"`.
- **Lệnh tiêu biểu:**
  - `khung <v_chinh> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu tu-nhien --muc 0.35` *(giữ nhẹ, tuyệt đối không làm đẹp da quá đà hay bóp méo tông da thật)* → `chuan-am <v>` → `chen-canh <v> <canh_chat_kem> --tu 4 --den 8 --kieu cat` → `phu-de <v>` → sửa `.srt` (xóa từ cấm nếu có) → `dot-phu-de <v> <file.srt> --kieu hop-den --vi-tri duoi --co vua --tu-khoa "da dầu, thấm nhanh"` → `chu <v> --noi-dung "Chất gel thấm nhanh cho da dầu" --tu 0 --den 3 --vi-tri tren --co lon --mau trang --mau-nen "#111111" --do-mo-nen 0.8` → `nhac <v> <nhac.mp3> --am-luong 0.15`.
- **Chốt an toàn:** Không dùng filter cà da, không chỉnh màu quá đà gây sai màu son/nền, không dùng Trước–Sau da mụn nặng; rà sạch `.srt` và chữ hook loại bỏ `"đặc trị"`, `"chữa khỏi"`, `"100%"`, `"trắng cấp tốc"`, `"tan mỡ"`.

### 3. Đồ ăn – Quán ăn – Đồ uống (F&B)
- **Cảnh nên có:** 0–3s cảnh bốc khói/cắt giòn/rót sốt (chậm mượt ở khoảnh khắc rót) → cảnh bếp sạch → món hoàn chỉnh + địa chỉ/mức giá. Nếu làm clip **khai trương / sự kiện quán** → ghép nhiều cảnh đông vui khớp nhịp nhạc bằng `ghep-theo-nhip`.
- **Chữ hook mẫu & vị trí:** `"Phần trưa 45K ở [Khu vực] có gì?"` ở `--vi-tri tren` (0–3s); địa chỉ/giờ bán ở `--vi-tri tren` (4 giây cuối) tránh trùng thanh mô tả bên dưới.
- **Lệnh tiêu biểu:**
  - Giới thiệu món: `doi-nhip <canh_rot_sot> --doan "0-1:1.2, 1-2.5:0.5, 2.5-4:1" --muot` → `ghep <canh_gion> <canh_bep> <canh_rot_cham> <canh_mon> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu am-ap --muc 0.6` → `chuan-am <v>` → `chu <v> --noi-dung "Nghe tiếng vỏ giòn mới ra lò" --tu 0 --den 3 --vi-tri tren --co lon --mau vang --mau-nen "#111111" --do-mo-nen 0.8` → `nhac <v> <nhac.mp3> --am-luong 0.12` *(giữ tiếng gốc giòn/sôi, không thêm SFX lấn tiếng ăn)*.
  - Khai trương / tổng hợp không khí quán: `ghep-theo-nhip <thu-muc-clip> --nhac <nhac_vui.mp3> --moi 2 --ti-le 9:16 --dai 18` → `loc-mau <v> --kieu am-ap --muc 0.6` → `am-hieu-ung <v> --theo-chuyen-canh --am-chuyen-canh vut --am-luong 0.4`.
- **Chốt an toàn:** Không hứa hẹn giảm cân/chữa bệnh cho đồ uống/đồ ăn; với đồ đóng gói, nhắc rõ hạn dùng/nguồn gốc.

### 4. Gia dụng – Nhà cửa
- **Cảnh nên có:** 0–3s cảnh bừa bộn/phiền toái → thao tác dùng sản phẩm 1 chạm → cảnh rửa/gấp gọn (2–3s) → góc nhà gọn sạch (hoặc chia đôi Trước–Sau không gian).
- **Chữ hook mẫu & vị trí:** `"Góc bếp chật kín đồ? Xếp gọn trong 1 phút"` ở `--vi-tri tren` (0–3s); nhãn `"TRƯỚC"` / `"SAU"` cố định ở `--vi-tri tren-trai` (hoặc tự động trong `chia-doi`).
- **Lệnh tiêu biểu:**
  - `ghep <noi_dau> <thao_tac> <ve_sinh> <ket_qua> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu tu-nhien --muc 0.5` → `zoom-nhan <v> --tai "0.5,8" --do 1.15 --vi-tri giua` → `chuan-am <v>` → `phu-de <v>` → sửa `.srt` → `dot-phu-de <v> <file.srt> --kieu vang-dam --vi-tri duoi --co lon --tu-khoa "10 giây, rửa nhanh"` → `chu <v> --noi-dung "Xay tỏi ớt 10 giây — rửa cực nhanh" --tu 0 --den 3 --vi-tri tren --co lon --mau trang --mau-nen "#E53935" --do-mo-nen 0.85` → `am-hieu-ung <v> --tai "0:whoosh, 16:tien" --am-luong 0.45` → `nhac <v> <nhac.mp3> --am-luong 0.18`.
  - So sánh góc nhà trước–sau trực diện: `chia-doi <truoc> <sau> --huong doc --ti-le 9:16 --nhan "TRƯỚC|SAU"`.
- **Chốt an toàn:** Không phóng đại `"bền vĩnh viễn"`, `"diệt 100% vi khuẩn"`; không quay trẻ em tự dùng đồ điện/dao kéo.

### 5. Mẹ & Bé
- **Cảnh nên có:** Bố/mẹ (người lớn) đứng hình chính cầm sản phẩm → cảnh cận chất liệu mềm/bo tròn/tem nhãn → thao tác dùng tiện lợi cho mẹ.
- **Chữ hook mẫu & vị trí:** `"3 điểm mẹ kiểm tra kỹ trước khi chọn đồ cho bé"` ở `--vi-tri tren` (0–3s); phụ đề `--kieu hop-den --vi-tri duoi --co vua` dịu mắt.
- **Lệnh tiêu biểu:**
  - `khung <v_me_noi> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu trong-treo --muc 0.4` → `chuan-am <v>` → `chen-canh <v> <canh_chat_lieu> --tu 5 --den 10 --kieu cat` → `thanh-tien-do <v> --vi-tri tren --mau "#FFD400" --day 6` *(nếu là video mẹo nhiều bước)* → `phu-de <v>` → sửa `.srt` → `dot-phu-de <v> <file.srt> --kieu hop-den --vi-tri duoi --co vua --tu-khoa "bo tròn, chất liệu mềm"` → `chu <v> --noi-dung "Đi chơi cùng bé gọn nhẹ hơn" --tu 0 --den 3.5 --vi-tri tren --co vua --mau trang --mau-nen "#222222" --do-mo-nen 0.75` → `nhac <v> <nhac_em.mp3> --am-luong 0.12`.
- **Chốt an toàn:** Bắt buộc có người lớn chủ trì (không để trẻ xuất hiện 1 mình bán hàng); cấm quảng bá sữa thay thế sữa mẹ cho trẻ <24 tháng; tránh từ chữa bệnh ở trẻ.

### 6. Spa – Salon – Dịch vụ làm đẹp
- **Cảnh nên có:** 0–3s dòng nước ấm/mái tóc bồng bềnh/bộ móng xong → đổi nhịp nhanh–chậm mượt giữa thao tác và khoảnh khắc thư giãn → không gian tiệm sạch gọn.
- **Chữ hook mẫu & vị trí:** `"45 phút thư giãn cuối tuần cho dân văn phòng"` ở `--vi-tri tren` (0–3s); cuối video hiện khu vực/nhắn đặt lịch ở `--vi-tri giua`.
- **Lệnh tiêu biểu:**
  - Quy trình êm: `doi-nhip <canh_quy_trinh> --doan "0-3:1.8, 3-5:0.7" --muot` → `ghep <hook> <c1> <c2> <tiem> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu trong-treo --muc 0.5` *(hoặc `am-ap` cho spa thảo mộc)* → `chu <v> --noi-dung "45 phút gội đầu thảo mộc thư giãn" --tu 0 --den 3 --vi-tri tren --co lon --mau trang --mau-nen "#111111" --do-mo-nen 0.7` → `chu <v> --noi-dung "Nhắn tin đặt lịch tư vấn ngay" --tu 20 --den 25 --vi-tri giua --co vua --mau vang --mau-nen "#111111" --do-mo-nen 0.8` → `nhac <v> <nhac_spa.mp3> --am-luong 0.28`.
  - Tóc / móng biến đổi: `chia-doi <truoc> <sau> --huong doc --ti-le 9:16 --nhan "TRƯỚC|SAU"`.
- **Chốt an toàn:** Loại bỏ hoàn toàn cảnh xâm lấn, máu/kim tiêm, hở hang, nặn mụn phản cảm và lời cam kết `"100%"`; chỉ dùng `chia-doi` cho tóc/móng.

### 7. Điện thoại – Phụ kiện công nghệ
- **Cảnh nên có:** 0–3s thử độ chắc/bóc seal/đặt khung dán kính → cảnh lấy sản phẩm ra khỏi hộp trong 5s đầu → cảnh cận chi tiết cổng cắm/viền bảo vệ → chốt dòng máy tương thích.
- **Chữ hook mẫu & vị trí:** `"Giá đỡ nam châm lắc mạnh có rơi không?"` ở `--vi-tri tren` (0–3s); thẻ lợi ích ngắn (`"Sạc nhanh — gọn 1 củ"`) ở `--vi-tri tren` giữa video.
- **Lệnh tiêu biểu:**
  - `ghep <test_hook> <boc_hop> <can_chi_tiet> <dung_that> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu tuong-phan --muc 0.5` → `zoom-nhan <v> --tai "1,7" --do 1.2 --vi-tri giua` → `chuan-am <v>` → `phu-de <v>` → sửa `.srt` → `dot-phu-de <v> <file.srt> --kieu vang-dam --vi-tri duoi --co lon --tu-khoa "nam châm, sạc nhanh"` → `chu <v> --noi-dung "Thử độ bám giá đỡ nam châm" --tu 0 --den 3 --vi-tri tren --co lon --mau vang --mau-nen "#111111" --do-mo-nen 0.85` → `am-hieu-ung <v> --tai "0:pop, 7:tick" --am-luong 0.4` → `nhac <v> <nhac.mp3> --am-luong 0.14`.
  - So sánh 2 mẫu phụ kiện: `chia-doi <mau_a> <mau_b> --huong doc --ti-le 9:16 --nhan "BẢN CŨ|BẢN MỚI"`.
- **Chốt an toàn:** Không hiển thị/che dán logo hãng lớn không ủy quyền; nhắc khách chọn đúng phân loại dòng máy; đồ có pin lithium cần khai báo hàng nguy hiểm trên TikTok Shop.

### 8. Khóa học – Dịch vụ tư vấn
- **Cảnh nên có:** Người chia sẻ rõ mặt, nền gọn (dùng skill `openmontage` trước nếu cần bỏ khoảng lặng và bám mặt) → chèn slide/sổ ghi chú/ca minh họa bằng `chen-canh` mỗi 4–6s + zoom nhấn nhẹ.
- **Chữ hook mẫu & vị trí:** `"3 bước chuẩn bị buổi tư vấn khách chốt gọn"` ở `--vi-tri tren` (0–3s); nhãn `"BƯỚC 1 / 2 / 3"` ở `--vi-tri tren` tránh đè phụ đề `--vi-tri duoi`.
- **Lệnh tiêu biểu:**
  - `khung <v> --ti-le 9:16 --kieu cat` → `chen-canh <v> <canh_minh_hoa> --tu 10 --den 15 --kieu nen-mo` → `zoom-nhan <v> --tai "2,16" --do 1.12 --vi-tri tren` → `thanh-tien-do <v> --vi-tri tren --mau "#FFD400" --day 6` → `chuan-am <v>` → `phu-de <v>` → sửa `.srt` → `dot-phu-de <v> <file.srt> --kieu karaoke --vi-tri duoi --co lon --tu-khoa "bước 1, chốt gọn"` → `chu <v> --noi-dung "BƯỚC 1: Hỏi đúng nhu cầu" --tu 4 --den 14 --vi-tri tren --co vua --mau vang --mau-nen "#111111" --do-mo-nen 0.85` → `am-hieu-ung <v> --tai "4:ding, 15:ding" --am-luong 0.35` → `nhac <v> <nhac_nhe.mp3> --am-luong 0.10`.
- **Chốt an toàn:** Cấm hứa hẹn thu nhập/làm giàu nhanh/đảm bảo 100%; che dữ liệu thật của học viên/khách; không kêu gọi thoát sàn trong video gắn giỏ hàng.

### 9. Đồ handmade – Quà tặng
- **Cảnh nên có:** 0–2s đưa sản phẩm thủ công sát camera hoặc nguyên liệu → đổi nhịp nhanh công đoạn gói hộp → chậm mượt lúc thắt nơ/viết thiệp → đóng nắp hoàn chỉnh.
- **Chữ hook mẫu & vị trí:** `"Gói hộp quà sinh nhật khách gửi người yêu ở xa"` ở `--vi-tri tren` (0–3.5s) để trống phần giữa-dưới cho đôi tay thao tác.
- **Lệnh tiêu biểu:**
  - `doi-nhip <canh_goi_va_no> --doan "0-4:2, 4-6:0.7" --muot` → `ghep <can_san_pham> <canh_goi_muot> <dong_nap> --ti-le 9:16 --kieu cat` → `loc-mau <v> --kieu am-ap --muc 0.5` *(hoặc `phim-co --muc 0.4`)* → `chuan-am <v>` → `chu <v> --noi-dung "Gói đơn quà tặng đặt riêng hôm nay" --tu 0 --den 3.5 --vi-tri tren --co vua --mau trang --mau-nen "#000000" --do-mo-nen 0.65` → `nhac <v> <nhac_lofi.mp3> --am-luong 0.20` *(bản ASMR hạ còn `0.10`)*.
- **Chốt an toàn:** Kiểm tra kỹ `_TONG-HOP.jpg` để **không lộ SĐT/địa chỉ/tên đầy đủ trên vận đơn**; nhắc không bán mỹ phẩm/đồ ăn tự làm không giấy phép và không nhái nhân vật bản quyền.

---

## Checklist tự kiểm nhanh trước khi `du-an chot`

1. Chạy `thong-tin` + `khung-hinh <file_cuoi> --so 6 --kiem-tra` → xem `_TONG-HOP.jpg`.
2. Rà **chữ & phụ đề**: đúng dấu tiếng Việt (Be Vietnam Pro), nằm trong vùng an toàn (`--vung-an-toan chung`), chữ hook/CTA không đè lên phụ đề dưới, không chứa từ cấm theo ngành.
3. Rà **màu sắc, riêng tư & bản quyền**: không chỉnh màu quá đà làm sai màu vải/son/da; không lộ SĐT/địa chỉ đơn hàng; không dính logo hãng khác; đã nhắc dùng nhạc không bản quyền.
4. Khi cần hiệu ứng ngoài `studio`: chữ chạy mạnh/bảng giá động/trượt vạch Trước–Sau → **`video-dong-html`**; cắt khoảng lặng/bám mặt → **`openmontage`**; thiếu cảnh minh họa → **`broll-cat-dan`**.
