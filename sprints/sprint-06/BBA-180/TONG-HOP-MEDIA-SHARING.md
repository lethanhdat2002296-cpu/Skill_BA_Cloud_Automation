---
title: "Tổng hợp thông tin: Quy tắc chia sẻ media (cho phép tải ảnh, watermark)"
subtitle: "BBA-180 · 3.8.4.01 Communication settings · Sprint 6"
date: "17/12/2026"
---

| Mục | Nội dung |
|---|---|
| Dự án | Busy Bees Asia SMS — Phase 1 |
| Item | BBA-180 · 3.8.4.01 Communication settings (media sharing, centre & country) |
| Tài liệu liên quan | FRS-S6-08 Cài đặt trao đổi và chia sẻ nội dung đa phương tiện (v0.1) |
| Người soạn | Business Analysis (BA 3) |
| Ngày | 17/12/2026 |
| Mục đích | Gom mọi thông tin hiện có về "media sharing rules (download allowed, watermark)", đối chiếu các nguồn và đề xuất cách quản lý theo Country / Brand / Centre trước khi sửa FRS-S6-08. |

# 1. Phạm vi rà soát

| Nguồn | Đã kiểm tra | Kết quả |
|---|---|---|
| Drive › 2. SRS | 14 file: 12 SRS SMS, SRS CRM, WBS. Đọc trực tiếp bản Drive của SRS Learning, SRS Administration và WBS; các SRS còn lại đối chiếu với bản trong repo (khớp). | Có thông tin tải ảnh. Không SRS nào nhắc watermark. WBS có dòng gốc của BBA-180. |
| Tìm "watermark" toàn Drive | Toàn bộ Drive của người dùng. | Chỉ có WBS và FRS-S6-08. |
| Plane | BBA-180, BBA-791 (BA task), BBA-545 (BBA input). | BBA-545 đã có câu trả lời về tải ảnh; watermark còn chờ. Không có comment mới. |
| Prototype Lovable | Parents App › Gallery; SMS web › Learning › Gallery; SMS web › Administration › Settings. | Có luồng tải ảnh và link 1 tuần. Không có watermark, không có cài đặt tải ảnh. |
| Prototype Sprint 6 (Vercel) | Tab Communication settings. | Có 3 cài đặt media sharing, quy tắc phụ thuộc, khoá giá trị, phân quyền theo vai trò. |
| LetQuill | Danh sách 169 nguồn; công cụ hỏi đáp. | Chưa đọc được nội dung: hỏi đáp lỗi do LetQuill hết credit, tải trực tiếp cần đăng nhập. Lần tra ngày 11/12: không tài liệu nào nói watermark. |

# 2. Kết luận nhanh

- **Tải ảnh:** SRS, Plane BBA-545 và hai prototype thống nhất. Phụ huynh tải từng ảnh hoặc qua link; link hết hạn sau 7 ngày (BBA-545 ghi "one week").
- **Watermark:** chỉ xuất hiện trong WBS (dòng gốc BBA-180) và câu hỏi còn mở của BBA-545. **BBA chưa trả lời.** "Brand logo" chỉ là ví dụ trong câu hỏi.
- **"Cho phép tải" là cài đặt bật/tắt theo phạm vi:** SRS không nói. Ý này đến từ WBS ("download allowed") và prototype Sprint 6.
- **Cấp quản lý:** SRS chỉ quy định cơ chế kế thừa chung (Country → Brand → Cluster → Centre). Danh sách cài đặt cấp Centre trong SRS (BR-ADM-040) không có tải ảnh hay watermark.
- **Prototype Sprint 6 đã có 4 điểm FRS-S6-08 chưa có:** tắt tải ảnh thì watermark và hạn link tạm dừng; HQ khoá giá trị; vai trò Brand Manager; CD sửa được 4 cài đặt chia sẻ.

# 3. Thông tin theo nguồn

## 3.1 WBS (BBA_WBS_VerPresent_Detailed_EN.xlsx)

