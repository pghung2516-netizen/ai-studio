# Vùng an toàn 9:16 (1080×1920), Đối chiếu `studio` & Nguồn nhạc hợp pháp cho bán hàng

> Tài liệu chuẩn kỹ thuật cho **TTOMORROW STUDIO** (cập nhật theo thông số nền tảng 2025–2026), giúp chữ, phụ đề và logo không bị giao diện TikTok / Reels / Shorts che mất, đồng thời chọn đúng nguồn nhạc không dính bản quyền khi làm video bán hàng.

---

## 1. Vùng an toàn (Safe Zones) khung dọc 1080×1920 (2025–2026)

Khi đăng video dọc chuẩn **1080 × 1920 px (tỷ lệ 9:16)**, mỗi ứng dụng sẽ phủ giao diện (thanh tìm kiếm, tên tài khoản, mô tả/caption, giỏ hàng, nút CTA, cột nút Thả tim / Bình luận / Lưu / Chia sẻ) trực tiếp lên hình video.

### 1.1. Bảng thông số vùng bị giao diện che theo từng nền tảng (khung 1080×1920)

| Nền tảng (2025–2026) | Lề trên bị che | Lề dưới bị che | Lề trái bị che | Lề phải bị che | Giao diện phủ lên gồm những gì? |
|---|---|---|---|---|---|
| **TikTok (Organic — đăng thường)** | **~154–240 px** (8–12,5%) | **~422–480 px** (22–25%, tăng thêm nếu caption dài) | **~65–120 px** (6–11%) | **~140–180 px** (13–17%, tập trung nửa dưới) | Trên: tab *Đang follow / Dành cho bạn*, tìm kiếm. Dưới: tên kênh, mô tả, tên nhạc. Phải: ảnh đại diện, Tim, Bình luận, Lưu, Chia sẻ. |
| **TikTok Ads / TikTok Shop** *(chuẩn template chính thức TikTok)* | **240 px** (12,5%) | **660 px** (34,4%, tối thiểu — cao hơn nếu caption > 4 dòng) | **120 px** (11,1%) | **180 px** (16,7% ở vùng nút nửa dưới; 120 px phần trên) | Ngoài giao diện thường còn thêm **thẻ giỏ hàng màu cam / Anchor card** và **nút CTA quảng cáo** đẩy vùng che dưới lên rất cao. |
| **Instagram Reels** *(và Facebook Reels tương tự)* | **~230–269 px** (12–14%) | **~614–672 px** (32–35%) | **~65 px** (6%) | **~120–150 px** (11–14%) | Dưới là vùng nặng nhất: tên kênh, nút Theo dõi, mô tả nhiều dòng, thanh âm thanh, nút CTA quảng cáo. |
| **YouTube Shorts** | **~173–288 px** (9–15%) | **~384–672 px** (20–35% tùy độ dài tiêu đề & nút) | **~48–65 px** (4,5–6%) | **~130–192 px** (12–17,8%) | Trên: nút Tìm kiếm, menu 3 chấm, thanh trạng thái. Phải: cột nút tròn lớn (Like, Dislike, Comment, Share, Remix) kèm chữ nhãn nên rộng nhất. |
| **Vùng an toàn chung (Universal Safe Core — đăng 1 file cho cả 3 kênh)** | **Giữ trống 288 px** (15%) | **Giữ trống 672 px** (35%) | **Giữ trống 120 px** (11%) *(tối thiểu 65 px)* | **Giữ trống 200–300 px** (18,5–27,8% ở nửa dưới) | Khung lõi an toàn tuyệt đối cho chữ/CTA/phụ đề khi đăng chéo cả TikTok Shop + Reels + Shorts mà không sửa lại. |

> **Ghi chú:** Con số thực tế trên từng điện thoại có thể lệch nhẹ ±20–40 px tùy tỷ lệ màn hình (19.5:9 vs 20:9), kích cỡ chữ hệ thống và độ dài caption người dùng gõ. Với TikTok Ads, TikTok khuyến nghị luôn kiểm tra lại trên công cụ xem trước (*Preview*) của Ads Manager và tải bộ template PNG/PSD chính thức từ TikTok Business Help Center.

### 1.2. Sơ đồ tọa độ khung an toàn chung trên 1080×1920

