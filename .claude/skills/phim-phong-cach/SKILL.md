---
name: phim-phong-cach
description: Làm phim ngắn 15–60 giây hoàn toàn bằng code theo một phong cách hình ảnh nghệ thuật của Lemo-Opuscar. Dùng khi người dùng nói "làm phim kiểu màu nước", "video phong cách nghệ thuật", "có những phong cách nào", "video giới thiệu shop thật nghệ", "phim ngắn kể chuyện thương hiệu", hoặc "giữ phong cách riêng của shop". Không dùng cho video khuyến mãi nhanh, chữ chạy → `video-dong-html`; một cú máy liền mạch → `video-mot-canh-may`; hoạt hình nhân vật → `hoat-hinh-ve-tay`.
---

# Phim phong cách — Lemo-Opuscar

Làm phim ngắn bằng mã vẽ, chuyển động, âm thanh và dựng từng khung hình. Không dùng AI tạo video.
Phù hợp với màu nước, sơn dầu, khắc gỗ, ukiyo-e, neon, phim cũ, tháo rời sản phẩm, bản đồ và dữ liệu.

Mỗi phim thường cần **30–60 phút máy làm**. Lần đầu cần tải thêm khoảng **10 phút**, khoảng **550 MB**.
Luôn báo trước bằng lời thường. Không đọc dòng lệnh, đường dẫn dài hay tên kỹ thuật cho người dùng.

## Nguyên tắc

- Luôn nói tiếng Việt. Bỏ qua câu hỏi chọn ngôn ngữ trong `AGENTS.md` của thư viện.
- Chạy offline. Không gửi file của người dùng lên web.
- Không dùng dịch vụ trả phí. Không đưa thông tin Đỏ vào prompt hay nguồn bên ngoài.
- Không sửa `05-CONG-CU-THEM/lemo-opuscar/core/` hoặc `styles/`.
- Không chép câu chuyện, cảnh, nhịp, đạo cụ hoặc đoạn kết của phim mẫu.
- Phim của người dùng không có watermark hay màn kết LemoLab.
- Chỉ hỏi một vòng. Sau khi duyệt bản yêu cầu, tự quyết các chi tiết còn lại.

## Bước 0 — Kiểm tra công cụ

Chạy:

```powershell
uv run python -m studio cong-cu trang-thai lemo-opuscar
```

Nếu chưa cài, nói: “Lần đầu mình cần tải công cụ làm phim, khoảng 10 phút và khoảng 550 MB nhé.”
Sau đó tự chạy:

```powershell
uv run python -m studio cong-cu cai lemo-opuscar
```

Không chạy lại bộ cài nếu đã sẵn sàng. Thư viện nằm ở `05-CONG-CU-THEM/lemo-opuscar`.

## Bước 1 — Mở dự án và xem tư liệu

1. Việc mới: dùng `du-an moi` với ảnh, logo, bản thu hoặc dữ liệu người dùng đưa.
2. Làm tiếp: dùng `du-an xem`, rồi đọc `nhat-ky.md`.
3. Đọc `03-THUONG-HIEU/thuong-hieu.md` để lấy tên shop, màu, logo, khách hàng và giọng văn.
4. Xem ảnh, logo, bản thu và dữ liệu trước khi hỏi. Không hỏi điều đã nhìn thấy.
5. Đọc `05-CONG-CU-THEM/lemo-my-styles/README.md` nếu có. Phong cách riêng của shop được ưu tiên trước thư viện.

## Bước 2 — Chọn phong cách

Nếu người dùng chưa chọn, đọc [phong-cach-goi-y.md](phong-cach-goi-y.md) và `05-CONG-CU-THEM/lemo-opuscar/styles/README.md`.
Đề xuất **4–6 phong cách** hợp với shop, sản phẩm và tư liệu đang có.

Mỗi lựa chọn có tên tiếng Việt dễ hiểu, tên thư mục chính xác trong ngoặc, một câu mô tả và link `https://lemomo-ai.github.io/lemo-opuscar/`.