| WBS ID | Tính năng | Mô tả (nguyên văn) | Ghi chú |
|---|---|---|---|
| 3.8.4.01 | Communication settings (media sharing, centre & country) | "Settings per centre/country: who may post (teacher/CD/HQ), media sharing rules (download allowed, watermark), reactions on/off, categories, quiet hours." | Dòng gốc của BBA-180. 2.5 MD, Must. |
| 3.4.1.02 | Gallery – remove child's photos when child leaves | "On withdrawal/graduation, run the retention rule: untag/remove the child's photos from parent-visible albums (or after X months), keep staff record per policy; log the action." | Ghi chú: PDPA. |
| 4.0.1.02 | Media capture & upload (photo/video, compression) | "…client-side compression and background upload with retry; multi-select; progress indicator; EXIF stripping; used by class updates, incidents, documents." | Liên quan chất lượng ảnh tải về. |
| 1.5.2.01 | Consent versioning | "Each consent type (photography, outings, road-crossing, medical, PDPA) has versioned wording…" | Media consent. |

## 3.2 SRS

**SRS Learning** (bản Drive sửa ngày 17/12, nội dung khớp repo):

| Mã / Mục | Nội dung (nguyên văn) |
|---|---|
| 4.1 Gallery › Download photo | Single photo. |
| 4.1 Gallery › Download selected | Several selected photos as one file. |
| 4.1 Gallery › Download all | All photos of an album; the download link expires after 7 days. |
| BR-LRN-009 | A child without media consent cannot be tagged in any update or photo. |
| BR-LRN-013 | Parents see only updates and photos tagged with their own child or class. |
| BR-LRN-014 | Albums belong to the class, not to the teacher, and stay available when a teacher leaves. |
| BR-LRN-016 | Bulk download links expire after 7 days. |

**SRS Parents App:**

| Mã / Mục | Nội dung (nguyên văn) |
|---|---|
| 6.2 Photo gallery › Download photo | One photo to the phone. |
| 6.2 Photo gallery › Download album | All photos of an album by a download link. |
| 6.2 Photo gallery › Share download link | The link expires after 7 days. |
| BR-PAR-038 | Parents see only class updates and photos tagged with their own child or class. |

**SRS Administration** (không có watermark, không có cài đặt tải ảnh; liên quan gián tiếp):

| Mã / Mục | Nội dung (nguyên văn) |
|---|---|
| 4.1 Settings by level | View settings grouped by Fees, Joining & leaving, Daily operations, Learning, Communication; change a setting by scope (country, brand, cluster or selected centres); override for a centre; mark as confirmed. |
| 4.2 Feature switches | Turn feature on per centre or brand: School bus, Enrichment, Photo review, Temporary withdrawal, Admin message check. |
| 1.1 Structure › Create brand | Name, country, logo. |
| BR-ADM-036 | Setting values are inherited from country to brand to cluster to centre. A lower level can override the inherited value, and removing the override restores it. |
| BR-ADM-040 | Centre settings: deposit months…, late cut-off time, operating hours, class update approval and its approver, admin check of teacher messages, visit slots. |
| BR-ADM-041 | HQ settings: invoice draft day, fee reminder days, parent account kept for 6 months after withdrawal, maximum video length, PayNow QR validity. |

**SRS Teacher App, Centre Director App:** Gallery chỉ có xem (album lớp, trẻ, lĩnh vực, sự kiện); không có tải ảnh.

## 3.3 Plane

| Item | Trạng thái | Nội dung |
|---|---|---|
| BBA-180 · 3.8.4.01 | — | Mô tả giống WBS 3.8.4.01. Không có comment. |
| BBA-791 · [BA] BBA-180 | — | Mô tả giống WBS 3.8.4.01. Không có comment. |
| BBA-545 · BBA input: Class updates and photo sharing settings | Todo; BBA owner: Alan (Centre Operations, Marketing) | Xem bảng dưới. Không có comment. |

BBA-545 — nội dung (nguyên văn):

| Nhóm | Nội dung |
|---|---|
| Đã có | Children without media consent must not be photographed or posted (9 Sep). |
| Đã có | Parents can download photos today; in the new app the download link expires after one week (8 and 16 Sep). |
| Đã có | Parents cannot comment under class updates; reactions stay (24 Sep). |
| Còn chờ (per country or centre where different) | Who may post class updates: teachers, Centre Director, HQ? |
| Còn chờ (per country or centre where different) | Should downloaded photos carry a watermark (for example the brand logo)? |