```text
y = 0      ┌──────────────────────────────────────────────┐
           │      VÙNG TRÊN BỊ CHE (0 → 288 px | 15%)     │  ← Tai thỏ, tab, tìm kiếm
y = 288    ├────┬────────────────────────────────┬────────┤
           │    │                                │        │
           │    │     VÙNG AN TOÀN LÕI           │  CỘT   │
           │LỀ  │   (Safe Core cho Hook,         │  NÚT   │
           │TRÁI│    nhãn, mặt người, sản phẩm,  │  PHẢI  │
           │65– │    phụ đề, CTA)                │ 180–   │
           │120 │                                │ 200 px │
           │px  │   X: 120 → 880 px (rộng 760px) │ (tới   │
           │    │   (siêu chặt: 120 → 780 px)    │ 300px  │
           │    │   Y: 288 → 1248 px (cao 960px) │ góc    │
           │    │                                │ dưới)  │
y = 1248   ├────┴────────────────────────────────┴────────┤
           │                                              │
           │      VÙNG DƯỚI BỊ CHE (1248 → 1920 px | 35%) │  ← Tên kênh, caption, nhạc,
           │      (chiều cao 672 px tính từ đáy)          │    giỏ hàng TikTok Shop, CTA
y = 1920   └──────────────────────────────────────────────┘
          x=0  x=120                           x=880   x=1080
```

---

## 2. Đối chiếu trực tiếp với `studio` hiện tại (khung 1080×1920)

*(Phần này chỉ đọc mã nguồn `studio/video.py`, `studio/image.py`, `studio/subtitle.py` để tính toán tọa độ thực tế và đề xuất con số — **không** chỉnh sửa code.)*

### 2.1. Cách `studio` đang tính tọa độ hiện nay

1. **Chèn chữ — `studio/video.py` (`lenh_chu`, dòng 296–310) & `studio/image.py` (`toa_do`, dòng 136–144):**
   - Lề duy nhất cho cả 4 cạnh: `le = int(min(info.rong, info.cao) * 0.06)`.
   - Trên khung `1080 × 1920`: `min(1080, 1920) = 1080` → **`le = 64 px`** (chỉ bằng **3,3%** chiều cao 1920 px và **5,9%** chiều rộng 1080 px).
   - Bề rộng tối đa khối chữ (`_anh_chu_tam`, dòng 290): `rong_toi_da = int(1080 * 0.88) = 950 px` → khi căn giữa dòng dài, mỗi bên chỉ còn **`65 px`** (cạnh phải tới `x = 1015 px`).
   - Cỡ chữ mặc định (`dòng 288`): `nho = 48 px`, `vua = 70 px`, `lon = 97 px`. Một hộp chữ 1 dòng cỡ `vua` có nền (`pad = 0.45 * co`) cao xấp xỉ **~160 px**; 1 dòng cỡ `lon` cao xấp xỉ **~220 px**.
2. **Video từ ảnh có chữ — `studio/video.py` (`lenh_anh_thanh_video`, dòng 410):**
   - Dùng `le = int(min(w, h) * 0.08)` → trên `1080 × 1920`, **`le = 86 px`** (chỉ bằng **4,5%** chiều cao).
3. **Chèn logo — `studio/video.py` (`lenh_logo`, dòng 256):**
   - Dùng `le = int(min(info.rong, info.cao) * 0.03)` → trên `1080 × 1920`, **`le = 32 px`** (chỉ **1,7%** chiều cao).
4. **Đốt phụ đề — `studio/subtitle.py` (`dot_phu_de`, dòng 126–148):**
   - Với video dọc (`doc = info.cao > info.rong`):
     * `FontSize`: `nho = 12`, `vua = 15`, `lon = 19` (tính trong hệ tọa độ ảo của libass).
     * `MarginV = 70` (với `--vi-tri duoi`, `Alignment = 2`), `MarginV = 40` (với `--vi-tri tren`, `Alignment = 8`), `MarginV = 0` (`--vi-tri giua`, `Alignment = 5`).
     * `MarginL = 20`, `MarginR = 20`.
   - Khi FFmpeg dùng bộ lọc `subtitles=sub.srt` chuyển `.srt` sang ASS mặc định, hệ tọa độ ảo của libass là **`PlayResX = 384`, `PlayResY = 288`**:
     * Tỷ lệ quy đổi trục dọc: `1920 / 288 = 6,667 px` cho mỗi đơn vị `MarginV`.
     * Tỷ lệ quy đổi trục ngang (khi `PlayResX = 384`): `1080 / 384 = 2,8125 px` cho mỗi đơn vị `MarginL/R`. *(Lưu ý: một số bản dựng libass không cố định `PlayResX=384` khi tự tính theo tỷ lệ khung có thể cho độ rộng lề ngang khác nhẹ — chưa chắc đồng nhất trên mọi bản FFmpeg, nên luôn cần soi lại bằng `khung-hinh --kiem-tra`.)*

