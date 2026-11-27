# Hướng dẫn cho người quản lý workspace

## 1. Đưa lên GitHub (lần đầu)
```bash
cd "<thư mục workspace>"
git add -A
git commit -m "AI Studio v1.0"
gh repo create ai-studio --private --source=. --push      # hoặc tạo repo trên web rồi git remote add + git push
```
Mời người dùng: GitHub → repo → Settings → Collaborators → Add people (họ cần tài khoản GitHub để tải ZIP từ repo private).

`.gitignore` đã chặn: `.venv`, mô hình AI (`.cache`), file người dùng (`01-DAU-VAO`, `02-THANH-PHAM`, logo trong `03-THUONG-HIEU`), `.env`, và file PDF khóa học ở thư mục gốc. **Kiểm tra `git status` trước khi push lần đầu.**

## 2. Cấu trúc
```
CLAUDE.md                 Vai trò + quy tắc của Claude (luôn được nạp)
BAT-DAU-O-DAY.md          Hướng dẫn người dùng cuối
CAI-DAT.bat               Nhấp đúp để cài (gọi scripts/cai-dat.ps1)
MO-DU-AN.bat              Nhấp đúp để mở thư mục dự án (02-DU-AN)
studio/                   Bộ lệnh Python: uv run python -m studio <lệnh>
  common.py  video.py  image.py  subtitle.py  doctor.py  cli.py
pyproject.toml, uv.lock   Thư viện (khóa phiên bản, có sẵn bản Windows)
.claude/settings.json     Quyền tự động cho lệnh an toàn, chặn sửa 01-DAU-VAO
.claude/skills/           17 skill tiếng Việt + 3 skill Anthropic
01..05-*/                 Thư mục làm việc của người dùng
assets/fonts/             Be Vietnam Pro (OFL) - font hiển thị đúng tiếng Việt
```

## 3. Skill có sẵn
| Skill | Việc |
|---|---|
| `menu` | Chào + menu việc làm được |
| `cai-dat` | Cài/sửa môi trường Windows |
| `sua-video` | Cắt, ghép, khung, nén, nhạc, logo, chữ, GIF... |
| `phu-de` | Phụ đề offline + sửa chính tả + đốt vào video |
| `video-tu-anh` | Dựng video từ ảnh (cả quy trình "người que") |
| `sua-anh` | Xóa nền, đổi cỡ theo kênh, chữ, logo, ghép ảnh |
| `nhan-xet-video` | Đánh giá video như biên tập viên MXH |
| `prompt-anh-ai` / `prompt-video-ai` | Viết prompt Gemini/ChatGPT/Veo/Sora/Kling (thư viện ở `04-THU-VIEN-PROMPT/`) |
| `viet-content` | Caption, kịch bản, lịch đăng |
| `thuong-hieu` | Thiết lập bộ nhận diện |
| `capcut-cat-thong-minh` | Cắt khoảng lặng/câu lặp trong dự án CapCut (thử nghiệm) |
| `them-cong-cu` | **Dành cho bạn**: tích hợp repo/công cụ mới |
| `video-dong-html` | Video động HTML (HyperFrames + GSAP + three.js), cài ở `05-CONG-CU-THEM/hyperframes/` |
| `video-remotion` | Hàng loạt video từ bảng dữ liệu (Remotion), cài ở `05-CONG-CU-THEM/remotion/` — giấy phép có điều kiện |
| `video-giai-thich` | Hoạt hình giải thích (Manim 0.22.1, chạy qua `uv run --with`, không thêm vào pyproject) |
| `openmontage` | Clip ngắn từ video dài, video người nói, học theo video mẫu — OpenMontage (AGPL-3.0) tải khi cần vào `05-CONG-CU-THEM/openmontage/` bằng `studio openmontage cai`, chỉ gọi công cụ offline qua `studio openmontage cong-cu` |
| `video-mot-canh-may` | Video "một cú máy" (onetake) — tải khi cần vào `05-CONG-CU-THEM/onetake/` bằng `studio cong-cu cai onetake`, chạy qua `studio cong-cu chay onetake python …` |
| `phim-phong-cach` | Phim 99 phong cách (Lemo-Opuscar) — `05-CONG-CU-THEM/lemo-opuscar/`, phong cách riêng của shop lưu ở `05-CONG-CU-THEM/lemo-my-styles/` |
| `hoat-hinh-ve-tay` | Hoạt hình nhân vật vẽ tay (ClaudeAnimationBase) — mỗi video một bản sao ở `.cache/animation-work/` (`studio cong-cu ban-sao`) |
| `broll-cat-dan` | B-roll cắt dán giấy — chỉ viết prompt (theo gbro-collage-broll), không gọi API |
| `blender-3d` | Dựng 3D qua Blender MCP (mcp-for-blender 2.2.8, add-on kèm trong skill) |
| `canvas-design`, `slack-gif-creator`, `skill-creator` | Skill gốc của Anthropic (Apache-2.0) |

