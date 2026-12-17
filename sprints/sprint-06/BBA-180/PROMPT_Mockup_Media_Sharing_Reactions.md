# PROMPT — Mockup "Media sharing rules (download allowed, watermark) & Reactions on/off"

> Dán nguyên văn phần dưới đây cho GPT. Phạm vi CHỈ gồm: cho phép tải ảnh, watermark, hạn link tải, bật/tắt reaction. Không vẽ các cài đặt khác (who can post, operating hours, auto-reply, categories, notification groups…).

---

## 0. Vai trò và đầu ra

Bạn là UI/UX designer. Hãy dựng **mockup HTML tĩnh, click được** (một file HTML duy nhất, CSS và JS thuần, không CDN, không ảnh ngoài — dùng khối màu/SVG làm ảnh giả) cho tính năng **Media sharing & reactions** của hệ thống quản lý trường mầm non Busy Bees Asia (SMS).

- Ngôn ngữ trên giao diện: **tiếng Anh**. Ghi chú thiết kế (annotation) cạnh màn hình: **tiếng Việt**.
- Có thanh điều hướng trên cùng để chuyển giữa các màn: `Web – Settings` · `Web – Class update` · `Teacher App` · `Parents App`.
- Có ô chọn **Role demo**: HQ Admin · Head of Brand (Small Wonder Singapore) · Centre Director (Small Wonder Tampines) · Teacher · Parent.
- Web: khung 1440px. App: khung điện thoại 390×844px, đặt giữa trang.
- Phong cách: sạch, nền trắng/xám nhạt, màu nhấn đỏ `#E0313E`, chữ đen `#1F2328`, badge bo tròn. Font hệ thống.
- Mỗi màn có **góc annotation** (nền vàng nhạt) liệt kê quy tắc áp dụng bằng mã `R1…R14` ở mục 2.

## 1. Bối cảnh nghiệp vụ (đọc để hiểu, không cần vẽ)

- Tổ chức: Country → Brand → Cluster → Centre. Brand gắn với country (Small Wonder Singapore khác Small Wonder Malaysia).
- Giáo viên đăng **class update** (bài đăng gồm ảnh/video) cho lớp; ảnh tự vào **Gallery** (album lớp, album từng trẻ, album lĩnh vực). Phụ huynh xem trên **Parents App**, chỉ thấy ảnh của con mình hoặc lớp con mình.
- Hiện tại phụ huynh tải được ảnh: từng ảnh về điện thoại, hoặc tạo **link tải** cho nhiều ảnh; link hết hạn sau **7 ngày**.
- Phụ huynh chỉ được **thả tim (heart)**, không bình luận.
- Watermark: **chưa chốt** với khách (đang chờ BBA trả lời). Thiết kế với nội dung giả định = **logo của brand**, vị trí giả định = góc dưới phải. Gắn badge **"Pending BBA confirmation"** ở mọi chỗ nói về nội dung/vị trí watermark.

## 2. Phương án đã chốt để vẽ (quy tắc R1–R14)

**Hai tầng kiểm soát:** cài đặt theo **Country / Brand** là mặc định và là giới hạn trên; **từng bài đăng** chỉ được siết thêm, không được nới ra.