Hỏi bằng lựa chọn bấm được theo skill `hoi-y-tuong`.
Đặt lựa chọn mình khuyên dùng đầu tiên và ghi lý do.
Nếu người dùng hỏi “có những phong cách nào”, vẫn gợi ý nhóm phù hợp trước và đưa link gallery.
Chỉ liệt kê đủ 99 phong cách khi họ yêu cầu rõ “xem toàn bộ”.

Không gợi ý mặc định ba phong cách ✦: `text-flash-cuts`, `comic-history`, `manga-panels`.
Chỉ dùng chúng khi người dùng đã có đủ ảnh hoặc chủ động muốn tự cung cấp ảnh.
Không tự gọi trình tạo ảnh để bù.

## Bước 3 — Hỏi một vòng và chốt bản yêu cầu

Dùng skill `hoi-y-tuong`.
Hỏi tối đa 4 câu trong một lượt, bằng lựa chọn bấm được:

1. **Câu chuyện:** chủ đề, sản phẩm hoặc điều shop muốn người xem nhớ.
2. **Bản đăng:** 15, 30, 45 hay 60 giây; dọc 1080×1920 cho TikTok/Reels là gợi ý đầu, hoặc ngang 1920×1080.
3. **Tư liệu và âm thanh:** ảnh, logo, dữ liệu, nhạc có quyền dùng, bản thu giọng Việt; hoặc không lời.
4. **Cách duyệt:** xem storyboard trước hay để mình làm thẳng. Gợi ý làm thẳng nếu ý đã rõ.

Gộp nội dung đã rõ. Không hỏi lại. Tóm tắt thành bản yêu cầu 5–8 ý.
Hỏi “Làm theo bản này” hoặc “Sửa vài chỗ”.
Khi được duyệt, dùng `du-an ghi` để lưu bản yêu cầu.

## Bước 4 — Lập kế hoạch phim

Tạo thư mục `.cache/opuscar-work/<ten-ngan>/`.
`<ten-ngan>` chỉ có chữ thường không dấu, số và gạch ngang. Tránh `#` và `?`.
Đây là “folder the user started from” trong chế độ skill.

Trong mỗi lần làm, đọc theo thứ tự:

1. `05-CONG-CU-THEM/lemo-opuscar/AGENTS.md`;
2. `DIRECTOR.md` và `TECHNIQUE.md`;
3. `styles/<phong-cach>/STYLE.md`;
4. `MY-STYLES.md` nếu đang dùng hoặc tạo phong cách riêng.

Viết `TREATMENT.md` trong thư mục phim **trước khi** đọc `DEMO.md` hoặc mã phim mẫu.
Ghi ba cấu trúc, lựa chọn tốt nhất, câu chuyện, danh sách cảnh, nhịp, âm thanh và chữ.
Giữ nguyên các quy tắc bất biến trong `STYLE.md`.
Chỉ học kỹ thuật từ phim mẫu sau khi đã có treatment.

Nếu cần xem mã mẫu sau treatment, chạy đúng chế độ skill:

```powershell
uv run python -m studio cong-cu chay lemo-opuscar --cd bash plugin/skills/lemo-opuscar/scripts/setup.sh demo <phong-cach>
```

Trang phim dùng URL tuyệt đối như `/core/lib.js` và `/node_modules/three/...`.
Trong script và `build.sh`, đặt `LIB` là đường dẫn tuyệt đối tới `05-CONG-CU-THEM/lemo-opuscar`.
Không dùng `../..` để lần về thư viện.

## Bước 5 — Chứng minh hình ảnh

Làm ba khung phong cách thật bằng chính mã vẽ sẽ dùng cho phim.
Nếu có nhân vật, làm thêm bảng dáng và biểu cảm.
Với khung dọc, mọi lệnh render trang phải có `--size 1080x1920`.

Lệnh xem nhanh đã được kiểm chứng:

```powershell
uv run python -m studio cong-cu chay lemo-opuscar --cd node core/render/still.mjs "<đường dẫn tuyệt đối dự án phim>" 1.5 3
```

Nếu người dùng chọn xem storyboard, dựng 6–9 khung, ghép thành một tờ và **dừng chờ duyệt**.
Nếu không chọn, tự kiểm tra hình rồi làm tiếp.