## 4. Thêm repo / công cụ mới
Mở workspace trong Claude Code và nói: **"thêm công cụ <link GitHub>"** → skill `them-cong-cu` đánh giá (Windows? GPU? phí? giấy phép? an toàn?), đóng gói thành skill, đăng ký vào `05-CONG-CU-THEM/DANH-SACH.md`.
Công cụ tạo ảnh/video AI chạy trên máy (nếu có) sẽ được ưu tiên thay cho cách "viết prompt dán web".

## 5. Thử nghiệm trên máy Mac của bạn
Mọi lệnh `studio` chạy được trên Mac: `uv sync` rồi `uv run python -m studio kiem-tra`. Chỉ `CAI-DAT.bat`/`.ps1` là riêng Windows.
Kiểm tra toàn bộ sau khi sửa code: `uv run python scripts/kiem-thu.py` (50 ca, ~1–2 phút, tự tạo file mẫu, báo cáo ở `.cache/kiem-thu/BAO-CAO.md`).
Quy trình test trên Windows và gửi kết quả về Mac qua GitHub Issue: xem **`KIEM-THU.md`**.

## 6. Cập nhật cho người dùng
- Họ dùng git: nói với Claude "cập nhật workspace" (Claude chạy `git pull` + `uv sync`).
- Họ dùng ZIP: gửi ZIP mới, giải nén đè (giữ `01-DAU-VAO`, `02-THANH-PHAM`, `03-THUONG-HIEU`), chạy lại `CAI-DAT.bat`.

## 7. Nguồn & giấy phép
- `studio/` — viết cho workspace này.
- Font **Be Vietnam Pro** — SIL Open Font License (`assets/fonts/OFL.txt`).
- `canvas-design`, `slack-gif-creator`, `skill-creator` — github.com/anthropics/skills, Apache-2.0 (giữ nguyên `LICENSE.txt` trong từng thư mục).
- `capcut-cat-thong-minh/scripts` — từ skill cộng đồng "capcut-smartcut" (gói "Bộ sưu tập kỹ năng Claude" trên Drive); đã rà soát mã: không gọi mạng, chỉ đọc/ghi thư mục dự án CapCut; bổ sung bước sao lưu. Tác giả gốc không ghi giấy phép → dùng nội bộ, không bán lại.
- Thư viện prompt `04-THU-VIEN-PROMPT/` — **viết lại/tóm lược** từ các tài liệu tham khảo (quy trình AI tạo banner, người que, người mẫu bán hàng, nhân vật 3D; bộ 250 visual code; bộ prompt góc máy/ánh sáng/đồng nhất/quảng cáo Veo; prompt Nano Banana). Không chép nguyên văn ebook; ebook/PDF gốc không đưa vào repo.
- **OpenMontage** (github.com/OpenMontageInc/OpenMontage, AGPL-3.0) — **không** nằm trong repo này; máy người dùng tự tải bản gốc (ghim commit `fecb9a1`) ở lần dùng đầu. Khi cài, `CLAUDE.md`/`AGENTS.md` của nó được đổi tên (`*.goc-openmontage.md`) để không lấn hướng dẫn tiếng Việt của workspace; ngoài ra không sửa mã. Đừng chép mã OpenMontage vào repo này hay bán kèm bản đã sửa.
- **Công cụ thêm v1.5** — đều **không** nằm trong repo; `studio cong-cu cai <tên>` tải bản zip ghim commit từ GitHub vào `05-CONG-CU-THEM/<thư mục>/` (bảng `CONG_CU` trong `studio/cong_cu.py`). `CLAUDE.md` gốc của repo (nếu có) đổi tên `CLAUDE.goc.md`. Không chép mã của chúng vào repo này.
  - **onetake** (github.com/feitangyuan/onetake, `4e024be`) — **PolyForm Noncommercial 1.0.0**: giấy phép cấm dùng thương mại; người quản lý đã quyết định vẫn dùng và tự chịu trách nhiệm (bản thương mại: onetake Pro, $79).
  - **Lemo-Opuscar** (github.com/lemomo-ai/lemo-opuscar, `439b98a`) — code MIT; tài liệu/STYLE.md CC BY-NC 4.0 kèm quyền riêng: được dùng để làm phim kể cả thương mại, nhưng không được bán/đóng gói lại tài liệu. Phim làm ra thuộc người dùng. Ghi nguồn: "Lemo-Opuscar by Lemomo (LemoLab)", link repo + tên giấy phép. Không dùng Clawd, giao diện/logo hãng khác, 6 giọng đọc của phim mẫu.
  - **ClaudeAnimationBase** (github.com/JohnHeibel/ClaudeAnimationBase, `0ac8bf2`) — MIT. Nhân vật Clawd thuộc Anthropic → skill bắt dùng linh vật riêng của shop.
  - **gbro-collage-broll** (github.com/pyang5166/gbro-collage-broll, `a1a4ee2`) — MIT. Chỉ dùng quy trình + mẫu prompt; không chạy script gọi Gemini API.
  - **HyperFrames** skill gốc (github.com/heygen-com/hyperframes, `113b4d8`, chỉ thư mục `skills/`) — Apache-2.0. Gói npm nâng lên `hyperframes@0.9.102`.
