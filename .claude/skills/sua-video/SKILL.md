---
name: sua-video
description: Sửa video thật (quay bằng điện thoại/máy quay) - cắt đoạn, ghép nhiều clip, đổi khung dọc 9:16/ngang 16:9/vuông, nén nhẹ, tua nhanh/chậm, đổi nhịp mượt, chỉnh màu, zoom nhấn, thanh tiến độ, chia đôi trước–sau, ghép theo nhịp nhạc, chèn nhạc nền, hiệu ứng âm thanh, logo, chữ, chèn cảnh minh họa, xoay, tách/bỏ âm thanh, chuẩn âm lượng, làm GIF. Dùng cho mọi yêu cầu chỉnh sửa video có sẵn.
---

# Sửa video

Luôn dùng `uv run python -m studio <lệnh> --du-an "<dự án>"` (xem `--help` khi cần). Mọi lệnh xử lý thêm `--du-an` để lưu nháp vào `.cache/nhap/<dự án>/` (giấu kín với người dùng) và tự động tìm file đầu vào trong `Gốc/` của dự án.

## Quy trình
1. **Mở hoặc tạo dự án**:
   - Nếu làm tiếp: `uv run python -m studio du-an ds` để tìm dự án cũ, hoặc `du-an xem "<dự án>"`.
   - Nếu việc mới: `uv run python -m studio du-an moi "<Tên dự án>" [file ...] [--lay-hop-thu]`. File từ `01-DAU-VAO` (Hộp thư đến) được chuyển vào `Gốc/`; file từ chat/Downloads được chép vào `Gốc/`.
   - Nếu người dùng nói "lấy video mình vừa tải về": chạy `tim-file-moi --loai video` cho người dùng chọn số.
2. **Hỏi ý tưởng** (với việc sáng tạo nhiều bước như dựng video TikTok, ghép clip, chèn nhạc/chữ/logo): chạy skill `hoi-y-tuong` (hỏi bằng lựa chọn bấm được, người dùng có thể chọn hoặc nói "bạn quyết giúp mình") → lưu brief bằng `uv run python -m studio du-an ghi "<dự án>" "<bản yêu cầu>"`.
   *(Việc máy móc 1 bước như nén nhẹ, xoay, đổi định dạng, chuẩn âm lượng thì bỏ qua hỏi ý tưởng, làm ngay).*
   - Dựng video đăng TikTok/Reels nhiều bước (bán hàng, review, vlog, sự kiện) → đọc skill **`phong-cach-edit`** để đưa 2–3 "công thức chữ ký" làm lựa chọn và làm theo đúng cấu trúc giây của công thức đã chọn.
3. **Đọc thông tin**: `studio thong-tin <file> --du-an "<dự án>"` → biết độ dài, khung, có tiếng không.
4. **Làm** theo bảng dưới, luôn kèm `--du-an "<dự án>"`. Việc nhiều bước → nối tiếp trong nháp, mỗi bước dùng file `KET QUA` của bước trước.
5. **Tự kiểm tra**: `thong-tin` file kết quả; nếu có chữ/logo/đổi khung/chỉnh màu/chia đôi → `khung-hinh <file> --du-an "<dự án>" --so 6 --kiem-tra` và **xem ảnh `_TONG-HOP.jpg`**.
6. **Chốt bản cuối & mở thư mục**:
   - `uv run python -m studio du-an chot "<dự án>" <file nháp> --ten "<nhãn, vd TikTok>" [--ghi-chu "<vd chữ to hơn>"]` → xuất bản hoàn thiện vào `02-DU-AN/<dự án>/Thành phẩm/` với tên chuẩn `<Tên dự án> - <nhãn> - bản N.mp4`.
   - Ghi nhật ký: `uv run python -m studio du-an ghi "<dự án>" "<các bước chính đã thực hiện>"`.
   - Mở thư mục `Thành phẩm` cho người dùng: PowerShell `Invoke-Item "02-DU-AN\<dự án>\Thành phẩm"` (Mac: `open`).
7. **Gợi ý bước tiếp / chỉnh sửa**: hỏi bằng lựa chọn bấm được (mỗi lần chỉnh xuất thành một bản chốt mới, bản cũ vẫn giữ).

## Bảng ánh xạ yêu cầu → lệnh (thêm `--du-an "<dự án>"`)