| Mã | Quy tắc |
|---|---|
| R1 | 4 cài đặt, đặt ở cấp **Country** hoặc **Brand**; Brand ghi đè Country; không đặt ở Cluster hay Centre. Giá trị Centre = giá trị Brand (hoặc Country nếu Brand không ghi đè). |
| R2 | `Parents can download photos` (On/Off, mặc định On) — Country, Brand. |
| R3 | `Watermark on downloaded photos` (On/Off, mặc định Off) — chỉ cấp **Brand** (vì là logo brand). Logo lấy từ hồ sơ Brand, không upload ở màn này. Ảnh trong Gallery không đổi, chỉ bản tải về có watermark. |
| R4 | `Download link expiry (days)` (số, mặc định 7, 1–30) — chỉ **một giá trị toàn hệ thống (Group)**, chỉ HQ Admin sửa. |
| R5 | `Parent reactions on class updates` (On/Off, mặc định On) — Country, Brand. |
| R6 | Download = Off thì Watermark và Link expiry hiển thị **"Inactive · downloads off"** (xám), giá trị cũ được giữ. |
| R7 | Ai sửa: **HQ Admin** mọi cấp, mọi cài đặt. **Head of Brand** chỉ cấp Brand của brand mình, cho R2, R3, R5. **Centre Director, Teacher**: chỉ xem giá trị hiệu lực của centre mình (read-only). |
| R8 | Mọi lần đổi: hiện **Impact before saving** (số centre bị đổi, danh sách centre, số bài đăng/ảnh bị ảnh hưởng) rồi mới lưu; ghi **History** (setting, scope, old, new, by, when). |
| R9 | Mỗi bài class update có 2 công tắc: **"Parents can save photos"** và **"Parents can react"**. Mặc định lấy theo cài đặt hiệu lực của centre. |
| R10 | Cài đặt cấp trên = Off thì công tắc tương ứng trên bài bị **khoá ở Off**, kèm dòng "Turned off for Small Wonder Singapore by HQ". Cài đặt = On thì người dùng được tắt trên từng bài. Bài **không thể** bật khi cấp trên Off. |
| R11 | Ai đổi công tắc trên bài: **người đăng** (lúc đăng và sau khi đăng), **người duyệt** (CD / Senior Teacher khi centre bật duyệt), **Centre Director** của centre sau khi bài đã đăng. Mọi lần đổi ghi vào lịch sử bài. |
| R12 | Đổi trên bài sau khi đăng: Save On → Off áp **ngay**, kể cả link tải đã tạo (ảnh của bài bị loại khỏi link); Off → On áp cho lần tải sau. Reaction On → Off: ẩn nút tim, tim cũ giữ trong dữ liệu nhưng không hiển thị. |
| R13 | Ảnh mang cờ của bài gốc dù nằm ở nhiều album. Parents App: ảnh không cho lưu thì **không có nút Save**; khi tạo link "Everything I can see", link **bỏ qua** các ảnh này và báo "x photos can't be downloaded". |
| R14 | Cấp trên đổi sang Off thì mọi bài thành không cho lưu / không reaction; bật lại On thì mỗi bài quay về lựa chọn riêng của nó. |

Ghi chú bắt buộc hiển thị ở Parents App và form đăng bài (dạng chữ nhỏ): *"Turning off saving removes the save and download options. It cannot stop screenshots."*

## 3. Dữ liệu mẫu

- Country: **Singapore**, **Malaysia**.
- Brand: **Small Wonder · Singapore** (logo chữ "SW" vàng), **Agape · Singapore** (logo "AG" xanh lá), **Small Wonder · Malaysia** (logo "SW" vàng).
- Centre: Small Wonder Tampines, Small Wonder Bukit Timah (Small Wonder · SG); Agape Little Uni, Agape Clementi (Agape · SG); Small Wonder Kuala Lumpur (Small Wonder · MY).
- Giá trị hiện tại:
  - Download: Country Singapore = On; Country Malaysia = On; **Brand Agape · Singapore = Off** (ghi đè).
  - Watermark: **Brand Small Wonder · Malaysia = On**; còn lại Off (mặc định).
  - Link expiry: 7 ngày (Group).
  - Reactions: On mọi nơi.
- Người dùng: HQ Admin **Ang Wei**; Head of Brand **Rachel Lim** (Small Wonder Singapore); CD **Siti Rahman** (Small Wonder Tampines); Teacher **Ms Priya Raman** (Nursery 2, Tampines); Parent **Sarah Tan**, con **Emma Tan** (Nursery 2, Small Wonder Tampines).
- Bài đăng lớp Nursery 2 (Tampines):
  1. "Nursery 2 trip to the Botanic Gardens" — 12 Sep 2026 — 4 ảnh — Save **On**, React **On**.
  2. "Children's Day concert" — 4 Sep 2026 — 3 ảnh — Save **Off** (người đăng tắt), React On.
  3. "Water play week" — 28 Aug 2026 — 3 ảnh — Save On, React **Off**.