- Các skill YouTube dùng dịch vụ Higgsfield (trả phí) trong gói skill Drive **không** đưa vào — có thể thêm sau bằng `them-cong-cu` nếu người dùng có tài khoản Higgsfield.

## 8. Đã kiểm thử
- Trên macOS (Apple Silicon): toàn bộ lệnh `studio` (video, ảnh, phụ đề tiếng Việt, xóa nền, ảnh → video), kết quả được xem lại bằng ảnh khung hình.
- Windows: đã xác minh `uv.lock` có bản cài sẵn (wheel) cho Windows của mọi thư viện nặng, và bản ffmpeg Windows có libass/x264/mp3. **Chưa chạy thử `CAI-DAT.bat` trên máy Windows thật** → nên thử 1 lần trên máy Windows trước khi gửi người dùng.

## Lịch sử thay đổi
- v1.0 — bản đầu tiên.
- v1.1 (2026-11-13) — thêm 4 skill dựng video không cần quay: `video-dong-html` (HyperFrames/GSAP/three.js), `video-remotion`, `video-giai-thich` (Manim), `blender-3d` (Blender MCP). Bảng chọn công cụ trong CLAUDE.md, menu mới. Đã render thử trên Mac (chưa test Windows; `blender-3d` chưa test với Blender thật).
  - Còn chờ người quản lý duyệt: quyền tự chạy lệnh trong `.claude/settings.json` và file `.mcp.json` cho Blender (Claude không được tự sửa file cấu hình).
- v1.1.1 (2026-11-13) — sửa issue #1: cài đặt trên máy bật Smart App Control và có antivirus quét HTTPS. Dùng Python có chữ ký từ python.org, kho chứng chỉ hệ thống (truststore, UV_SYSTEM_CERTS, NODE_USE_SYSTEM_CA), báo lỗi đúng nguyên nhân.
- v1.2 (2026-11-13) — lớp "app" (hướng A: vẫn dùng Claude Desktop làm giao diện):
  - Bộ icon `assets/icon/` (vẽ lại bằng `uv run python scripts/tao-icon.py`).
  - `CAI-DAT.bat` tự tạo 3 lối tắt trên Desktop và Start Menu (`scripts/tao-loi-tat.ps1`).
  - Trình mở `scripts/mo-ai-studio.ps1` (+ `MO-TTOMORROW-STUDIO.bat`): mở Claude Desktop, chép sẵn đường dẫn workspace, lần đầu mở `HUONG-DAN-NHANH.html`.
  - Các script chạy được cả khi PowerShell ở chế độ hạn chế (Constrained Language Mode, gặp trên máy bật Smart App Control).
  - Tên app nằm ở biến `$TenApp` trong 3 script + icon + trang hướng dẫn.
  - Chưa test trên Windows: xem mục E trong `KIEM-THU.md`.
