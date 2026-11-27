---
name: video-mot-canh-may
description: Dựng video ra mắt hoặc giới thiệu sản phẩm, app, website và tính năng theo kiểu liền một cú máy, các cảnh nối bằng chính vật thể đang chuyển động, không giống slide; cũng dựng lại giao diện từ ảnh chụp màn hình thành video demo. Dùng khi người dùng nói "video ra mắt sản phẩm liền mạch", "video giới thiệu app", "video demo tính năng từ ảnh chụp màn hình", "video động đừng giống slide", "một cú máy". Không dùng cho chữ chạy hoặc khuyến mãi nhanh 8–10 giây, chuyển sang `video-dong-html`; không dùng cho phim nghệ thuật, chuyển sang `phim-phong-cach`.
---

# Video một cảnh máy bằng onetake

onetake dựng một HTML có máy quay, vật thể và giao diện nối thành một dòng chuyển động. Công cụ chạy offline. Mình tự chạy mọi lệnh; không đưa lệnh, đường dẫn dài hoặc lỗi kỹ thuật cho người dùng. Việc lâu hơn 30 giây phải báo trước thời gian ước tính.

## Chọn đúng skill

| Người dùng muốn | Dùng |
|---|---|
| Ra mắt sản phẩm/app/tính năng, liền mạch, một cú máy | Skill này |
| Dựng lại giao diện từ ảnh chụp để demo thao tác | Skill này |
| Chữ chạy, intro logo, giảm giá nhanh 8–10 giây | `video-dong-html` |
| Phim có phong cách nghệ thuật | `phim-phong-cach` |
| Sửa video quay thật, cắt ghép đơn giản | `sua-video` |

## Bước 0 — Kiểm tra công cụ

Luôn chạy:

```powershell
uv run python -m studio cong-cu trang-thai onetake
```

Nếu chưa cài, nói: “Lần đầu mình cần tải bộ dựng video, khoảng 5–10 phút và khoảng 500 MB nhé.” Sau đó tự chạy:

```powershell
uv run python -m studio cong-cu cai onetake
```

## Bước 1 — Mở dự án, xem tư liệu

```powershell
uv run python -m studio du-an moi "<Tên dự án>" [file…] [--lay-hop-thu]
uv run python -m studio du-an xem "<dự án>"
```

- Việc mới dùng `du-an moi`; việc đang làm dùng `du-an xem` rồi đọc `nhat-ky.md`.
- Đọc `03-THUONG-HIEU/thuong-hieu.md`; lấy màu, logo và giọng văn nếu đã có.
- Dùng skill `hoi-y-tuong`. Sau khi người dùng duyệt, ghi bản yêu cầu bằng `du-an ghi`.
- Không sửa/xóa file gốc. Làm trong `.cache/onetake-work/<tên-ngắn>/`.
- Mọi video nháp ghi vào `.cache/nhap/<dự án>/`.

Nếu có video mẫu, phân tích trước khi nghĩ ý tưởng:

```powershell
uv run python -m studio cong-cu chay onetake python 05-CONG-CU-THEM/onetake/scripts/analyze_ref.py "<video-mẫu>" --out ".cache/onetake-work/<tên-ngắn>/phan-tich"
```

Đọc `energy.txt`, `summary.json`, `sheet_*.png`, `frame_*.png`. Ghi lại đoạn đứng yên, cụm chuyển động mạnh, số lần cắt, nhịp nghỉ, tỷ lệ vật thể và chuyển động nhanh hay mềm. Chỉ học cách làm; không chép nội dung, hình, nhạc hoặc thương hiệu.

## Bước 2 — Ba ý tưởng trung tâm

Dùng `hoi-y-tuong` để đề xuất đúng ba hướng khác nhau ở **ý tưởng hình ảnh**, không phải ba bản thay màu. Mỗi hướng nêu:

- khung mở đầu;
- vật thể hoặc chuyển động xuyên suốt;
- thứ sống sót qua mỗi lần đổi nhịp;
- màu, mặt sân, cách máy quay;
- điều hướng đó loại bỏ.

Ví dụ: một chấm biến thành mọi tính năng; máy quay lao qua nhiều tầng giao diện; một chuỗi phản ứng. Hỏi bằng lựa chọn bấm được, gợi ý đặt đầu và có “Bạn quyết giúp mình”. Chốt bản yêu cầu 5–8 ý rồi `du-an ghi`.

## Bước 3 — Bảng nhịp và đường nối

Viết: `thời gian · nhịp/cảnh · cái gì chuyển động · cái gì đứng yên · cái gì sống sót sang cảnh sau`.

- Cảnh ngắn nhất và dài nhất chênh ít nhất 4 lần.
- Có ít nhất một đoạn hình và âm gần như đứng yên.
- Mỗi ranh giới ghi rõ vật thể còn sống và nơi nó đi tới.
- Dùng vật thể, con trỏ, khung chứa hoặc máy quay để nối cảnh; phải thấy nguyên nhân gây phản ứng.
- Không đổi toàn cảnh bằng `display:none`. Cắt trần chỉ dành cho cụm nhấn hoặc thẻ kết.
- Không dùng hạt, pháo giấy, lấp lánh mẫu. Không mặc định sao chép câu chuyện của mẫu.