### 2.2. Bảng đối chiếu tọa độ pixel thực tế trên khung 1080×1920

| Lệnh `studio` hiện tại | Tọa độ / lề thực tế trên 1080×1920 | So với TikTok Organic | So với TikTok Shop / Ads | So với IG Reels | So với YT Shorts | Đánh giá |
|---|---|---|---|---|---|---|
| `chu --vi-tri tren` | Mép trên `y = 64 px` (3,3%); 1 dòng `vua` nằm ở `y = 64..224 px` | **BỊ CHE** (vùng che 154–240 px) | **BỊ CHE** (vùng che 240 px) | **BỊ CHE** (vùng che 230–269 px) | **BỊ CHE** (vùng che 288 px) | **Lọt hẳn vào vùng che trên** |
| `chu --vi-tri duoi` | Mép dưới `y = 1856 px` (cách đáy **64 px** / 3,3%) | **BỊ CHE 100%** (422 px) | **BỊ CHE 100%** (660 px) | **BỊ CHE 100%** (614–672 px) | **BỊ CHE 100%** (384–672 px) | **Bị che hoàn toàn ở cả 3 kênh** |
| `chu` dòng dài / `--vi-tri *-phai` | Cách mép phải **64–65 px** (`x_phai = 1015–1016 px`) | Chạm nút phải ở nửa dưới (140–180 px) | **BỊ CHE** ở nửa dưới (180 px) | Chạm nút phải (120–150 px) | **BỊ CHE** (192 px) | Dòng dài hoặc căn phải ở nửa dưới bị nút đè |
| `anh-thanh-video --vi-tri duoi` | Cách đáy **86 px** (4,5%, `y_duoi = 1834 px`) | **BỊ CHE 100%** | **BỊ CHE 100%** | **BỊ CHE 100%** | **BỊ CHE 100%** | **Bị che hoàn toàn** (đáng chú ý: Công thức 7 `SKILL.md` đang dùng vị trí này) |
| `logo --vi-tri tren-phai` | Cách đỉnh **32 px**, cách mép phải **32 px** | **BỊ CHE** (icon tìm kiếm / thanh trạng thái) | **BỊ CHE** | **BỊ CHE** | **BỊ CHE** | Quá sát góc trên-phải |
| `dot-phu-de --vi-tri duoi` | `MarginV=70` → cách đáy **`467 px`** (24,3%, mép dưới `y = 1453 px`) | **Vừa thoát sát mép** (~45 px đệm nếu caption ngắn) | **BỊ CHE** (thiếu ~193 px so với 660 px) | **BỊ CHE** (thiếu ~147–205 px) | Thoát mức tối thiểu (384 px), **dễ bị che** nếu tiêu đề dài | Đủ dùng TikTok thường, **không an toàn** cho TikTok Shop/Ads & Reels |
| `dot-phu-de --vi-tri tren` | `MarginV=40` → cách đỉnh **`267 px`** (13,9%, mép trên `y = 267 px`) | **AN TOÀN** | **AN TOÀN** (> 240 px) | Sát mép (269 px) | Hơi chạm nhẹ (thiếu ~21 px so với 288 px) | Gần đạt chuẩn đa nền tảng |
| `dot-phu-de` lề ngang (`MarginL=20, MarginR=20`) | Khoảng **`56 px`** mỗi bên (`PlayResX=384`) | Dòng dài sát cột nút phải (140–180 px) | **Dễ bị cột nút phải đè chữ cuối** | Dễ chạm nút phải | **Dễ bị cột nút phải đè** (192 px) | Quá sát mép phải với câu phụ đề dài / `--co lon` |

### 2.3. Đề xuất con số lề cụ thể cho `studio` (để nâng cấp code sau — hiện KHÔNG sửa code)

