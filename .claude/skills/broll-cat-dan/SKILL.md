---
name: broll-cat-dan
description: Tạo B-roll khoảng 5 giây kiểu giấy cắt dán tạp chí, ảnh bán sắc và lắp ráp từ khoảng trống để minh họa một câu nói. Dùng khi người dùng nói "b-roll cắt dán", "hình minh họa kiểu tạp chí cho câu này", "cảnh minh họa cho lời nói", "collage b-roll", hoặc "minh họa câu nói bằng hình cắt dán". Không dùng cho video chữ động hay đồ họa cần sửa từng lớp; chuyển sang `video-dong-html`. Không dùng cho cảnh người thật hoặc sản phẩm chân thực; chuyển sang `prompt-video-ai`.
---

# B-roll cắt dán cho câu nói

Biến một câu thoại thành cảnh minh họa khoảng 5 giây.
Phong cách là giấy cắt dán tạp chí, chấm nửa tông và stop-motion.
Cảnh dùng để chèn dưới câu nói trong video người nói hoặc video chia sẻ kiến thức.

Đây là chế độ **viết prompt**.
Người dùng tự tạo ảnh và video trên Gemini, ChatGPT hoặc Google Flow.
Mình không xin mật khẩu, API key hay thông tin đăng nhập.
Không chạy `scripts/generate_video.py`, `upload_file.py` hoặc Codex `image_gen`.

Đọc [mau-prompt.md](mau-prompt.md) trước khi viết prompt ở Cửa 2 và Cửa 3.

## Bước 0 - Kiểm tra tài liệu gốc

Chạy:

```powershell
uv run python -m studio cong-cu trang-thai gbro
```

Nếu chưa cài, nói: "Lần đầu mình cần tải bộ mẫu khoảng 7MB, thường dưới 1 phút nhé."
Sau đó tự chạy:

```powershell
uv run python -m studio cong-cu cai gbro
```

Đây chỉ là bộ tài liệu tham khảo trong `05-CONG-CU-THEM/gbro-collage-broll/`.
Không chạy script tạo ảnh, tải file hay gọi mô hình trong bộ đó.

## Bước 1 - Mở dự án và lấy câu thoại

1. Việc mới: dùng `du-an moi`.
2. Làm tiếp: dùng `du-an xem` và đọc nhật ký.
3. Đọc `03-THUONG-HIEU/thuong-hieu.md` để lấy màu, logo và giọng văn.
4. Nếu người dùng đã gõ câu thoại, dùng đúng câu đó.
5. Nếu câu nằm trong video, chạy `thong-tin`, `phu-de` và đọc file lời thoại.
6. Nếu việc nghe lời thoại lâu hơn 30 giây, báo trước thời gian ước tính.
7. Dùng skill `hoi-y-tuong` để hỏi bằng lựa chọn bấm được.

Hỏi thêm khi chưa rõ: câu nào cần minh họa, mốc xuất hiện, khung dọc hay ngang.
Gợi ý đặt đầu.
Mỗi câu chỉ nên chứa một ý có thể nhìn thấy trong khoảng 5 giây.

Chốt bản yêu cầu rồi ghi bằng `du-an ghi`.
Bản yêu cầu gồm câu thoại, mốc thời gian, tỉ lệ, phong cách và màu thương hiệu cần giữ.

## Cửa 1 - Duyệt ẩn dụ

Chưa viết prompt ảnh ở cửa này.
Chưa yêu cầu người dùng mở trang tạo ảnh.

Với mỗi câu, trình bày đúng sáu phần:

1. **Ý chính:** người xem cần hiểu điều gì.
2. **Cảm xúc:** bình tĩnh, bất ngờ, gấp gáp, sáng ra, hài hước hoặc phản biện.
3. **Ý tưởng hình ảnh:** một câu mô tả đúng một ẩn dụ.
4. **Đồ vật chính:** 3–6 món lớn, dễ tách thành từng nhóm giấy.
5. **Màu:** một màu nền mạnh và 1–3 màu điểm.
6. **Thứ tự lắp ráp:** nền tảng → chủ thể → kết nối → hành động → kết quả.

Ưu tiên động từ dễ nhìn: mở, nối, lọc, kẹp, xếp, soi, cân, rót, khóa, bật sáng.
Không minh họa từng chữ trong câu thoại.
Không dùng quá một ẩn dụ cho một câu.
Không dùng chữ, số, logo, giao diện hoặc watermark trong hình.

Chọn màu nền theo nghĩa:

| Màu nền | Hợp với |
|---|---|
| Cam cháy hoặc đỏ | thời gian, lao động, khẩn cấp |
| Vàng mù tạt | công cụ, cảnh báo, thất thoát |
| Xanh mực | nhận thức, thẩm mỹ, làm mới hệ thống |
| Tím đậm | quy tắc, ghi nhớ, tích lũy lâu dài |
| Xanh ngọc | phán đoán, phối hợp, tự động thực hiện |

Nếu `thuong-hieu.md` có màu phù hợp, ưu tiên màu thương hiệu.
Không ép mọi cảnh dùng nền xanh.