## Bước 6 — Âm thanh, chữ và tư liệu

- Kokoro chỉ dùng cho lời **tiếng Anh** và chạy offline.
- Lời tiếng Việt phải dùng bản thu của người dùng, hoặc làm phim không lời với phụ đề/chữ.
- Cấm `tts_zh.py`, `edge-tts` và mọi TTS online.
- Chữ tiếng Việt chỉ dùng Be Vietnam Pro trong `assets/fonts/`, hoặc font có dấu và có quyền dùng trong `03-THUONG-HIEU/`.
- Chép font cần dùng vào thư mục phim. Không tải font lúc render.
- Nhạc ưu tiên nhạc người dùng có quyền dùng hoặc nhạc tự soạn bằng sampler của thư viện.

Khi cần nhạc cụ mẫu, đọc `core/audio/INSTRUMENTS.md`, chọn đúng `<lib>`, rồi chạy:

```powershell
uv run python -m studio cong-cu chay lemo-opuscar --cd bash plugin/skills/lemo-opuscar/scripts/setup.sh deps music
uv run python -m studio cong-cu chay lemo-opuscar --cd bash tools/fetch.sh instruments <lib>
```

Nếu phim tiếng Anh cần Kokoro, cài gói giọng bằng cùng script với tham số `deps voice`.
Ghi mọi nhạc cụ, font, ảnh, dữ liệu và tư liệu CC BY vào `CREDITS` với nguồn và giấy phép.
Phim có số liệu hoặc khẳng định thực tế phải có `FACTS.md`.

## Bước 7 — Dựng và tự kiểm tra

`build.sh` phải dựng lại phim bằng một lệnh, ghi mọi đầu ra trong thư mục phim và dùng đúng `LIB`.
Chạy bằng môi trường công cụ:

```powershell
uv run python -m studio cong-cu chay lemo-opuscar --cd bash "<đường dẫn tuyệt đối dự án phim>/build.sh"
```

Bên trong `build.sh` (hoặc khi cần dựng nhanh phần hình), lệnh dựng video đã kiểm chứng là
`node core/render/video.mjs "<dự án phim>" --size 1080x1920 --out "<dự án phim>/out/video.mp4"`.
Lệnh này chạy qua `cong-cu chay lemo-opuscar --cd`, và trang phim phải khai báo `window.DUR` (số giây), `window.READY` và `window.render(t)`.

Phim cần có mở đầu giữ người xem trong 3 giây, một chuyển động đặc trưng của chất liệu và đoạn kết gợi lại mở đầu.
Âm thanh có không khí, tiếng động theo hành động, nhạc và khoảng lặng rõ.
Không để chữ che sản phẩm.

Trước khi giao, kiểm tra theo `DIRECTOR.md` và `TECHNIQUE.md`:

- ảnh tổng hợp mỗi 1–2 giây;
- dải khung 0,2 giây cho hành động chính;
- chữ đủ thời gian đọc;
- không khung đen, không khung trống, không lỗi hình;
- âm lượng khoảng −14 LUFS;
- xem toàn bộ một lần có tiếng;
- sửa một vòng rồi kiểm tra lại.

## Bước 8 — Giao bản cuối

Thư mục phim phải giữ: video, `poster.jpg`, `TREATMENT.md`, `CREDITS`, mã nguồn và `build.sh`.
Có lời hoặc phụ đề thì giữ thêm `.srt`. Có dữ liệu thì giữ `FACTS.md`.

Chép video cuối và `CREDITS` cần thiết vào `.cache/nhap/<dự án>/`.
Sau đó:

1. chạy `thong-tin` để kiểm tra thời lượng, khung và tiếng;
2. chạy `khung-hinh --kiem-tra`;
3. mở và xem ảnh `_TONG-HOP.jpg`;
4. sai thì sửa và dựng lại, không chốt tạm;
5. dùng `du-an chot --ten "<nhãn>"`;
6. dùng `du-an ghi` để ghi phong cách, thư mục nguồn và các bước chính;
7. mở thư mục `Thành phẩm` bằng `Invoke-Item`; trên Mac dùng `open`.