- v1.2.1 (2026-11-13) — đổi tên app hiển thị thành **TTomorrow Studio** (lối tắt, trang hướng dẫn, bộ cài, `MO-TTOMORROW-STUDIO.bat`). Tên repo và tên file nội bộ (`mo-ai-studio.ps1`, `ai-studio.ico`) giữ nguyên.
- v1.3 (2026-11-13) — **Mỗi việc là một dự án** + **hỏi ý kiểu "grill me"**:
  - `02-DU-AN/<ngày> <Tên>/` gồm `Gốc/`, `Thành phẩm/` (chỉ bản cuối, tên có dấu, "bản N (ghi chú)"), `nhat-ky.md`; nháp ở `.cache/nhap/`. `01-DAU-VAO` thành Hộp thư đến: file được **chuyển** sang dự án (không sửa/xóa).
  - Lệnh mới: `studio du-an moi|them|ds|xem|ghi|chot`, tùy chọn chung `--du-an` cho mọi lệnh xử lý, `tim-file-moi` (Downloads, Desktop, Zalo, Pictures, Videos), `don-dep` (chuyển vào Thùng rác qua `send2trash`, luôn hỏi trước). Test: 44 ca.
  - Skill mới `hoi-y-tuong`: xem tư liệu → đề xuất 2–3 hướng → hỏi bằng lựa chọn bấm được → chốt bản yêu cầu → làm → hỏi tiếp để làm bản sau. 11 skill cũ chuyển sang quy trình dự án; `CLAUDE.md` có "Quy trình một việc".
  - Trình mở ưu tiên **IDE có Claude Code** (Antigravity / VS Code / Cursor) — mở thẳng workspace; chọn bằng `.cache/mo-bang.txt` (`tu-dong` | `ide` | `claude-desktop`). Lối tắt đổi tên: "Hộp thư đến", "Dự án của tôi".
  - Video mẫu Manim: bố cục dọc cân đối, tiêu đề không xuống dòng (helper `bo_cuc_doc()`).
  - Chưa test Windows: mục F trong `KIEM-THU.md`.
- v1.4 (2026-11-13) — thêm công cụ **OpenMontage** (chỉ phần offline) + skill `openmontage`:
  - Cắt video dài thành nhiều clip ngắn.
  - Làm gọn video người nói: bỏ khoảng lặng, khung dọc bám mặt, lọc ồn.
  - Phân tích video mẫu.
  - Lệnh mới `studio openmontage cai | trang-thai | cong-cu | chay`.
  - Cách cài: tải zip theo commit + venv riêng. ffmpeg chép từ imageio-ffmpeg; ffprobe lấy từ ffprobe-static (kiểm tra sha512). Ghim thêm `av<19` vì faster-whisper lỗi với av 19, và cài `opencv-python-headless` để bám mặt.
  - Đã chạy thử trên Mac: cài ~1 phút / 531MB; nghe tiếng Việt, bỏ khoảng lặng (21,9 → 13,75 giây), khung dọc 1080×1920, phân tích video mẫu, chặn link/công cụ online.
  - Chưa test: Windows (mục G trong `KIEM-THU.md`), video thật có mặt người.
- v1.5 (2026-11-27) — thêm 4 công cụ dựng video bằng code + nâng HyperFrames:
  - Lệnh mới `studio cong-cu ds | trang-thai | cai | chay | ban-sao` (bộ cài chung `studio/cong_cu.py`; ffmpeg/ffprobe của workspace, Chromium dùng chung ở `.cache/playwright`).
  - Skill mới: `video-mot-canh-may` (onetake), `phim-phong-cach` (Lemo-Opuscar), `hoat-hinh-ve-tay` (ClaudeAnimationBase), `broll-cat-dan` (gbro, chế độ viết prompt).
  - `video-dong-html`: HyperFrames 0.9.39 → 0.9.102; thêm "làm video giống video mẫu" / "theo phong cách có sẵn" dựa trên skill gốc.
  - Chưa test Windows: mục H trong `KIEM-THU.md`.