Hỏi duyệt bằng lựa chọn bấm được.
Một câu: **"Duyệt ẩn dụ này (gợi ý)"** · "Đổi hình ảnh" · "Đổi màu".
Nhiều câu: dùng `multiSelect: true`, hỏi câu nào được duyệt.
Chỉ câu được chọn mới sang Cửa 2; câu còn lại tiếp tục sửa tại Cửa 1.

## Cửa 2 - Viết prompt ảnh tĩnh

Với mỗi ẩn dụ đã duyệt:

1. Viết prompt ảnh theo mẫu trong `mau-prompt.md`.
2. Prompt có thể bằng tiếng Anh để mô hình ảnh hiểu tốt hơn.
3. Thêm một dòng tiếng Việt giải thích kết quả mong đợi.
4. Lưu tại `.cache/nhap/<dự án>/prompt-anh-<n>.md`.
5. Giữ 3–6 nhóm giấy lớn, vùng trống rộng và khung hình khóa cố định.
6. Nếu bắt buộc có chữ tiếng Việt, chỉ dùng Be Vietnam Pro trong `assets/fonts/` hoặc font của shop.
7. Mặc định không có chữ để tránh chữ giả.

Nói với người dùng bằng lời thường:
"Bạn mở Gemini hoặc ChatGPT, dán nội dung mình đã chuẩn bị, tải ảnh về, bỏ ảnh vào Hộp thư đến rồi nói ‘xong’ nhé."

Nói thêm một lần:
"Trang tạo ảnh dùng tài khoản của chính bạn. Bản miễn phí có thể giới hạn số lượt. Mình không cần mật khẩu hay API key."

Khi người dùng nói "xong":

1. Nếu Hộp thư đến có nhiều file, chạy `danh-sach` và hỏi chọn đúng ảnh.
2. Chạy `du-an them "<dự án>" <file>` hoặc dùng `--lay-hop-thu` khi chỉ có đúng file của việc này.
3. Mở ảnh bằng `Invoke-Item`; trên Mac dùng `open`.
4. Nhìn ảnh thật, không chỉ đọc tên file.
5. Kiểm tra theo bảng dưới.

### QA ảnh tĩnh

- Ẩn dụ có hiểu được trong một cái nhìn không?
- Chủ thể có tập trung ở vùng giữa không?
- Có chữ giả, số, logo, watermark hoặc giao diện không?
- Có đủ nền giấy trống để bắt đầu lắp ráp không?
- Có đúng 3–6 nhóm lớn, hay đã thành nhiều mảnh vụn?
- Có chấm nửa tông, mép cắt rõ, viền kem mảnh, bóng giấy nhẹ và hạt giấy không?
- Nếu làm nhiều câu, chất liệu có thống nhất nhưng màu nền vẫn có biến đổi không?

Nêu nhận xét ngắn rồi hỏi duyệt bằng lựa chọn bấm được:
**"Duyệt ảnh này (gợi ý)"** · "Làm ẩn dụ rõ hơn" · "Bớt chi tiết" · "Đổi màu".
Với nhiều ảnh, cho phép duyệt từng phần.
Chỉ ảnh đã duyệt mới sang Cửa 3.

## Cửa 3 - Viết prompt video

### Chuẩn bị hai khung

- Khung đầu: giấy trống đúng màu nền của ảnh đã duyệt.
- Khung cuối: chính ảnh cắt dán đã duyệt.
- Mặc định khung dọc 1080×1920.
- Tạo khung đầu bằng Python và Pillow trong `.cache/nhap/<dự án>/`.
- Ảnh phải là RGB, đúng mã màu nền; có thể thêm hạt giấy rất nhẹ nhưng không thêm vật thể.
- Không dùng `nen-anh` để tạo nền; lệnh đó chỉ nén ảnh.

Viết prompt video theo mẫu trong `mau-prompt.md`.
Mô tả từng món trượt vào và khớp vị trí theo đúng thứ tự đã duyệt.
Nhấn mạnh khung đầu là khoảng trống chính xác và khung cuối là bố cục hoàn chỉnh chính xác.
Không chuyển cảnh, không rung máy, không zoom, không biến hình, không thêm vật thể mới.
Lưu tại `.cache/nhap/<dự án>/prompt-video-<n>.md`.

Nói với người dùng:
"Bạn mở Google Flow hoặc Gemini, chọn tạo video bằng khung đầu và khung cuối. Đưa hai ảnh mình đã chuẩn bị vào, dán prompt, tải video về, bỏ vào Hộp thư đến rồi nói ‘xong’ nhé."

Nếu tài khoản không có tính năng hai khung, gợi ý Google Flow trước.
Không yêu cầu người dùng mua gói.
Không hứa số lượt miễn phí vì giới hạn có thể thay đổi theo tài khoản.

## Nhận video và hậu kỳ

Khi người dùng báo xong, thêm đúng file vào dự án bằng `du-an them`.
Sau đó tự làm trong `.cache/nhap/<dự án>/`:

1. Chạy `thong-tin` để biết độ dài, kích thước và âm thanh.
2. Dùng `cat <video> --tu 0 --dai 5` để lấy đúng 5 giây.
3. Nếu chưa đúng khung, dùng `khung <video> --ti-le 9:16`.
4. Dùng `--kieu cat` khi có thể cắt mép; dùng `--kieu nen-mo` khi phải giữ trọn hình.
5. Chạy `tat-tieng` để bản B-roll không có âm thanh.
6. Mỗi bước dùng file `KET QUA` của bước trước và thêm `--du-an`.

Nếu có video chính, xác định đúng mốc câu thoại từ phụ đề.
Chèn đè B-roll lên hình video chính, **giữ nguyên tiếng gốc**:
`uv run python -m studio chen-canh <video chính> <b-roll> --tu <giây bắt đầu> [--den <giây kết thúc>] [--kieu cat|vua|nen-mo] --du-an "<dự án>"`.
- `--tu` lấy đúng mốc đầu câu thoại trong phụ đề. Bỏ `--den` thì chèn hết độ dài B-roll.
- B-roll khác khung với video chính thì `--kieu cat` (lấp đầy) là mặc định; `nen-mo` khi cần giữ trọn hình.
- Nhiều câu: chạy nối tiếp, mỗi lần lấy `KET QUA` của lần trước làm video chính.
Không dùng `cat` + `ghep` để thay đoạn giữa, vì tiếng của câu thoại ở đoạn đó sẽ mất.

## Tự kiểm tra và chốt

1. Chạy `thong-tin`: đúng khoảng 5 giây, đúng khung, không có tiếng.
2. Chạy `khung-hinh <video> --kiem-tra`.
3. Mở ảnh `_TONG-HOP.jpg` và xem toàn bộ nhịp lắp ráp.
4. Kiểm tra đầu cảnh gần như giấy trống.
5. Kiểm tra giữa cảnh có từng nhóm trượt vào, không phải cả hình mờ dần.
6. Kiểm tra cuối cảnh giống ảnh tĩnh đã duyệt và giữ yên đủ lâu.
7. Không chấp nhận chữ giả, logo, watermark, giao diện, zoom hoặc cảnh 3D bóng.

Đạt thì chạy `du-an chot --ten "B-roll cắt dán - <ý ngắn>"`.
Chạy `du-an ghi` để lưu câu thoại, mốc chèn, ẩn dụ, màu, prompt và các bước hậu kỳ.
Mở thư mục `Thành phẩm` bằng PowerShell `Invoke-Item`; trên Mac dùng `open`.

Hỏi tiếp bằng lựa chọn bấm được:
**"Ưng rồi 👍"** · "Lắp ráp rõ hơn" · "Đổi màu nền" · "Giữ khung cuối lâu hơn".

## Bảo mật và chi phí

- Không đưa thông tin Đỏ vào prompt: mật khẩu, CCCD, số tài khoản, SĐT hoặc địa chỉ khách hàng.
- Nếu câu thoại có dữ liệu Đỏ, thay bằng mô tả chung trước khi viết prompt.
- File được người dùng tự tải lên dịch vụ họ chọn bằng tài khoản của họ.
- Nhắc họ cân nhắc trước khi đưa dữ liệu Vàng như số liệu kinh doanh nội bộ lên web.
- Không xin mật khẩu, API key hoặc quyền truy cập tài khoản.

## Lỗi thường gặp

| Hiện tượng | Cách xử lý mình tự làm |
|---|---|
| Ảnh có chữ giả hoặc watermark | Viết lại prompt, nhấn mạnh không chữ và nhờ tạo lại ảnh |
| Ẩn dụ khó hiểu | Quay lại Cửa 1, giảm còn một quan hệ và 3–4 đồ vật |
| Ảnh đầy mảnh vụn | Yêu cầu 3–6 nhóm giấy lớn và tăng vùng nền trống |
| Video chỉ mờ dần hoặc zoom | Viết lại từng bước `slide in` và `snap into place`, rồi nhờ tạo lại |
| Khung cuối lệch ảnh duyệt | Nhấn mạnh khung cuối phải khớp chính xác ảnh đã cung cấp |
| Video dưới 5 giây | Không kéo chậm; nhờ tạo lại bản đủ thời lượng |
| Hết lượt miễn phí trên web | Giữ prompt và hai khung; chờ lượt mới hoặc dùng dịch vụ người dùng đã có |
| Smart App Control chặn file chưa ký | Không bảo người dùng tắt tính năng; dùng công cụ đã có chữ ký hoặc báo người điều phối |
| Diệt virus chặn tải công cụ | Thử lại nguồn chính thức; chỉ nhờ người dùng cho phép đúng file khi họ đồng ý |
| Máy không có GPU | Việc tạo ảnh/video chạy trên web; hậu kỳ bằng `studio` vẫn dùng CPU được |
| B-roll lệch mốc câu nói | Đọc lại mốc trong `.srt`, chạy lại `chen-canh` từ video chính gốc với `--tu` đúng |

## Giấy phép

Mẫu quy trình dựa trên `gbro-collage-broll` của tác giả **pyang5166**, giấy phép MIT.
Prompt và video tạo ra còn phụ thuộc điều khoản của dịch vụ web người dùng chọn.