| Người dùng nói | Lệnh |
|---|---|
| "cắt từ 0:10 đến 0:40", "lấy 30 giây đầu" | `cat <v> --tu 0:10 --den 0:40` / `cat <v> --dai 30` |
| "bỏ 5 giây đầu" | `cat <v> --tu 5` |
| "ghép các video" | `ghep <v1> <v2> ...` hoặc `ghep <thư-mục>` (+ `--ti-le 9:16` nếu cần đồng nhất) |
| "đổi sang dọc / TikTok / Reels / Shorts" | `khung <v> --ti-le 9:16` (mặc định `--kieu nen-mo`: giữ trọn hình, nền mờ. Muốn tràn màn hình → `--kieu cat`, mất 2 bên mép) |
| "đổi sang ngang YouTube" / "vuông" / "4:5 Facebook" | `khung <v> --ti-le 16:9` / `1:1` / `4:5` |
| "nén nhẹ", "gửi Zalo/email không được" | `nen <v>`; Zalo/email giới hạn → `nen <v> --toi-da-mb 25`; muốn nhẹ hơn nữa `--toi-da 720` |
| "tua nhanh 2 lần" / "làm chậm" | `toc-do <v> --he-so 2` / `--he-so 0.5` |
| "lúc nhanh lúc chậm mượt trong 1 đoạn" | `doi-nhip <v> --doan "0-2:1.5, 2-3.5:0.5, 3.5-6:1.5" --muot` (thêm `--bo-tieng` nếu bỏ tiếng gốc) |
| "chỉnh màu cho đẹp / ấm áp / sáng hơn / màu phim" | `loc-mau <file> --kieu am-ap --muc 0.6` (7 kiểu: `tu-nhien`, `am-ap`, `trong-treo`, `phim-co`, `tuong-phan`, `den-trang`, `tuoi-sang`; nhận video, ảnh, hoặc cả thư mục ảnh) |
| "zoom nhấn mạnh đoạn này", "phóng to lúc nói ý chính" | `zoom-nhan <v> --tai "2.5,8" --do 1.15 --giu 0.6 --vi-tri giua` (tâm `giua` / `tren` / `duoi`) |
| "thêm thanh chạy thời gian / thanh tiến độ" | `thanh-tien-do <v> --vi-tri tren --mau "#FFD400" --day 8` |
| "chia đôi màn hình so sánh trước–sau / A và B" | `chia-doi <va> <vb> --huong doc --ti-le 9:16 --nhan "TRƯỚC|SAU"` (`--huong ngang` cho trái/phải; `--tieng a`/`b`/`ca-hai`/`khong`) |
| "ghép mấy clip cắt theo nhịp nhạc" / "đo nhịp nhạc" | `ghep-theo-nhip <thư-mục> --nhac <nhạc> --moi 2 --ti-le 9:16 --dai 20` (đo BPM riêng: `do-nhip <nhạc>`) |
| "thêm nhạc nền" | `nhac <v> <nhạc>` (tự lặp/cắt vừa video, tự nhỏ nhạc khi có người nói). Nhạc to/nhỏ → `--am-luong 0.15..0.5`. Chỉ giữ nhạc → `--bo-tieng-goc` |
| "thêm tiếng vút chuyển cảnh / tiếng pop, ding, tiền" | `am-hieu-ung <v> --tai "0:whoosh, 5:pop, 12:tien" --am-luong 0.5` hoặc `am-hieu-ung <v> --theo-chuyen-canh` (7 âm an toàn bản quyền: `whoosh`, `vut`, `pop`, `ding`, `tick`, `boom`, `tien`; xuất file lẻ: `tao-am pop`) |
| "âm thanh lúc to lúc nhỏ", "tiếng nhỏ quá" | `chuan-am <v>` |
| "bỏ tiếng" / "lấy nhạc/tiếng ra file mp3" | `tat-tieng <v>` / `tach-am <v>` |
| "chèn cảnh minh họa đè lên hình, giữ nguyên tiếng nói" | `chen-canh <v> <cảnh> --tu 12 --den 16 --kieu cat` |
| "chèn logo" | `logo <v> <logo.png> --vi-tri tren-phai --ti-le 0.15` (logo lấy từ `03-THUONG-HIEU/` nếu có) |
| "chèn chữ / tiêu đề / giá" | `chu <v> --noi-dung "..." --tu 0 --den 3 --vi-tri tren --mau-nen "#E53935"` |
| "video bị ngược / nằm ngang" | `xoay <v> --huong phai` (hoặc `trai`, `180`, `lat-ngang`) |
| "làm GIF" | `gif <v> --tu 2 --den 5` |
| "xem trong video có gì" | `khung-hinh <v> --so 12` → xem `_TONG-HOP.jpg` |

## Mặc định thông minh (dùng khi người dùng không nói)
- Đăng TikTok/Reels/Shorts → 9:16, thường kèm `phu-de` + `chuan-am` (gợi ý, không tự làm nếu họ không muốn).
- **Vùng an toàn khung dọc:** `chu`, `logo`, `anh-thanh-video`, `chia-doi`, `phu-de`, `dot-phu-de` mặc định bật `--vung-an-toan chung` (chừa lề trên 15%, dưới 35%, trái 8%, phải 18% cho giỏ hàng TikTok Shop/Reels/Shorts; dùng `--vung-an-toan tiktok` nếu chỉ đăng TikTok thường không giỏ hàng, `khong` nếu muốn sát mép). **Lưu ý:** nếu video có phụ đề ở `duoi`, đặt chữ từ `chu` ở `--vi-tri tren` hoặc `--vi-tri giua` để tránh đè lên phụ đề.
- Logo: góc trên-phải, 15% chiều rộng, độ rõ 0.9.
- Màu chữ/hộp nền: lấy từ `03-THUONG-HIEU/thuong-hieu.md` nếu có.
- Video bán hàng: nhắc khéo nếu nhạc người dùng đưa là nhạc nổi tiếng có bản quyền (dễ bị tắt tiếng/đánh gậy); gợi ý nguồn nhạc hợp pháp trong `04-THU-VIEN-PROMPT/vung-an-toan-va-nhac.md`.

## Khi gặp lỗi
- Đọc dòng `❌` (lỗi đầu vào) → sửa tham số và chạy lại, chỉ hỏi người dùng nếu thật sự cần.
- Lỗi kỹ thuật ffmpeg → thử lại với file đã chuyển chuẩn trước: `nen <v> --muc nhe` rồi làm tiếp trên file đó. Vẫn lỗi → skill `cai-dat`.
- Video rất dài (> 20 phút): báo trước thời gian xử lý, gợi ý cắt đoạn cần dùng trước.