## 3.4 Prototype Lovable

**Parents App › Gallery:**

| Thành phần | Nội dung trên màn hình |
|---|---|
| Nút Download photos | Hai lựa chọn: "Every photo of Emma Tan" và "Everything I can see" (kèm số ảnh, dung lượng). |
| Save to this phone | "Best for one photo or a few — they go straight into your photos app." |
| Generate a link instead | "Best for a lot of photos — we prepare them in the background and give you a link to open on a computer. The link is available for one week." |
| Ghi chú | "…you can request a new one whenever you need, free and as often as you like." |
| Ghi chú | "Your account stays open for 6 months after your child leaves the centre, so there is time to download everything." |
| Xem một ảnh | Nút "Save this photo to my phone". |
| Watermark | Không có. |

**SMS web:**

| Màn hình | Nội dung |
|---|---|
| Learning › Gallery | Nút "Download all (12)"; bấm vào hiện "Download link ready for 12 items · expires 24 Dec 2026" (7 ngày). |
| Administration › Settings | Nhóm Communication chỉ có "Admin checking of teacher-to-parent messages" và "Parent account kept after leaving". Không có cài đặt tải ảnh, hạn link hay watermark. |

## 3.5 Prototype Sprint 6 (Vercel) › Communication settings

| Cài đặt | Mặc định | Trạng thái | Ghi chú trên prototype |
|---|---|---|---|
| Parents can download photos | On | Confirmed | "When off, the Parents App hides photo download." |
| Download link expiry (days) | 7 | Confirmed | "Links expire 7 days after creation by default. Set the number of days for new links." |
| Watermark on downloaded photos | Off | To confirm | "Add the brand logo to downloaded copies. The photo in the gallery stays unchanged." |
| Parent reactions on class updates | On | Confirmed | "Parents can only send a heart. Comments are never available." |

Quy tắc và phân quyền trên prototype:

| Điểm | Nội dung |
|---|---|
| Phụ thuộc | "When downloads are off, watermark and link expiry are paused. Their saved values are retained." Hai cài đặt này hiển thị "Inactive · downloads off". |
| Khoá giá trị | HQ Admin khoá được giá trị đặt ở cấp trên Centre; cấp dưới hiển thị "Locked by HQ at <cấp>". |
| HQ Admin | Mọi cấp (Country, Brand, Cluster, Centre), mọi cài đặt. |
| Brand Manager | Cấp Brand và Centre của brand mình; 4 cài đặt: tải ảnh, hạn link, watermark, reaction. |
| Operations Manager | Cấp Cluster và Centre; 6 cài đặt: duyệt class update, tải ảnh, hạn link, reaction, giờ hoạt động, auto-reply. |
| Centre Director | Cấp Centre của mình; 5 cài đặt: duyệt class update, tải ảnh, hạn link, watermark, reaction. |

## 3.6 LetQuill

| Lần tra | Kết quả |
|---|---|
| 11/12/2026 (ghi trong harness BBA-180) | Cài đặt đặt ở country / brand / cluster / centre, cấp dưới kế thừa trừ khi ghi đè, đổi thì xem tác động và lịch sử. CD tự đổi được quyền bổ sung cho nhân viên centre và công tắc duyệt ảnh. Không tài liệu nào nói watermark. |
| 17/12/2026 | Không đọc được: công cụ hỏi đáp báo lỗi hết credit phía LetQuill; tải tài liệu trực tiếp cần đăng nhập. Cần tra lại khi LetQuill hoạt động. |

# 4. Đối chiếu các nguồn