1. **Cho `studio/video.py` (chỉ áp dụng khi video dọc `H > W`; video ngang `W >= H` giữ nguyên 6% như cũ):**
   - Nâng cấp hàm `toa_do` hỗ trợ nhận 4 lề riêng `(le_tren, le_duoi, le_trai, le_phai)` cho video dọc:
     * **`le_tren`:** `int(H * 0.15)` = **288 px** (hoặc tối thiểu `0.14 * H` = 269 px) → thoát sạch thanh trên của TikTok, Reels và Shorts.
     * **`le_duoi`:** `int(H * 0.35)` = **672 px** (mức an toàn đa nền tảng + TikTok Shop/Ads + Reels). Nếu muốn thêm lựa chọn thoáng hơn cho TikTok organic thuần không giỏ hàng, có thể cung cấp tùy chọn vùng an toàn hoặc mức `0.32 * H` (614 px).
     * **`le_trai`:** `int(W * 0.08)` = **86 px** (tối thiểu 65 px; đa nền tảng chặt: `0.11 * W` = 120 px).
     * **`le_phai`:** `int(W * 0.18)` = **194 px** (thoát cột nút Like/Comment/Share trên cả TikTok 180 px và YouTube Shorts 192 px).
   - **Bề rộng tối đa khối chữ `_anh_chu_tam` khi `H > W`:** giảm từ `int(W * 0.88)` (950 px) xuống **`int(W * 0.76)` (~820 px)** để khối chữ căn giữa luôn còn tối thiểu ~130 px mỗi bên (hoặc dịch tâm lệch trái nhẹ để tránh cột nút phải 180–192 px).
   - **`lenh_anh_thanh_video` khi `H > W`:** áp dụng cùng bộ lề an toàn dọc (`le_tren = 15% H`, `le_duoi = 35% H`) thay vì `8% min(W, H)` = 86 px.
   - **`lenh_logo` khi `H > W`:** lề trên tối thiểu **`14% H` (~270 px)** và lề trái/phải **`6% W` (~65 px)** (hoặc khuyến nghị đặt `tren-trai` ở `x = 65..100 px, y = 270 px` thay vì `tren-phai` sát góc 32 px).

2. **Cho `studio/subtitle.py` (`dot_phu_de`, khi `doc = True` trên 1080×1920):**
   - **Đổi nhanh (giữ nguyên hệ `PlayResY = 288, PlayResX = 384`):**
     * `--vi-tri duoi`: tăng `MarginV` từ `70` → **`98`** (`653 px` = 34% từ đáy) hoặc **`101`** (`673 px` = 35% từ đáy) để an toàn cả TikTok Shop/Ads, Reels và Shorts.
     * `--vi-tri tren`: tăng `MarginV` từ `40` → **`44`** (`293 px` = 15,3% từ đỉnh) để thoát hẳn thanh trên YouTube Shorts (288 px).
     * Lề ngang: đổi `MarginL=20, MarginR=20` → **`MarginL=28, MarginR=68`** (~79 px trái, ~191 px phải — tránh cột nút phải) hoặc đối xứng **`MarginL=52, MarginR=52`** (~146 px mỗi bên) kèm hạ `toi_da_ky_tu` mặc định khung dọc từ `26` xuống **`22`**.
   - **Nâng cấp bền vững dài hạn:** Chuyển `dot_phu_de` sang tạo file `.ass` có khai báo rõ `PlayResX: {info.rong}` và `PlayResY: {info.cao}` trong `[Script Info]`, giúp mọi thông số `MarginV/L/R` và `FontSize` tính trực tiếp bằng pixel thật thay vì phải quy đổi từ `384×288`.

3. **Mẹo dùng tạm ngay bây giờ (khi code chưa đổi):**
   - Tránh dùng `studio chu --vi-tri duoi` và `studio anh-thanh-video --vi-tri duoi` cho video đăng TikTok/Reels/Shorts; ưu tiên `--vi-tri giua` (cho chữ hook 2–3s) và luôn kiểm tra `_TONG-HOP.jpg` bằng `studio khung-hinh --kiem-tra`.
   - Với `dot-phu-de`, nếu video đăng **TikTok Shop có giỏ hàng hoặc Instagram Reels**, cân nhắc đặt `--vi-tri giua` (với video ngắn không che mặt) hoặc `--vi-tri tren` (vì `MarginV=40` = 267 px gần như an toàn) và rút ngắn độ dài câu (`--toi-da-ky-tu 20`).

---

## 3. Nguồn nhạc & hiệu ứng âm thanh dùng hợp pháp cho video bán hàng

> **Nguyên tắc sống còn:** Tài khoản bán hàng / doanh nghiệp / chạy quảng cáo **KHÔNG ĐƯỢC** dùng nhạc hit phổ thông (nhạc trend cá nhân trong app TikTok/Reels hay nhạc tải từ YouTube/Zing) cho video thương mại. Hậu quả thường gặp: bị **tắt tiếng video**, **từ chối quảng cáo**, hoặc **khiếu nại bản quyền**.

### 3.1. Chi tiết từng nguồn nhạc & hiệu ứng âm thanh (SFX)

