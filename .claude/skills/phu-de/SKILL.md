---
name: phu-de
description: Làm phụ đề tiếng Việt (hoặc ngôn ngữ khác) cho video bằng AI chạy trên máy, sửa chính tả phụ đề, đốt phụ đề vào video theo nhiều kiểu (TikTok, vàng đậm, nền màu thương hiệu, karaoke sáng từng từ, tô màu từ khóa, chừa vùng an toàn), chép lời video thành văn bản. Dùng khi người dùng nói "phụ đề", "sub", "caption chạy chữ", "chữ sáng theo lời", "tô màu từ khóa", "chép lời", "gỡ băng", "transcript".
---

# Phụ đề

Mọi lệnh chạy qua `uv run python -m studio <lệnh> --du-an "<dự án>"`. Các file phụ đề và video nháp tự động lưu trong `.cache/nhap/<dự án>/`.

## Quy trình chuẩn (chất lượng cao)
1. **Mở hoặc tạo dự án**:
   - Nếu làm tiếp video trong dự án: `uv run python -m studio du-an ds` để tìm dự án cũ, hoặc `du-an xem "<dự án>"`.
   - Nếu việc mới: `uv run python -m studio du-an moi "<Tên dự án>" [video] [--lay-hop-thu]`. File từ `01-DAU-VAO` (Hộp thư đến) được chuyển vào `Gốc/`.
   - Nếu người dùng nói "lấy video vừa tải về": `tim-file-moi --loai video`.
2. **Hỏi ý tưởng** (khi làm video hoàn thiện cho kênh mạng xã hội): nếu chưa rõ phong cách, chạy skill `hoi-y-tuong` (hỏi bằng lựa chọn bấm được: kiểu chữ sáng theo lời / vàng đậm / hộp nền thương hiệu / đơn giản, từ khóa cần nhấn, vị trí) → ghi brief bằng `uv run python -m studio du-an ghi "<dự án>" "<bản yêu cầu phụ đề>"`. Nếu chỉ yêu cầu kỹ thuật đơn giản thì dùng mặc định tốt.
3. **Tạo phụ đề**: `uv run python -m studio phu-de <video> --du-an "<dự án>"` → tự động tạo **3 file** cùng tên gốc trong nháp:
   - `..._phu-de.srt` (phụ đề có mốc câu để sửa chính tả và đốt vào video)
   - `..._phu-de.txt` (lời thoại liền mạch để đọc/viết caption)
   - `..._phu-de.tu.json` (mốc thời gian từng từ — dùng tự động khi đốt `--kieu karaoke`)
   - Mặc định tiếng Việt, mô hình `vua`. Người nói tiếng Anh → `--ngon-ngu en`; không rõ → `--ngon-ngu tu-dong`.
   - Giọng địa phương nặng / nhiều tạp âm → `--mo-hinh chuan` (chính xác hơn, chậm hơn ~3 lần; lần đầu tải thêm ~1.5 GB).
4. **Đọc file .srt và tự sửa lỗi chính tả** bằng công cụ Edit (chỉ sửa chữ, **giữ nguyên số thứ tự và dòng thời gian**):
   - Tên riêng, tên sản phẩm, thương hiệu (đối chiếu `03-THUONG-HIEU/thuong-hieu.md`).
   - Từ nghe nhầm phổ biến (vd "trí tội" → "trí tuệ"), dấu câu, viết hoa đầu câu.
   - Không thêm/bớt ý của người nói. *(Với `--kieu karaoke`: nếu một câu được sửa thay đổi số từ, `studio` tự chia lại thời gian câu đó theo số ký tự từng từ nên vẫn khớp đẹp.)*