| Chủ đề | SRS | Plane / BBA | Prototype | FRS-S6-08 hiện tại |
|---|---|---|---|---|
| Phụ huynh tải ảnh | Có: từng ảnh, chọn nhiều, cả album. | "Parents can download photos today." | Có (Parents App, SMS web). | Có. |
| Bật / tắt tải ảnh theo phạm vi | Không nói. | WBS: "download allowed" per centre/country. | Vercel: cài đặt On/Off. | Có (FR bật / tắt). |
| Hạn link tải | 7 ngày, cố định. | "One week". | Lovable: one week, cố định. Vercel: cài đặt, mặc định 7. | Cài đặt số ngày. |
| Watermark | Không có. | Câu hỏi còn mở (BBA-545). | Vercel: Off, To confirm, "brand logo". | Có, mặc định tắt, chờ BBA-545. |
| Tắt tải ảnh thì watermark, hạn link tạm dừng | Không có. | Không có. | Vercel có. | Chưa có. |
| HQ khoá giá trị | Không có. | Không có. | Vercel có. | Chưa có. |
| Brand Manager sửa cài đặt | Không có vai trò "Brand Manager" (gần nhất: HQ Ops / Head of Brand). | Không có. | Vercel có. | Chưa có. |
| CD sửa cài đặt chia sẻ | BR-ADM-040: CD chỉ có cài đặt duyệt class update, kiểm tra tin nhắn… | Không có. | Vercel: CD sửa 5 cài đặt. | CD chỉ sửa cài đặt cấp centre được cấp quyền (chung chung). |

# 5. Phân tích: quản lý theo Country / Brand / Centre

## 5.1 Căn cứ

- Cơ chế chung của SMS: giá trị kế thừa Country → Brand → Cluster → Centre; cấp dưới ghi đè được; bỏ ghi đè thì quay về giá trị kế thừa (BR-ADM-036). Mọi thay đổi xem tác động trước khi lưu và ghi lịch sử (BR-ADM-037).
- SRS đã chia sẵn loại cài đặt theo cấp: Country (BR-ADM-038), Brand (BR-ADM-039), Centre (BR-ADM-040), HQ (BR-ADM-041). Tải ảnh và watermark không nằm trong danh sách cấp Centre.
- BBA-545 hỏi "per country or centre where different": khách chưa nói có khác nhau giữa các nơi hay không.
- Watermark (nếu có) là logo brand; logo là thông tin của Brand (SRS Administration 1.1 › Create brand: name, country, logo).
- Album thuộc lớp, không thuộc giáo viên (BR-LRN-014); lớp thuộc một centre.

## 5.2 Ba phương án

| Phương án | Cách làm | Ưu điểm | Nhược điểm |
|---|---|---|---|
| A. Chỉ theo Country | Mỗi country một giá trị; không ghi đè ở Brand, Centre. | Đơn giản; khớp luật bảo vệ dữ liệu theo quốc gia (PDPA SG, PDPA MY). | Không đáp ứng watermark theo logo từng brand; không theo kịp brand có chính sách riêng. |
| **B. Country + Brand (đề xuất)** | Đặt ở Country, Brand ghi đè được; HQ khoá ở Brand để Centre không ghi đè. Hạn link đặt một giá trị chung ở HQ. | Cùng brand cùng chính sách, phụ huynh có con ở hai centre cùng brand thấy giống nhau; watermark gắn tự nhiên với logo brand; khớp danh sách cấp Centre trong SRS (BR-ADM-040). | Centre có nhu cầu riêng phải xin HQ đổi ở cấp Brand. |
| C. Tới từng Centre (prototype hiện tại) | Mọi cấp đặt được; CD tự đổi ở centre mình. | Linh hoạt nhất. | Dễ lệch chính sách giữa các centre cùng brand; tăng số tình huống phải kiểm thử; lệch SRS (BR-ADM-040); CD tự tắt watermark hoặc mở tải ảnh trái chính sách brand. |

## 5.3 Đề xuất cấp quản lý từng cài đặt (theo phương án B)

| Cài đặt | Bản chất | Cấp đặt giá trị | Centre ghi đè | Người sửa | Lý do |
|---|---|---|---|---|---|
| Parents can download photos | Chính sách bảo vệ hình ảnh trẻ | Country, Brand | Không (HQ khoá ở Brand) | HQ Admin; người phụ trách brand ở cấp Brand | Chính sách theo luật quốc gia và theo brand; không thuộc nhóm cài đặt cấp Centre của SRS. |
| Download link expiry (days) | Tham số kỹ thuật, bảo mật link | HQ (một giá trị toàn hệ thống), mặc định 7 | Không | HQ Admin | SRS và BBA-545 nêu một giá trị cố định (7 ngày / one week); không có nhu cầu khác nhau theo nơi. |
| Watermark on downloaded photos | Nhận diện thương hiệu | Brand | Không | HQ Admin; người phụ trách brand | Nội dung là logo brand, lấy từ hồ sơ Brand. Chờ BBA-545. |
| Parent reactions on class updates | Trải nghiệm phụ huynh | Country, Brand | Không | HQ Admin; người phụ trách brand | Đồng nhất trong brand. (Không thuộc media sharing nhưng prototype gom chung nhóm chia sẻ.) |

