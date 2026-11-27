---
name: hoat-hinh-ve-tay
description: Dựng hoạt hình nhân vật 2D nét cọ, màu nước bằng ClaudeAnimationBase, nhất là linh vật riêng của shop có cảm xúc và diễn xuất trong video kể chuyện ngắn. Dùng khi người dùng nói "hoạt hình linh vật shop", "nhân vật hoạt hình vẽ tay", "video hoạt hình dễ thương", "cho linh vật diễn cảnh…", "hoạt hình kể chuyện". Không dùng cho sơ đồ, quy trình hoặc bài giải thích bằng hình động; chuyển sang `video-giai-thich`. Không dùng cho video chữ chạy, intro logo hoặc khuyến mãi thiên về chữ; chuyển sang `video-dong-html`.
---

# Hoạt hình vẽ tay cho linh vật shop

ClaudeAnimationBase dựng hoạt hình 2D bằng nét cọ, mảng màu phẳng và đường viền rung nhẹ như vẽ tay.
Công cụ chạy trên máy, không gửi file của người dùng lên web và không cần dịch vụ trả phí.

> **Không dùng Clawd trong video thương mại.** Clawd, nhân vật con cua cam trong bộ mẫu, thuộc Anthropic. Chỉ dùng Clawd để thử nghiệm nội bộ, tuyệt đối không xuất bản hoặc đưa vào video bán hàng của shop.

## Dùng skill nào?

| Người dùng muốn | Skill |
|---|---|
| Linh vật riêng diễn xuất, hoạt hình kể chuyện ngắn | **skill này** |
| Sơ đồ, quy trình, công thức, biểu đồ giải thích | `video-giai-thich` |
| Chữ chạy, giá, ưu đãi, intro logo, quảng cáo động | `video-dong-html` |
| Sửa video quay thật hoặc ảnh thật | `sua-video` |

## Bước 0 - Kiểm tra và cài lần đầu

```powershell
uv run python -m studio cong-cu trang-thai animation-base
```

- Nếu đã sẵn sàng, đi tiếp.
- Nếu chưa cài, báo: "Lần đầu mình cần tải bộ làm hoạt hình, khoảng 3–5 phút. Dung lượng khoảng 40MB; nếu máy chưa có Chrome hoặc Edge có thể tải thêm khoảng 150MB nhé."
- Sau đó tự chạy:

```powershell
uv run python -m studio cong-cu cai animation-base
```

- Công cụ cần Node.js và tự chuẩn bị thư viện, trình duyệt dựng hình, ffmpeg/ffprobe.
- Tên kỹ thuật và dòng lệnh chỉ để mình tự chạy. Không đưa cho người dùng làm.

## 1. Mở dự án và hỏi ý

1. Việc mới: dùng `du-an moi`. Làm tiếp: dùng `du-an xem` và đọc `nhat-ky.md`.
2. Đọc `03-THUONG-HIEU/thuong-hieu.md`. Lấy màu, logo, tính cách và giọng văn của shop.
3. Xem mọi ảnh tham khảo người dùng đưa. Không hỏi lại điều đã thấy rõ.
4. Dùng skill `hoi-y-tuong`. Hỏi bằng lựa chọn bấm được, gợi ý đặt đầu.
5. Hỏi các điểm còn thiếu: kênh đăng, độ dài, cảm xúc chính, câu chuyện, khung hình và nhạc.
6. Hỏi riêng hình dáng linh vật bằng lựa chọn:
   - **Con vật (gợi ý):** dễ tạo cảm xúc và dáng diễn rõ.
   - **Đồ vật nhân hóa:** hợp với nghề hoặc câu chuyện của shop.
   - **Sản phẩm có mắt:** gắn trực tiếp với món đang bán.
   - **Bạn quyết giúp mình:** tự chọn theo thương hiệu.
7. Chốt tên, hình khối, màu, mắt, miệng, tính cách, đạo cụ và điều tuyệt đối không được đổi giữa các cảnh.
8. Tóm tắt bản yêu cầu. Hỏi **"Làm theo bản này" (gợi ý)** hoặc "Sửa vài chỗ".
9. Người dùng duyệt rồi mới lưu bằng `du-an ghi`.