## Bước 4 — Tạo một `comp.html`

Chép vào `.cache/onetake-work/<tên-ngắn>/`:

- `05-CONG-CU-THEM/onetake/templates/comp.html` → `comp.html`;
- `05-CONG-CU-THEM/onetake/lib/motion.js` → `motion.js`.

Giữ `<script src="motion.js"></script>`; `motion.js` nằm cạnh `comp.html`. Nếu dựng lại app/web, chép `05-CONG-CU-THEM/onetake/lib/ui_kit.js` → `ui_kit.js` và nạp trước mã bố cục. Chép ảnh, logo, âm thanh vào thư mục làm việc; không trỏ ngược về thư mục cài.

Chép font cần dùng từ `assets/fonts/` vào `fonts/`. Chỉ dùng Be Vietnam Pro hoặc font riêng trong `03-THUONG-HIEU/`:

```css
@font-face{font-family:"BeVN";src:url("./fonts/BeVietnamPro-Regular.ttf") format("truetype");font-weight:400}
@font-face{font-family:"BeVN";src:url("./fonts/BeVietnamPro-SemiBold.ttf") format("truetype");font-weight:600}
body{font-family:"BeVN",sans-serif}
```

Giao thức bắt buộc:

- `window.__seek(t)` đặt toàn bộ khung ở giây `t`; `window.__ready` đợi font/ảnh; `window.__meta` ghi `dur`, `fps`, rộng, cao.
- Nên có `window.__track`, `window.__motion`, `__meta.inFrame` để kiểm tra điểm nối, nhòe và vật thể khỏi khung.
- Cùng một `t` luôn ra cùng một hình. Không dùng `Math.random()`, `Date.now()`, CSS animation hoặc `setTimeout`.
- Dùng chuyển động từ `window.OM`; không tự dùng một đường cong mềm cho mọi cảnh.
- Demo giao diện chỉ dựng các trạng thái cần thấy; mọi chữ nằm trong bảng dữ liệu; con trỏ chạm đúng tâm nút.
- Không đưa tên tài khoản, mã truy cập, SĐT/địa chỉ khách hoặc dữ liệu “Đỏ” vào giao diện.

## Bước 5 — Kiểm tra HTML trước khi render

```powershell
uv run python -m studio cong-cu chay onetake python 05-CONG-CU-THEM/onetake/scripts/probe.py ".cache/onetake-work/<tên-ngắn>/comp.html" --out ".cache/onetake-work/<tên-ngắn>/probe"
uv run python -m studio cong-cu chay onetake python 05-CONG-CU-THEM/onetake/scripts/stills.py ".cache/onetake-work/<tên-ngắn>/comp.html" --times 0.7,2.4,3.8,6.2,9.9,12.7 --out ".cache/onetake-work/<tên-ngắn>/stills.png"
```

Đổi `--times` theo bảng nhịp. Điểm nối phải ≥ 0,50; sửa mọi ranh giới `bare` không thuộc cụm nhấn/thẻ kết. Tự mở `stills.png`, xem chữ, logo, khoảng trống, khung an toàn và dấu tiếng Việt.

## Bước 6 — Render nháp 1080p30

```powershell
uv run python -m studio cong-cu chay onetake python 05-CONG-CU-THEM/onetake/scripts/render.py ".cache/onetake-work/<tên-ngắn>/comp.html" --out ".cache/nhap/<dự án>/<tên>.mp4"
```

Nếu đã có bản phối, thêm `--sfx ".cache/onetake-work/<tên-ngắn>/am-thanh.wav"`. Giữ nhòe chuyển động mặc định. Báo trước khoảng 5–15 phút trên máy văn phòng nếu chưa có ước tính tốt hơn.

Với TikTok/Reels, đặt CSS, vùng vẽ và `window.__meta` là 1080×1920; thêm `--width 1080 --height 1920` vào `stills.py`, `probe.py` và `render.py`:

```powershell
uv run python -m studio cong-cu chay onetake python 05-CONG-CU-THEM/onetake/scripts/render.py ".cache/onetake-work/<tên-ngắn>/comp.html" --out ".cache/nhap/<dự án>/<tên>.mp4" --width 1080 --height 1920
```

Không render 4K60 mặc định. Chỉ sau khi người dùng duyệt và xin “bản nét nhất” mới thêm `--final`. Với bản dọc vẫn giữ `--width 1080 --height 1920`; `--final` tăng gấp đôi và đổi sang 60 hình/giây.

## Bước 7 — Âm thanh và giọng đọc