5. **Đốt vào video**: `uv run python -m studio dot-phu-de <video> <file.srt> --du-an "<dự án>"` với kiểu và tùy chọn phù hợp:
   - `--kieu tiktok` (chữ vàng viền đen, mặc định — hợp video ngắn bán hàng)
   - `--kieu vang-dam` (chữ vàng siêu đậm viền dày có bóng đổ — nổi bật rõ trên điện thoại)
   - `--kieu karaoke` (chữ sáng dần từng từ theo lời nói; tự đọc `<tên>.tu.json` cạnh `.srt`, nếu không có sẽ tự chia đều theo số ký tự)
   - `--kieu nen-mau` (hộp nền màu thương hiệu tùy chỉnh qua `--mau-nen "#E53935"`, chữ tự đảo trắng/đen cho dễ đọc)
   - `--kieu hop-den` (chữ trắng trên hộp đen mờ — dễ đọc trên nền rối)
   - `--kieu don-gian` (chữ trắng viền đen — lịch sự, hợp YouTube/hướng dẫn)
   - `--kieu trang-den` (chữ đen viền trắng)
   - **Tô màu từ khóa & màu nhấn:**
     - `--tu-khoa "giảm giá, miễn phí, hôm nay"` (ngăn bằng dấu phẩy; dùng được với mọi kiểu kể cả `karaoke`)
     - `--mau-nhan "#FFD400"` (đổi màu từ khóa hoặc màu chữ sáng của `karaoke`; mặc định `#FFD400`)
     - `--mau-nen "#E53935"` (màu hộp nền cho `--kieu nen-mau`; ưu tiên màu trong `03-THUONG-HIEU/thuong-hieu.md`)
   - **Cỡ chữ, chữ hoa & vùng an toàn:**
     - `--co lon` khi xem trên điện thoại; `--in-hoa` chỉ nên bật khi câu ngắn (≤ 4–5 từ/câu) vì tiếng Việt in hoa câu dài khó đọc hơn.
     - `--vung-an-toan chung` (mặc định trên khung dọc: chừa lề trên 15%, dưới 35%, trái 8%, phải 18% — tránh giỏ hàng TikTok Shop, Reels, Shorts); chọn `--vung-an-toan tiktok` nếu chỉ đăng TikTok thường không giỏ hàng cần thoáng hơn, hoặc `--vung-an-toan khong` để sát mép như cũ.
     - **Chống đè chữ:** Khi phụ đề đặt `--vi-tri duoi`, mọi dòng chữ hook / giá / lời kêu gọi từ lệnh `chu` cần đặt `--vi-tri tren` hoặc `--vi-tri giua` để không đè lên phụ đề.
6. **Tự kiểm tra**: `uv run python -m studio khung-hinh <kết quả> --du-an "<dự án>" --so 6 --kiem-tra` → xem `_TONG-HOP.jpg` (chữ có che mặt/sản phẩm không, từ khóa nổi rõ chưa, có đè chữ khác không).
7. **Chốt bản cuối & mở thư mục**:
   - `uv run python -m studio du-an chot "<dự án>" <video nháp> --ten "Phụ đề TikTok" --kem-phu-de` → xuất bản hoàn thiện vào `02-DU-AN/<dự án>/Thành phẩm/` kèm file `.srt` để người dùng có thể tải riêng lên YouTube/Facebook.
   - Ghi nhật ký: `uv run python -m studio du-an ghi "<dự án>" "Đã tạo phụ đề, sửa chính tả và đốt vào video."`.
   - Mở thư mục `Thành phẩm` cho người dùng: PowerShell `Invoke-Item "02-DU-AN\<dự án>\Thành phẩm"` (Mac: `open`).
8. **Gợi ý bước tiếp / chỉnh sửa**: hỏi bằng lựa chọn bấm được (đổi sang kiểu chữ sáng theo lời, tô màu từ khóa, đổi vị trí, thêm nhạc nền).

## Làm nhanh (khi người dùng vội)
`uv run python -m studio phu-de <video> --du-an "<dự án>" --dot-vao --kieu karaoke` (nghe + đốt luôn, nhận đủ `--kieu`, `--tu-khoa`, `--mau-nhan`, `--mau-nen`, `--vung-an-toan`, bỏ qua bước sửa chính tả) — nói rõ là bản nhanh, có thể sai vài chữ. Sau đó `du-an chot` bản này.

## Chép lời / gỡ băng
Chỉ cần bước 1 và 3, đưa nội dung file `.txt` (đã sửa chính tả, chia đoạn hợp lý) cho người dùng trong chat. Lưu bản chép lời vào dự án: lưu file text nháp rồi `du-an chot "<dự án>" <file.txt> --ten "Bản gỡ băng"`. Có thể tóm tắt hoặc chuyển thành bài viết nếu họ muốn (xem skill `viet-content`).

## Lưu ý
- Video không có tiếng nói (chỉ nhạc) → báo lại, gợi ý chèn chữ bằng `studio chu` hoặc `anh-thanh-video --chu`.
- Video > 10 phút: báo trước sẽ mất vài phút.