- History mẫu: "Parents can download photos · Brand · Agape · Singapore · On → Off · Ang Wei · 28 Nov 2026 14:20".

## 4. Danh sách màn hình cần vẽ

### A. Web SMS — Administration › Settings › Communication › tab "Media sharing & reactions"

**A1. Danh sách cài đặt**
- Breadcrumb: Administration / Settings / Communication. Tab con: `Media sharing & reactions` (đang chọn) · `History`.
- Thanh trên: "View values for" (chọn Group default / Country / Brand / Centre) + ô Search.
- Bảng 4 dòng (nhóm "Media sharing": Download, Watermark, Link expiry; nhóm "Parent interactions": Reactions). Cột: Setting (tên + mô tả 1 dòng + "Used by: Parents App › Gallery"), Set at (badge: Group / Country / Brand), Value (giá trị hiệu lực theo bộ chọn "View values for"), Brands different from default ("1 of 3"), Actions (`Change value` nếu có quyền, `View by scope`).
- Dòng Watermark có badge vàng **"Pending BBA confirmation"**.
- Trạng thái R6: khi "View values for" = Agape · Singapore → Watermark, Link expiry hiện "Inactive · downloads off".
- Role CD/Teacher: không có nút Change value; có banner "Values are set by HQ and the brand. Contact HQ to change them."

**A2. View by scope (chi tiết một cài đặt)** — ví dụ Parents can download photos
- Bảng theo phạm vi: Group default · Singapore · Malaysia · Small Wonder · Singapore · Agape · Singapore · Small Wonder · Malaysia. Cột: Scope, Value, Source (Default / Country / Brand override), Set by, When, Actions (Change / Remove override).
- Bảng thứ hai "Effective value by centre" (read-only): Centre, Brand, Country, Value, Comes from.
- Panel phải: History của cài đặt này.

**A3. Dialog Change value**
- Trường: Apply to (Country / Brand — Head of Brand chỉ thấy Brand của mình; Link expiry không có chọn cấp, ghi "Applies to the whole group"), Target, Value (toggle hoặc số).
- Khối **Impact before saving**: "2 centres will change: Agape Little Uni, Agape Clementi (now On → Off)"; "38 posts / 412 photos will no longer be downloadable"; "3 active download links will stop including these photos" (R12, R14).
- Với Watermark: thêm khối **Preview** — ảnh giả có logo brand ở góc dưới phải, chữ nhỏ "Logo from Brand profile · Position pending BBA confirmation".
- Nút Cancel / Save. Trạng thái lỗi: Link expiry = 0 hoặc > 30 → "Enter a number from 1 to 30."

**A4. History** — bảng: Setting, Scope, Old value, New value, By, When; lọc theo Setting, Scope, khoảng ngày.

### B. Web SMS — Learning › Class updates (form đăng và chi tiết bài)

**B1. Form New class update** (tập trung khối mới, phần còn lại vẽ đơn giản: chọn lớp, ảnh, caption, tag)
- Khối **"Parent permissions"** gồm 2 toggle: `Parents can save photos`, `Parents can react`. Mặc định On.
- Trạng thái 1 (Tampines, cài đặt On): toggle bật được/tắt được.
- Trạng thái 2 (giả lập centre Agape Clementi): toggle Save **khoá Off**, dòng "Turned off for Agape · Singapore by HQ" (R10).
- Chữ nhỏ về screenshot.