Không đưa SĐT, địa chỉ khách, số tài khoản hoặc dữ liệu "Đỏ" vào tài liệu gửi ra ngoài. Công cụ này chạy offline nhưng vẫn giữ nguyên quy tắc bảo mật của workspace.

## 2. Viết storyboard trước khi viết cảnh

Tạo `STORYBOARD.md` trong bản sao làm việc. Storyboard phải có:

- một câu tóm tắt: linh vật muốn gì, gặp trở ngại gì, kết quả ra sao;
- thế giới, bảng màu nhỏ, ánh sáng và đường chuyển màu xuyên suốt;
- mô-típ lặp lại và được trả lời ở đoạn kết;
- đường cảm xúc từ đầu đến cuối;
- từng cảnh với thời gian bắt đầu–kết thúc, chuyển cảnh, sự kiện, phản ứng và máy quay;
- từng nhịp người xem cần hiểu, có thời gian bắt đầu–kết thúc;
- kết thúc gợi lại mở đầu nhưng đã thay đổi.

Mỗi cảnh phải có một việc xảy ra. Nguyên nhân đi trước, phản ứng đi sau. Không chồng hai ý quan trọng cùng lúc.

Kiểm tra storyboard:

- mỗi cảnh có sự kiện rõ chưa;
- mỗi ý có đủ thời gian để hiểu chưa;
- mọi chỗ nối đều có chuyển cảnh chưa;
- có chữ nào nằm trong hoạt hình không;
- hướng di chuyển và đạo cụ có liền mạch không;
- đoạn kết có đủ thời gian để đọng lại không.

Tóm tắt storyboard bằng lời thường. Hỏi bằng lựa chọn: **"Duyệt storyboard" (gợi ý)** · "Đổi đoạn mở đầu" · "Đổi đoạn kết" · "Sửa câu chuyện". Chỉ dựng sau khi được duyệt.

## 3. Tạo bản sao làm việc

Mỗi video dùng một bản sao riêng. Không sửa bộ gốc trong `05-CONG-CU-THEM/animation-base/`.

```powershell
uv run python -m studio cong-cu ban-sao animation-base <ten-ngan>
```

Lệnh tạo `.cache/animation-work/<ten-ngan>/` gồm `studio.html`, `src/` và `assets/`.
Làm toàn bộ trong bản sao này. Viết cảnh mới trong `src/scenes/` và thêm thẻ `<script>` của cảnh vào `studio.html`.
Không sao chép câu chuyện, bầu trời đêm, ngôi sao hoặc bố cục cảnh từ `src/scenes/demo.js`.

## 4. Thiết kế linh vật riêng

Tạo file mới `src/<ten-linh-vat>.js` trong bản sao. Thêm thẻ `<script>` của file này vào `studio.html` trước file cảnh.

Dùng cấu trúc API của `src/clawd.js` làm khung, nhưng vẽ một nhân vật mới:

- `VIEWS`: ít nhất `front`, `q`, `side`, `qback`, `back` để quay bằng các hình vẽ khóa, không xoay 3D;
- hàm vẽ chính dạng `(x, y, u, options)` với điểm đặt ở mặt đất;
- mắt, miệng, má, màu và phụ kiện thành các phần riêng;
- nhiều trạng thái mắt và miệng để diễn cảm;
- bảng cảm xúc giống cấu trúc `EMO`, mỗi cảm xúc có mặt, màu, độ phản ứng và chuyển động cơ thể;
- hàm tương tự `feel()` cho trạng thái sống và `emotions()` cho đổi cảm xúc có lấy đà, nén–giãn và lắng lại;
- các móc vẽ đạo cụ trên thân hoặc ở đầu tay;
- `boilKey` và `boilSeed()` ổn định cho từng phần để nét không rung sai.

Giữ linh vật đúng mẫu ở mọi cảnh: cùng hình khối, tỉ lệ, màu, số chi, mắt và phụ kiện nhận diện.
Mắt đi trước, cơ thể theo sau, phụ kiện lắng lại cuối. Tránh hai tay cử động giống hệt nhau.

## 5. Quy tắc dựng hình