- Dùng ít chất liệu, cùng một không gian và có đoạn nghỉ; không đặt một tiếng “bíp” cho mọi chuyển động.
- Chỉ dùng nhạc không bản quyền hoặc nhạc người dùng có quyền. Không tự tải nhạc nổi tiếng.
- Kokoro không có tiếng Việt: không dùng `vo_tools.py tts` cho tiếng Việt. Mặc định không lồng tiếng.
- Nếu có giọng thật, dùng file người dùng đưa. Chỉ dùng `vo_tools.py words`, `plan`, `subs` khi đã có từng câu `t1.wav`, `t2.wav` và cần căn mốc/phụ đề.
- Với tham số khác, xem `--help` của script. Chuẩn âm/ghép nhạc/giọng bằng lệnh `studio` phù hợp sau khi xem `--help`.

## Bước 8 — Bắt buộc kiểm tra rồi mới cho xem

```powershell
uv run python -m studio cong-cu chay onetake python 05-CONG-CU-THEM/onetake/scripts/verify_promo.py ".cache/nhap/<dự án>/<tên>.mp4" --comp ".cache/onetake-work/<tên-ngắn>/comp.html" --shots <các-mốc-cách-nhau-bằng-dấu-phẩy>
```

Nếu có mẫu, thêm `--ref "<video-mẫu>"`. Phải thấy `VERDICT: PASS`; nếu FAIL thì tự sửa và dựng lại. Với video dọc, do `verify_promo.py` chưa nhận kích thước cho phần đọc HTML: chạy `probe.py --width 1080 --height 1920` riêng và đạt ≥ 0,50, rồi chạy `verify_promo.py` không có `--comp` để kiểm tra video.

```powershell
uv run python -m studio thong-tin ".cache/nhap/<dự án>/<tên>.mp4" --du-an "<dự án>"
uv run python -m studio khung-hinh ".cache/nhap/<dự án>/<tên>.mp4" --du-an "<dự án>" --kiem-tra
```

Tự mở `_TONG-HOP.jpg`; kiểm tra thời lượng, khung, chữ, dấu, logo và màn đen.

## Bước 9 — Chốt và hỏi tiếp

```powershell
uv run python -m studio du-an chot "<dự án>" ".cache/nhap/<dự án>/<tên>.mp4" --ten "<nhãn dễ hiểu>"
uv run python -m studio du-an ghi "<dự án>" "Đã dựng video một cảnh máy: ý tưởng, nhịp, vật thể nối cảnh, khung, âm thanh và kết quả kiểm tra."
```

Mở `Thành phẩm` bằng PowerShell `Invoke-Item`; Mac dùng `open`. Hỏi bằng lựa chọn: “Ưng rồi 👍” · “Máy quay nhẹ hơn” · “Nhịp đầu nhanh hơn” · “Chữ/nút rõ hơn”. Mỗi lần chỉnh là bản mới, không ghi đè.

## Lỗi thường gặp

| Hiện tượng | Cách xử lý mình tự làm |
|---|---|
| Giống slide / nhịp đều | Thêm vật thể sống qua ranh giới; cảnh dài-ngắn lệch ≥ 4×; sửa `bare` bằng `probe.py` |
| Chuyển động nhanh thành nhiều bản sao | Giữ nhòe mặc định; khai báo `window.__motion`; không thay bằng nhòe CSS |
| Máy quay làm mất vật thể | Khai báo `inFrame`, trả hộp màn hình trong `__track`, cho máy quay tới điểm hạ sớm |
| Video đen / ảnh không hiện | Sửa đường dẫn tương đối; chép tài nguyên vào thư mục làm việc; đợi ảnh trong `__seek` |
| Chữ lỗi dấu / nhảy vị trí | Dùng Be Vietnam Pro cục bộ; đợi `document.fonts.ready`; đo chữ sau khi font tải |
| `VERDICT: FAIL` | Sửa đúng chân kiểm tra bị lỗi, render và kiểm tra lại |
| Dựng quá lâu / không có GPU | Giữ 1080p30, ưu tiên 2D, bỏ `--gpu`, đóng bớt ứng dụng; không vội dựng 4K60 |
| Smart App Control chặn file chưa ký | Không tắt Smart App Control; thử lại bộ cài chung; báo người quản lý file bị chặn |
| Diệt virus chặn tải | Nhờ cho phép đúng thư mục workspace rồi thử lại; không tự tắt bảo vệ toàn máy |
| Lần đầu tải bị ngắt | Chạy lại `cong-cu cai onetake`; chỉ dùng `--cai-lai` khi bộ cài hỏng rõ ràng |

## An toàn và giấy phép

Chạy offline; không dùng dịch vụ trả phí, TTS online hoặc gửi file lên web. Không đưa dữ liệu “Đỏ” ra ngoài. Chỉ dùng nhạc/ảnh/logo có quyền. onetake dùng PolyForm Noncommercial 1.0.0; người quản lý workspace đã chấp nhận và tự chịu trách nhiệm, nên không chặn hay hỏi mục đích thương mại. Không chép mã nguồn onetake ra ngoài thư mục làm việc của video.