#### 1. TikTok Commercial Music Library (CML)
- **Dùng thương mại được không?** **Có** — miễn phí, hơn 1 triệu bản nhạc & hiệu ứng đã xin sẵn bản quyền cho doanh nghiệp/quảng cáo **trên TikTok** (bài đăng organic tài khoản Business, Spark Ads, TikTok Ads, nội dung gắn thương hiệu).
- **Cần ghi công không?** Không (tự động gắn nguồn nhạc khi chọn trong app / Ads Manager).
- **Điều kiện giấy phép (trích ngắn):** Phạm vi cấp phép **chỉ giới hạn trong hệ sinh thái TikTok** (và kiểm tra mục *Usable Placements* của từng bài). **Cấm** xuất video có nhạc CML rồi đăng sang nền tảng thương mại khác (Facebook, Instagram Reels, YouTube, website, TV); cấm tách/phân phối nhạc độc lập hoặc remix làm thay đổi bản gốc.
- **Trang giấy phép & kho nhạc:**
  - Trợ giúp chính thức: https://ads.tiktok.com/resources/help/article/commercial-music-library?lang=en
  - Kho nhạc Creative Center: https://ads.tiktok.com/business/creativecenter/music/pc/en
  - Điều khoản dịch vụ thương mại TikTok (TV): https://ads.tiktok.com/i18n/official/policy/commercial-terms-of-service?lang=vi

#### 2. Meta Sound Collection (Facebook & Instagram)
- **Dùng thương mại được không?** **Có** — miễn phí, dành riêng cho Trang doanh nghiệp, Reels, Stories và quảng cáo chạy **trong hệ sinh thái Meta** (Facebook, Instagram). *(Lưu ý: khác hoàn toàn với kho nhạc phổ thông trong app vốn chỉ dành cho tài khoản cá nhân phi thương mại.)*
- **Cần ghi công không?** Không (kiểm tra ghi chú riêng của từng bản nhạc nếu có trong Meta Business Suite).
- **Điều kiện giấy phép (trích ngắn):** Cấp quyền phi độc quyền, miễn phí bản quyền cho cả mục đích thương mại và phi thương mại, nhưng **chỉ có hiệu lực trên các sản phẩm của Meta (Facebook, Instagram)**. **Không được** tải nhạc từ Meta Sound Collection để ghép vào video đăng lên TikTok, YouTube Shorts hoặc website ngoài.
- **Nguồn tham khảo & truy cập:**
  - Kho nhạc (cần đăng nhập Meta Business Suite): `https://www.facebook.com/sound/collection/`
  - Phân tích điều khoản sử dụng thương mại: https://bereel.pro/blog/meta-sound-collection-instagram-reels

#### 3. YouTube Audio Library
- **Dùng thương mại được không?** **Có, nhưng chia 2 loại giấy phép rất dễ nhầm:**
  1. **Giấy phép chuẩn YouTube Audio Library (*License type: YouTube Audio Library License*):** Dùng an toàn, bật kiếm tiền được **trên YouTube / YouTube Shorts**. **Vùng xám khi mang ra ngoài YouTube** (TikTok, Reels, quảng cáo trả phí ngoài YouTube): YouTube không đảm bảo miễn trừ khiếu nại bản quyền trên nền tảng khác — không khuyến nghị dùng cho quảng cáo thương mại ngoài YouTube.
  2. **Giấy phép Creative Commons (*CC BY 4.0* — lọc mục *Attribution required*):** Được dùng thương mại **trên mọi nền tảng** (TikTok, Reels, Facebook, Zalo, website) miễn ghi công đúng mẫu có sẵn.
- **Cần ghi công không?** Loại chuẩn: **Không**. Loại CC BY: **Bắt buộc** (bấm biểu tượng CC trên YouTube Studio để chép nguyên đoạn ghi công dán vào mô tả video).
- **Điều kiện giấy phép (trích ngắn):** Tuân thủ Điều khoản Dịch vụ YouTube; **cấm** tách, bán lại hoặc phân phối file nhạc độc lập ngoài video; cấm gắn vào nội dung trái pháp luật.
- **Trang hướng dẫn & điều khoản:**
  - Trợ giúp chính thức YouTube: https://support.google.com/youtube/answer/3376882?hl=en
  - Phân tích giấy phép khi dùng đa nền tảng: https://mubert.com/blog/youtube-audio-library-download-licence-credit