- Vẽ bằng `paint()` và `inkLine()`. Dùng `wash` cho mảng màu phẳng, nét cọ cho viền.
- Không dùng hình p5 thường như `rect`, `ellipse`, `fill()` trong cảnh.
- Chỉ làm 2D phẳng. Không dùng WEBGL 3D, phối cảnh hộp hoặc phép chiếu 3D.
- Chuyển hướng bằng các hình khóa `front → q → side → qback → back`.
- Không dùng đen hoặc trắng thuần. Chọn bảng màu mềm, tương phản đủ với nền.
- Vật phát sáng dùng `glow()`, không chồng màu vàng mỏng lên nền xanh.
- Chuyển động là hàm thuần theo thời gian. Không giữ trạng thái giữa khung, không dùng `Math.random()`.
- Chuyển động phải có lấy đà, cung, nén–giãn, chậm vào–chậm ra và động tác dư.
- Nhân vật cỡ vừa thường dùng `u` khoảng 20–28; cận cảnh 40–70. Chỉ dùng `u < 12` cho cảnh mở rộng ngắn.
- Mọi cảnh đều có chuyển động sống nhẹ. Mọi chỗ nối đều có chuyển cảnh.

### Không chữ trong hoạt hình

Giữ nguyên quy tắc **không chữ**: không tiêu đề, chú thích, bảng hiệu, nhãn, câu thoại hoặc bong bóng chữ trong cảnh vẽ.
Kể bằng hành động, ánh mắt, đạo cụ và phản ứng. Dấu cảm xúc chỉ là nét vẽ.

Chữ tiếng Việt, logo, nhạc và phụ đề chỉ thêm **sau khi đã render MP4** bằng các lệnh `studio chu`, `studio logo`, `studio nhac`, `studio phu-de`.
Trước khi gọi, xem `--help` của đúng lệnh. Chữ tiếng Việt chỉ dùng Be Vietnam Pro trong `assets/fonts/` hoặc font của `03-THUONG-HIEU/`.

## 6. Khung hình và thời lượng

`src/config.js` của bản hiện tại chỉ có đúng ba khóa: `PROJECT.duration`, `PROJECT.bpm`, `PROJECT.offset`.

- Đổi `PROJECT.duration` theo độ dài đã duyệt.
- Đặt `PROJECT.bpm` theo nhịp chung; có nhạc thì dùng nhịp bài hát.
- Đặt `PROJECT.offset` theo giây của phách đầu nếu cần khớp nhạc.
- Khung mặc định là 1920×1080 trong `src/core.js` và `studio.html`.
- **Không tự bịa `width` hoặc `height` trong `src/config.js`**, vì bản mã nguồn này không đọc hai khóa đó.
- Cần TikTok 9:16 thì dựng bố cục an toàn ở giữa, render bản gốc rồi dùng `studio khung` để tạo 9:16. Xem `studio khung --help` trước khi chạy.

Khung gốc cố định 1920×1080 (`const W = 1920, H = 1080` trong `src/core.js`; `render.mjs` cũng ghim cửa sổ 1920×1080). Đừng sửa hai chỗ này: dựng ngang, đặt nhân vật và hành động trong vùng giữa rộng ~600px, rồi `studio khung --ti-le 9:16 --kieu cat`. Muốn giữ trọn cảnh thì dùng `--kieu nen-mo`.

## 7. Dựng từng cảnh và tự xem

Làm lần lượt từng cảnh. Chặn các tư thế chính trước, rồi mới thêm chuyển động giữa chúng.

Tạo contact sheet trong bản sao:

```powershell
uv run python -m studio cong-cu chay animation-base --trong .cache/animation-work/<ten> node 05-CONG-CU-THEM/animation-base/render.mjs --sheet=0.5,1,1.5,2 --out=out/check/a.jpg
```

Mở `out/check/a.jpg` và thật sự xem ảnh. Kiểm tra câu chuyện có đọc được, linh vật đủ lớn, đúng mẫu, không có chữ, chân chạm đất, đạo cụ chạm tay và chuyển cảnh không bị bật hình.

Với chuyển động quan trọng, dùng `--strip`. Với mặt, tay hoặc điểm tiếp xúc, dùng `--crop` hay `--crop-at`. Chỉ dùng tham số đã có trong phần đầu `render.mjs`; chưa chắc thì xem `--help` của script.

Ít nhất mỗi cảnh có một contact sheet. Mỗi chuyển động và chuyển cảnh chính có một strip. Mỗi khuôn mặt mang ý chính có một crop.

## 8. Giữ máy yếu chạy được