Nếu sếp chọn phương án C, giữ nguyên prototype nhưng cần thêm: CD chỉ sửa khi cấp trên chưa khoá; mọi thay đổi ở Centre hiển thị trong cột "Centres different from default" để HQ theo dõi.

## 5.4 Tình huống cần quy tắc

| # | Tình huống | Đề xuất |
|---|---|---|
| 1 | Áp cài đặt của centre nào cho một ảnh. | Centre của lớp gắn với ảnh (album thuộc lớp, BR-LRN-014). |
| 2 | Trẻ chuyển centre; ảnh cũ ở centre cũ. | Ảnh cũ theo cài đặt centre của lớp cũ (cùng quy tắc #1). Với phương án B, chỉ khác khi hai centre khác brand hoặc khác country. |
| 3 | Phụ huynh có con ở hai centre khác cài đặt; chọn "Everything I can see". | Link chỉ gồm ảnh được phép tải; màn hình báo số ảnh không tải được. |
| 4 | Tắt tải ảnh khi phụ huynh đã có link chưa hết hạn. | Link ngừng hoạt động ngay (ưu tiên bảo vệ hình ảnh trẻ). Cần BBA xác nhận. |
| 5 | Đổi số ngày hạn link. | Chỉ áp cho link tạo sau khi đổi (theo prototype). |
| 6 | Bật watermark khi đã có link tạo trước đó. | Áp cho lần tải sau thời điểm bật; ảnh đã tải về máy không đổi; link đã tạo giữ nguyên tới khi hết hạn. Cần BBA xác nhận. |
| 7 | Tắt tải ảnh. | Watermark và hạn link tạm dừng, giữ giá trị đã lưu (theo prototype). |
| 8 | Trẻ không có media consent. | Không được gắn vào ảnh (BR-LRN-009), nên không có trong ảnh phụ huynh khác tải về theo trẻ. Ảnh chụp chung cả lớp vẫn cần quy trình riêng (ngoài phạm vi FRS này). |
| 9 | Trẻ rời trường. | Tài khoản phụ huynh giữ 6 tháng để tải ảnh (BR-ADM-041, prototype Parents App); ảnh gỡ khỏi album phụ huynh theo quy tắc lưu trữ (WBS 3.4.1.02). |
| 10 | Tên vai trò "Brand Manager" trên prototype. | SRS không có vai trò này; gần nhất là "HQ Ops / Head of Brand". Cần thống nhất tên trước khi đưa vào FRS. |

# 6. Câu hỏi cần chốt

| # | Câu hỏi | Gửi |
|---|---|---|
| 1 | Chọn phương án quản lý A, B hay C (mục 5.2)? | Sếp |
| 2 | Ảnh tải về có watermark không; nếu có, nội dung (logo brand?), vị trí, áp cho ảnh đơn hay cả link tải? | BBA (BBA-545) |
| 3 | Cài đặt tải ảnh có khác nhau giữa country, brand hay centre không? | BBA (BBA-545 hỏi "per country or centre where different") |
| 4 | Hạn link cố định 7 ngày hay cho cấu hình? | BBA / sếp |
| 5 | Tắt tải ảnh thì link đang còn hạn có ngừng ngay không (tình huống #4)? | BBA |
| 6 | Vai trò được sửa cài đặt chia sẻ: Brand Manager / Head of Brand, CD có được sửa không? | Sếp |

# 7. Việc tiếp theo

1. Sếp chốt phương án quản lý (câu 1) và vai trò được sửa (câu 6).
2. Theo dõi BBA-545 cho câu 2, 3, 5; tra lại LetQuill khi công cụ hoạt động.
3. Cập nhật FRS-S6-08: thêm quy tắc phụ thuộc tải ảnh – watermark – hạn link, khoá giá trị (nếu chọn B hoặc C có khoá), ma trận người sửa, các tình huống ở mục 5.4; bôi vàng phần sửa và đẩy Drive.