**B2. Chi tiết bài đã đăng** — "Children's Day concert"
- Header bài + badge: `Saving off` (xám), `Reactions on`.
- Menu "⋯" → `Parent permissions`.
- Dialog đổi quyền: 2 toggle; khi tắt Save hiện cảnh báo "3 photos will be removed from save options and from 2 active download links." Nút Save.
- Tab "Activity": "Saving turned off by Ms Priya Raman · 4 Sep 2026 10:02".

**B3. Màn duyệt bài (Centre Director)** — khi centre bật duyệt: thẻ bài chờ duyệt, có khối Parent permissions sửa được trước khi Approve.

### C. Teacher App (390px)

**C1. Post a moment — bước cuối "Review & post"**: danh sách ảnh nhỏ, caption, tag lớp; khối "Parent permissions" 2 toggle (giống B1); nút `Post`.
**C2. Bài của tôi → chi tiết bài → "Parent permissions"** (bottom sheet) đổi sau khi đăng.

### D. Parents App (390px) — tài khoản Sarah Tan, con Emma Tan

**D1. Gallery** — album: Emma Tan (5), Nursery 2 (7), các album bài đăng. Nút Download (icon) góc trên.
**D2. Xem 1 ảnh thuộc bài cho lưu** — ảnh lớn, nút `Save this photo to my phone`, nút tim, tags.
**D3. Xem 1 ảnh thuộc bài "Children's Day concert" (Save Off)** — không có nút Save; dòng nhỏ "The centre has turned off saving for this post."; vẫn có tim.
**D4. Xem 1 ảnh thuộc bài "Water play week" (React Off)** — có Save, **không có** nút tim.
**D5. Bottom sheet "Download photos"**
- Lựa chọn: "Every photo of Emma Tan · 5 photos" / "Everything I can see · 10 photos".
- Dòng thông báo: "3 photos can't be downloaded — the centre turned off saving for those posts." (R13)
- 2 cách: `Save to this phone` / `Generate a link instead` (link hết hạn sau **7 days** — lấy từ cài đặt R4).
- Khi brand bật watermark (giả lập Small Wonder Kuala Lumpur): dòng "Downloaded photos include the Small Wonder logo."
**D6. Link đã tạo** — "Your link is ready · expires 24 Dec 2026", nút Copy / Open. Trạng thái khác: "Some photos were removed from this link because the centre changed its settings."
**D7. Brand tắt tải ảnh** (giả lập Agape Clementi) — Gallery không có nút Download, ảnh không có nút Save; không hiện thông báo lỗi, chỉ ẩn chức năng.
**D8. Ảnh đã tải có watermark** — màn xem trước ảnh trong Photos của điện thoại với logo "SW" góc dưới phải (badge "Pending BBA confirmation" ở annotation).

## 5. Trạng thái và tương tác cần click được

- Đổi Role demo → nút Change value hiện/ẩn đúng R7; Head of Brand chỉ chọn được Brand của mình.
- Ở A3, Save → cập nhật bảng A1, A2 và thêm dòng History.
- Bật/tắt Download của Agape · Singapore → Watermark, Link expiry chuyển "Inactive" (R6); ở B1 giả lập Agape, toggle Save khoá Off.
- Ở B2 tắt Save → D3 hiển thị đúng, D5 số ảnh "can't be downloaded" tăng.
- Toggle "Simulate centre" ở góc trang Parents App: Tampines / Agape Clementi / Kuala Lumpur để xem D5, D7, D8.
- Dữ liệu lưu trong `localStorage`; có nút "Reset demo data".

## 6. Không làm

- Không vẽ cài đặt khác ngoài 4 cài đặt trên; không vẽ quy trình duyệt ảnh chi tiết, media consent, retention khi trẻ nghỉ.
- Không cho cài đặt ở cấp Cluster/Centre; không có công tắc watermark trên từng bài; không có công tắc theo từng ảnh.
- Không thêm bình luận cho phụ huynh.

## 7. Bàn giao

- 1 file `media-sharing-mockup.html`.
- Cuối trang: bảng "Rule coverage" liệt kê R1–R14 → màn hình thể hiện quy tắc đó.