#### 4. Pixabay Music & Sound Effects
- **Dùng thương mại được không?** **Có** — dùng miễn phí cho video bán hàng, quảng cáo, TikTok, Reels, YouTube, Zalo, website (đăng chéo đa nền tảng thoải mái).
- **Cần ghi công không?** **Không bắt buộc** theo Pixabay Content License (ghi công dạng *"Music by [Tên] via Pixabay"* chỉ mang tính khuyến khích).
- **Điều kiện giấy phép (trích ngắn):** Được tải, chỉnh sửa, ghép vào video thương mại/phi thương mại. **Cấm** bán hoặc phân phối lại file âm thanh độc lập; cấm dùng cho nội dung vi phạm pháp luật/xúc phạm; cấm đăng ký bản quyền độc quyền/thương hiệu từ file tải về.
- **Lưu ý quan trọng về Content ID:** Một số tác giả trên Pixabay vẫn đăng ký bài nhạc vào hệ thống tự động (như YouTube Content ID), khiến video tải lên có thể nhận cảnh báo tự động (không phải gậy bản quyền). **Cách xử lý:** khi tải nhạc trên Pixabay, bấm tải kèm **License Certificate (Giấy chứng nhận giấy phép dạng `.txt`)** — nếu bị báo tự động chỉ cần bấm kháng nghị (*Dispute*) và dán nội dung giấy chứng nhận này.
- **Trang giấy phép & hướng dẫn:**
  - Tóm tắt giấy phép Pixabay: https://pixabay.com/service/license-summary/
  - Bản lưu toàn văn Pixabay Content License: https://scancode-licensedb.aboutcode.org/pixabay-content.html
  - Lưu ý Content ID & cách gỡ bằng Certificate: https://whitebeat.cc/en/blog/pixabay-music · https://playhousesound.com/how-to-clear-a-youtube-content-id-claim-with-a-pixabay-license-certificate/

#### 5. Mixkit (thuộc Envato — Stock Music & Sound Effects)
- **Dùng thương mại được không?** **Có** — miễn phí cho video YouTube (kể cả bật kiếm tiền), bài đăng mạng xã hội (TikTok, Instagram, Facebook), quảng cáo marketing online, podcast.
- **Cần ghi công không?** **Không bắt buộc** (không cần đăng ký tài khoản khi tải các mục Free).
- **Điều kiện giấy phép (trích ngắn):**
  - **Mixkit Stock Music Free License:** Cho phép dùng online (YouTube, mạng xã hội, quảng cáo online, podcast). **Cấm** dùng cho phát sóng truyền hình/radio (TV/Radio broadcast), đĩa vật lý CD/DVD, trò chơi điện tử (video games), **cấm** remix/tách bán nhạc độc lập, và **cấm** đăng ký vào hệ thống Content ID. Nếu chẳng may bị hệ thống quét nhầm trên YouTube/MXH, có thể gửi chi tiết tới `team@mixkit.co` để hỗ trợ gỡ.
  - **Mixkit Sound Effects Free License:** Còn rộng hơn cả nhạc — cho phép dùng cho mạng xã hội, quảng cáo, phim, podcast và cả game; vẫn cấm bán/phân phối lại file SFX độc lập hoặc đăng ký bản quyền riêng.
  - *(Chú ý: chỉ tải mục gắn nhãn **Mixkit Free License**, tránh nhầm sang banner quảng cáo dẫn sang Envato Elements trả phí.)*
- **Trang giấy phép chính thức:**
  - Tổng quan giấy phép: https://mixkit.co/license/
  - Giấy phép nhạc miễn phí: https://mixkit.co/license/modal/musicFree/
  - Giấy phép hiệu ứng âm thanh miễn phí: https://mixkit.co/license/modal/sfxFree/

#### 6. Free Music Archive (FMA) — Hệ giấy phép Creative Commons (CC)
- **Dùng thương mại được không?** **Tùy từng bài!** FMA không có một giấy phép chung cho cả trang; mỗi bài mang một mã Creative Commons riêng — chủ shop **phải lọc đúng mã** trước khi tải:

| Mã giấy phép trên FMA | Dùng cho video bán hàng (thương mại)? | Có được ghép làm nhạc nền video không? | Cần ghi công? |
|---|---|---|---|
| **CC0** *(Public Domain)* | **Được** | **Được** | Không bắt buộc |
| **CC BY** *(Attribution)* | **Được** | **Được** | **Bắt buộc** (tên bài + tác giả + link CC BY) |
| **CC BY-SA** *(ShareAlike)* | **Được** *(bất tiện)* | **Được**, nhưng video thành phẩm phải chia sẻ lại dưới cùng giấy phép CC BY-SA | **Bắt buộc** |
| **CC BY-NC** *(NonCommercial)* | **KHÔNG** (cấm mọi mục đích bán hàng, quảng cáo, kênh bật kiếm tiền) | Chỉ cho video cá nhân phi thương mại | Bắt buộc |
| **CC BY-ND** / **CC BY-NC-ND** *(NoDerivatives)* | **KHÔNG DÙNG CHO VIDEO** | **KHÔNG** — theo quy định CC, ghép nhạc vào video/hình ảnh được tính là **tạo tác phẩm phái sinh**, nên mã `ND` không hợp lệ làm nhạc nền video! | — |

- **Lưu ý thực tế:** Khi lọc trên FMA cho mục đích thương mại, chỉ chọn **`CC0`** hoặc **`CC BY`**; tránh tuyệt đối mọi mã có **`NC`** hoặc **`ND`**, và hạn chế `SA` cho video quảng cáo thương hiệu. Ghi công chuẩn theo mẫu: `"[Tên bài]" by [Tác giả], licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)`.
- **Trang giấy phép chính thức:**
  - Danh sách giấy phép Creative Commons: https://creativecommons.org/licenses/list.en
  - Hướng dẫn dùng nhạc hợp pháp cho video của Creative Commons: https://creativecommons.org/legalmusicforvideos/
  - Giải thích bẫy NC và ND cho người dựng video: https://www.silvermansound.com/creative-commons-music-licensing-guide

---

### 3.2. Bảng tóm tắt so sánh 6 nguồn nhạc cho shop bán hàng

| Nguồn | Dùng thương mại? | Đăng chéo TikTok + Reels + Shorts + Zalo? | Cần ghi công? | Rủi ro chính cần biết |
|---|---|---|---|---|
| **Mixkit (Free)** | Có (online & MXH) | **Có** | Không | Không dùng cho TV/Radio/Game; tránh bấm nhầm link Envato trả phí |
| **Pixabay (Music & SFX)** | Có | **Có** | Không | Một số bài nhạc có Content ID → nên tải lưu sẵn *License Certificate* |
| **TikTok CML** | Có (chỉ TikTok) | **KHÔNG** (chỉ trong TikTok) | Không | Đăng chéo sang Reels/YouTube có thể bị tắt tiếng/khiếu nại |
| **Meta Sound Collection** | Có (chỉ FB/IG) | **KHÔNG** (chỉ trong Meta) | Không | Đăng chéo sang TikTok/YouTube vượt phạm vi cấp phép |
| **YouTube Audio Library** | Có (YT); **CC BY** đa kênh | Chỉ an toàn khi lọc **CC BY** | Chuẩn: Không · CC BY: **Có** | Bản chuẩn là vùng xám ngoài YouTube / quảng cáo trả phí |
| **Free Music Archive (CC)** | Chỉ **CC0 / CC BY** | **Có** (nếu CC0 / CC BY) | CC0: Không · CC BY: **Có** | Rất dễ chọn nhầm bài dính **NC** (cấm bán hàng) hoặc **ND** (cấm ghép video) |

---

### 3.3. Kết luận khuyên dùng cho chủ shop Việt Nam

1. **Làm 1 video bằng `studio` rồi đăng chéo nhiều kênh (TikTok + Facebook Reels + YouTube Shorts + Zalo):**
   - **Lựa chọn số 1 (gọn nhất, ít phiền nhất):** **Mixkit Free** (cả nhạc nền lẫn hiệu ứng âm thanh *whoosh/pop/ding*) — dùng thương mại online hợp pháp, đăng chéo mọi mạng xã hội, **không cần ghi công**, ít dính Content ID hơn Pixabay.
   - **Lựa chọn số 2 (kho nhạc phong phú):** **Pixabay Music & SFX** — ưu tiên chọn bài không hiện biểu tượng khiên Content ID, hoặc lưu sẵn file *License Certificate* vào cùng thư mục `assets/` của shop để phòng khi đăng YouTube cần gỡ cảnh báo.
   - **Lựa chọn bổ sung (nếu sẵn sàng ghi 1 dòng credit trong caption):** **YouTube Audio Library lọc mục `Attribution required` (CC BY)** hoặc **FMA lọc `CC0` / `CC BY`**.