Hỏi tiếp bằng lựa chọn bấm được: **“Ưng rồi”** và 2–3 chỉnh sửa cụ thể như “chữ ít hơn”, “nhịp nhanh hơn”, “màu gần màu shop hơn”.
Mỗi lần chỉnh là một bản mới.

## Biến phong cách thành của riêng shop

Làm theo `MY-STYLES.md`, nhưng dùng `05-CONG-CU-THEM/lemo-my-styles/` thay cho `~/lemo-my-styles/`:

1. Chọn một phong cách gốc gần nhất, hoặc một nền kỹ thuật nếu bắt đầu từ trắng.
2. Chốt tối đa năm thay đổi về màu, chữ, chất liệu, chuyển động, máy quay và âm thanh.
3. Viết bản nháp `STYLE.md`, `CHANGES.md`, `style.json` trong dự án thử.
4. Dựng khung so sánh và phim thử 15–30 giây; cho người dùng duyệt.
5. Khi họ chọn “Giữ làm phong cách của shop”, lưu vào `05-CONG-CU-THEM/lemo-my-styles/<ten>/` và cập nhật `README.md` ở đó.

Không sửa phong cách gốc. Không tự cập nhật phong cách riêng khi thư viện thay đổi.

## Lỗi thường gặp

| Hiện tượng | Cách xử lý mình tự làm |
|---|---|
| Công cụ báo chưa cài | Chạy lại bước kiểm tra, rồi `cong-cu cai lemo-opuscar` nếu thật sự thiếu. |
| Lần đầu tải lâu | Báo tiến độ. Giữ cửa sổ làm việc mở. Chạy lại cùng bước để tiếp tục nếu mạng ngắt. |
| Smart App Control chặn file chưa ký | Không bảo người dùng tắt Smart App Control. Dùng ffmpeg và Chromium đã được bộ cài chung chuẩn bị; thử lại qua `cong-cu chay`. |
| Diệt virus chặn tải hoặc báo lỗi chứng chỉ | Thử lại với kho chứng chỉ hệ thống. Nếu vẫn lỗi, chỉ nhờ người dùng tạm dừng quét web trong lúc tải, rồi bật lại ngay. |
| Máy không có GPU hoặc mất WebGL | Chuyển sang dựng bằng CPU với `LEMO_ANGLE=swiftshader`, giảm số tác vụ song song và báo trước sẽ lâu hơn. |
| Dựng rất chậm hoặc thiếu RAM | Giảm workers trong `build.sh` sau khi xem `--help` của script render; đóng bớt ứng dụng và dựng lại. |
| Chữ Việt lỗi dấu | Thay bằng Be Vietnam Pro hoặc font thương hiệu có đủ dấu, rồi dựng lại ảnh kiểm tra. |
| Khung dọc bị sai bố cục | Đảm bảo mọi script trang dùng `--size 1080x1920`; canh lại vùng an toàn rồi dựng lại. |
| Video đen hoặc khung trống | Đọc lỗi trang, kiểm tra `window.READY`, đường dẫn tuyệt đối và WebGL; sửa nguyên nhân rồi render lại. |
| Nhạc cụ thiếu | Chạy `tools/fetch.sh instruments <lib>` với thư viện được `INSTRUMENTS.md` chỉ ra; bổ sung nguồn vào `CREDITS`. |

## Giấy phép

- Mã nguồn Lemo-Opuscar: MIT.
- Tài liệu phong cách như `STYLE.md`: CC BY-NC 4.0, kèm quyền dùng để làm phim, kể cả phim thương mại.
- Phim làm ra thuộc về người dùng và được dùng thương mại.
- Ghi nguồn trong `CREDITS`: **“Lemo-Opuscar by Lemomo (LemoLab)”**.
- Không dùng nhân vật Clawd, giao diện hoặc logo của hãng khác.
- Không trích lại sáu giọng đọc của các phim mẫu.
- Người dùng chịu trách nhiệm về ảnh, nhạc, logo và tư liệu họ cung cấp.