Laptop văn phòng thường không có GPU rời. Màu nước có thể mất vài giây cho mỗi khung, nên báo trước thời gian theo số khung thử; video dài có thể mất nhiều phút.

Mặc định tránh nền màu nước nhiều lớp. Thay bằng mảng màu phẳng `wash`, nét cọ và ít chi tiết nền. Chỉ dùng `fill` màu nước ở vài điểm thật cần.

Trước khi dựng cả video, chạy một đoạn ngắn bằng `--clip --range=0:2` và xem tốc độ thực tế. Nếu WebGL không chạy, thêm `--soft-gl`; cách này chạy được nhưng chậm hơn.

## 9. Render, hậu kỳ và giao bản

Render MP4 trong bản sao:

```powershell
uv run python -m studio cong-cu chay animation-base --trong .cache/animation-work/<ten> node 05-CONG-CU-THEM/animation-base/render.mjs --clip --out=out/video.mp4
```

Chép `out/video.mp4` sang `.cache/nhap/<dự án>/<tên>.mp4`. Sau đó mới thêm chữ, logo, nhạc hoặc phụ đề nếu bản yêu cầu có.

Tự kiểm tra bản cuối:

1. Chạy `thong-tin` để kiểm tra độ dài, khung và âm thanh.
2. Chạy `khung-hinh --kiem-tra`.
3. Mở và xem ảnh `_TONG-HOP.jpg`. Sai thì sửa và dựng lại.
4. Chốt bằng `du-an chot --ten "<nhãn>"`.
5. Ghi các bước chính, tên linh vật, màu, cảm xúc và bản đã giao bằng `du-an ghi`.
6. Mở thư mục `Thành phẩm`: PowerShell dùng `Invoke-Item`; máy Mac dùng `open`.

Giao xong, hỏi bằng lựa chọn bấm được: **"Ưng rồi 👍"** · "Diễn xuất rõ hơn" · "Nền đơn giản hơn" · "Nhịp chậm hơn" · "Chỉnh chỗ khác…". Mỗi lần chỉnh là một bản mới, giữ bản cũ.

## Lỗi thường gặp

| Hiện tượng | Cách xử lý mình tự làm |
|---|---|
| Không tìm thấy Chrome | Chạy lại `cong-cu cai animation-base`; nếu vẫn thiếu thì nhờ người dùng cài Chrome |
| WebGL lỗi hoặc video đen | Dựng lại với `--soft-gl` |
| Máy không có GPU, dựng quá chậm | Tắt nền màu nước, dùng mảng màu phẳng, giảm độ dài hoặc fps; thử `--range` ngắn trước |
| Smart App Control chặn file chưa ký | Không bảo người dùng tắt Smart App Control; cài lại công cụ để dùng ffmpeg đã chuẩn bị, rồi thử lại |
| Diệt virus chặn tải hoặc cài | Giải thích ngắn, thử cài lại; nếu vẫn bị chặn, nhờ người dùng cho phép riêng bộ công cụ trong phần mềm bảo vệ |
| Chữ Permanent Marker không tải được khi offline | Chữ kỹ thuật đó đổi sang font dự phòng, không ảnh hưởng hoạt hình; chữ tiếng Việt hậu kỳ vẫn dùng Be Vietnam Pro |
| Nét đứng yên rung loạn | Thêm `boilSeed()` riêng và ổn định cho từng nền, đạo cụ hoặc nhân vật |
| Mặt đổi cảm xúc bị bật | Dùng `emotions()` hoặc cấu trúc tương đương, không đổi mắt/miệng trực tiếp giữa hai khung |
| Đạo cụ lơ lửng cạnh tay | Gắn vào móc đầu tay và kiểm tra bằng crop |
| Ánh sáng xanh xám, bẩn màu | Dùng `glow()` thay vì phủ màu sáng lên nền tối |
| Dựng một khung quá lâu | Giảm số `fill`, số nét và chi tiết; mục tiêu không quá khoảng 1,5 giây mỗi khung trên máy phù hợp |

## Giấy phép

ClaudeAnimationBase của John Heibel dùng giấy phép MIT. Có thể dùng mã cho sản phẩm thương mại theo giấy phép này.
Riêng Clawd thuộc Anthropic: chỉ thử nghiệm nội bộ, không dùng trong video thương mại hoặc xuất bản của shop.