2. **Muốn bắt nhịp nhạc ngay trên từng ứng dụng (và không cần tải file chéo kênh):**
   - Dựng video hoàn chỉnh **không ghép nhạc nền** (chỉ giữ giọng nói sạch đã `chuan-am`), xuất file thành phẩm rồi:
     * Lên **TikTok**: chọn nhạc trong **Commercial Music Library** (tài khoản Business).
     * Lên **Facebook / Instagram Reels**: chọn nhạc trong **Meta Sound Collection**.
     * Lên **YouTube Shorts**: chọn nhạc trong **YouTube Audio Library**.
   - Cách này tốn thêm 30 giây chọn nhạc khi đăng nhưng **an toàn bản quyền tuyệt đối 100%** trên từng nền tảng và vẫn tận dụng được kho nhạc riêng của nền tảng đó.
3. **Quy trình an toàn 3 bước cho `TTOMORROW STUDIO`:**
   - Tự xây 1 thư mục nhỏ khoảng 10–15 bản nhạc sạch (lofi nhẹ, vui tươi bán hàng, sôi động sự kiện) từ **Mixkit Free / Pixabay (kèm file chứng nhận)** đặt trong `assets/` để tái sử dụng lâu dài cho mọi dự án của shop.
   - Luôn nhắc chủ shop đổi nhạc nếu họ gửi file nhạc hit có lời của ca sĩ nổi tiếng để ghép vào video bán hàng / chạy quảng cáo.

---

## 4. Nguồn tham khảo

### Vùng an toàn 9:16 (2025–2026)
1. **TikTok Business Help Center — TikTok Auction In-Feed Ads & Safe Zone templates chính thức:** https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads
2. **TikTok Business Help Center — Interactive Add-On & Download Card Safe Zone specs:** https://ads.tiktok.com/resources/help/article/tiktok-interactive-add-on-download-card-ad-specifications?lang=en
3. **Shotstack — Vertical Video Safe Zones (Universal Safe Core 1080×1920):** https://shotstack.io/learn/vertical-video-safe-zones/
4. **SuperCarousels — Social Media Safe Zones (TikTok, IG Reels, YT Shorts):** https://supercarousels.com/blog/social-media-safe-zones
5. **Revid.ai — YouTube Shorts Safe Zone Specifications:** https://www.revid.ai/youtube-shorts-safe-zone
6. **Kapwing — TikTok Safe Zone Guide & Template:** https://www.kapwing.com/video-editor/tiktok/safe-zone
7. **Bevyl — Social Media Video Sizes & Organic Safe Zones:** https://www.bevyl.ai/tools/social-media-sizes

### Giấy phép nhạc & hiệu ứng âm thanh thương mại
8. **TikTok Business Help Center — Commercial Music Library:** https://ads.tiktok.com/resources/help/article/commercial-music-library?lang=en
9. **TikTok Creative Center — Commercial Music Library (kho duyệt nhạc):** https://ads.tiktok.com/business/creativecenter/music/pc/en
10. **TikTok Commercial Terms of Service (Tiếng Việt):** https://ads.tiktok.com/i18n/official/policy/commercial-terms-of-service?lang=vi
11. **Meta Sound Collection cho Instagram/Facebook Reels thương mại:** https://bereel.pro/blog/meta-sound-collection-instagram-reels
12. **YouTube Help Center — Use music and sound effects from the Audio Library:** https://support.google.com/youtube/answer/3376882?hl=en
13. **Mubert — YouTube Audio Library License & Cross-Platform Rules:** https://mubert.com/blog/youtube-audio-library-download-licence-credit
14. **Pixabay — Content License Summary:** https://pixabay.com/service/license-summary/
15. **ScanCode LicenseDB — Toàn văn Pixabay Content License:** https://scancode-licensedb.aboutcode.org/pixabay-content.html
16. **WhiteBeat & PlayhouseSound — Pixabay Music & xử lý YouTube Content ID:** https://whitebeat.cc/en/blog/pixabay-music · https://playhousesound.com/how-to-clear-a-youtube-content-id-claim-with-a-pixabay-license-certificate/
17. **Mixkit — License Overview, Stock Music Free License & Sound Effects Free License:** https://mixkit.co/license/ · https://mixkit.co/license/modal/musicFree/ · https://mixkit.co/license/modal/sfxFree/
18. **Creative Commons — Danh sách giấy phép & hướng dẫn nhạc hợp pháp cho video:** https://creativecommons.org/licenses/list.en · https://creativecommons.org/legalmusicforvideos/
19. **Silverman Sound Studios — Creative Commons Music Licensing Guide (NC & ND):** https://www.silvermansound.com/creative-commons-music-licensing-guide
