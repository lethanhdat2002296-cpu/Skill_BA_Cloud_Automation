# Lịch sử hỏi đáp — BBA Sprint 4

> Ghi lại từng câu hỏi của user và câu trả lời của Claude, theo thứ tự thời gian. Mới nhất ở cuối.

---

## 22/11/2026 — Làm lại tài liệu BBA-71 → BBA-77

**User:**
> Tạm thời đã ổn.
> Giờ các tài liệu từ BBA-71 đến BBA-77
> 1. Theo format của các tài liệu trước
> 2. Nội dung làm kỹ theo tiêu đề của task.
> 3. Khi tham khảo Prototype và test thử trên đó. Các tính năng nào không dính líu đến nội dung của task thì bỏ qua không mô tả nó
> 4. Mỗi câu hỏi của tao và câu trả lời của mày hãy lưu history lại trên github nhé.

**Claude:**
Đã viết lại 7 tài liệu theo format BBA-50/66/51/52 (mỗi tính năng một User Story; FR ngắn, quy tắc ở BR/VAL/DATA; bỏ mục Giả định và Tài liệu tham khảo; câu hỏi đã có câu trả lời thì xoá). Đã đọc comment của Hải trên Drive, task trên Plane và thử trên prototype; tính năng không thuộc task thì bỏ. Mới sửa trên máy, chưa đẩy Drive / Git (chờ "update").

| Ticket | User Story | Thay đổi chính |
|---|---|---|
| BBA-71 Consent | 3: danh sách consent của trẻ theo phiên bản; tạo và gửi; gửi lại và nhắc | Theo comment Hải; bỏ Consent compliance, phát hành phiên bản mới, rút lại, checklist; nhắc tối đa 1 lần/ngày; chỉ sửa consent khi chưa ai trả lời (prototype) |
| BBA-72 Bulk promotion | 3: chọn lớp đích và ngày hiệu lực; xem trước trẻ và tác động; xác nhận và kết quả | Theo comment Hải: lớp cũ giữ danh sách trẻ, cập nhật trạng thái trẻ trong lớp và trạng thái lớp; tạo lớp đích ngay trong luồng (prototype) |
| BBA-73 Handover | 3: ghi người đưa; ghi người đón; quản lý thông tin đưa / đón | Theo comment Hải: ghi nhận và quản lý trên SMS; bỏ iPad / mất mạng; không ấn định sáng / chiều |
| BBA-74 Temperature | 3: ghi lần đo; cảnh báo sốt và lần đo còn thiếu; xem, sửa, phụ huynh xem | Bỏ °F, Bluetooth, iPad, xuất Excel |
| BBA-75 Late flag | 3: giờ chốt; tự đánh dấu Late nội bộ; báo cáo đến muộn | Bỏ đón muộn; thêm OQ về "Mark late — teacher judgement" của prototype |
| BBA-76 Overview today | 2: bảng tổng hợp theo Centre / brand; mở xuống lớp | District Manager → Cluster Head |
| BBA-77 Attendance correction | 3: sửa trạng thái; sửa giờ; lịch sử sửa | Thêm Void có lý do + xác nhận, Absent cần lý do và người báo (prototype) |

---

## 22/11/2026 — Update BBA-71 → BBA-77 lên Drive

**User:**
> Update lên drive

**Claude:** Kiểm tra Drive: 7 file không có chỉnh sửa mới. Xuất Word, gắn lại comment của Mỹ Hải (BBA-71: 2, BBA-72: 2, BBA-73: 3). Upload 7 file mới vào thư mục Drive 1uZpPo7…, file cũ vào thùng rác; cập nhật `_drive.json`; commit Git; thay link trên Plane.

| Ticket | File mới |
|---|---|
| BBA-71 | [FRS] BBA-71-3.1.4.01_Consent_Status_Per_Child_V0.4_VI.docx |
| BBA-72 | [FRS] BBA-72-3.1.5.01_Bulk_Class_Promotion_V0.3_VI.docx |
| BBA-73 | [FRS] BBA-73-3.2.1.01_Handover_Recording_V0.3_VI.docx |
| BBA-74 | [FRS] BBA-74-3.2.1.02_Temperature_Readings_V0.3_VI.docx |
| BBA-75 | [FRS] BBA-75-3.2.1.03_Late_Flag_Internal_V0.2_VI.docx |
| BBA-76 | [FRS] BBA-76-3.2.1.06_Centre_Brand_Overview_Today_V0.2_VI.docx |
| BBA-77 | [FRS] BBA-77-3.2.1.07_Attendance_Correction_V0.2_VI.docx |

---

## 23/11/2026 — BBA-71: sửa theo bản user chỉnh trên Drive

**User:**
> BBA-71 thay đổi chút ít
> 1. Hiện tại, tao có update lại câu từ trong tài liệu => Dựa vào đó update lại nội dung
> 2. Bổ sung thêm thông tin tại US-001, toàn bộ thông tin ở tab Document cho phép toàn bộ giáo viên xem kể cả khi bé chuyển lớp khác. Dựa vào câu từ tao viết hãy mô tả cho chỉnh chu lại nhé
> 3. Chỉ gửi thông tin lại cho phụ huynh khi hết hạn, không gửi lại cho phụ huynh khi họ từ chối
> 4. Ngoài ra, đánh số thứ tự lại giúp tao

**Claude:** Lấy bản Drive (user sửa 23/11 02:02) làm gốc, giữ nguyên câu chữ user sửa. Bổ sung US-001: FR-003, BR-004 (mọi giáo viên xem toàn bộ tab Documents, kể cả khi trẻ chuyển lớp; chỉ xem), luồng thay thế, AC-006, AC-007, dòng Teacher ở mục 4. Gửi lại chỉ khi Expired: BR-009 viết lại, nút Send again chỉ hiện với Expired, thêm AC-020 (Declined không gửi lại), sửa mục 3, mục 5, thuật ngữ. Gỡ tham chiếu tới BR-004, BR-006, BR-007 đã xoá; bỏ AC "Primary contact only". Đánh số lại: FR-001..011, BR-001..009, VAL-001..003, DATA-001..003, AC-001..020. Chưa đẩy Drive / Git (chờ "update").

---

## 23/11/2026 — BBA-71, BBA-73: bổ sung theo file Excel câu hỏi phản hồi

**User:**
> (đính kèm BBA_SMS_S4 — Tổng hợp câu hỏi phản hồi.xlsx) Cập nhật tiếp về BBA-71
> 1. Dựa vào file Excel tao mới gửi. Check từ "Q-73-04 đến Q-73-15" rồi bổ sung thêm vào tài liệu nhé. không bịa thêm ra nha
> Sửa thông tin lại BBA-73
> 1. Tài liệu này đang chỉ mô tả thông tin hệ thống ghi nhận khi có người đưa và người đón trẻ ở trên SMS. Không mô tả thông tin như tạo người đưa người đón trẻ như nào. Chỉ mô tả xem màn hình đó lưu các thông tin gì của trẻ khi được đưa đi đón về
> 2. Check thêm trong file excel từ "Q-75-02 đến Q-75-12" để bổ sung thêm thông tin

**Claude:**
- BBA-71: bổ sung từ Q-73-04, 06, 07, 08, 09, 10, 11, 12, 14 (loại consent theo brand / Crossroad; người nhận theo lớp hoặc cả Centre, cả hai phụ huynh hoặc người liên hệ chính; Announcement kèm link, email tuỳ chọn, nhóm "Surveys + Consents"; câu trả lời về SMS và tick checklist; giáo viên chỉ thấy consent lớp mình ở Surveys & consents; thẻ tổng quan bấm vào chỉ hiện trẻ chưa trả lời; năm học tháng 1–12, Crossroad gia hạn đầu năm; nhiều consent mở cùng lúc; lưu phiên bản và thời điểm đồng ý). Câu chưa phản hồi đưa vào OQ (Q-73-09, Q-73-11, Q-73-12 phần gia hạn, Q-73-06 phần consent gửi sau). Q-73-13 (rút consent, chặn ảnh) không thêm vì ngoài phạm vi; Q-73-15 DOTB tự quyết. Không có Q-73-05 trong file. Đánh số lại.
- BBA-73: chỉ mô tả thông tin màn hình ghi nhận khi trẻ được đưa đến / đón về; bỏ phần chờ duyệt người đón và OQ về người duyệt. Bổ sung từ Q-75-02, 04, 08, 10, 12: ảnh giao nhận bắt buộc, phụ huynh xem ảnh; trẻ đi xe mỗi trẻ một bản ghi, một ảnh; người đưa có thể là người giúp việc; không override. OQ mới: khoảng chỉnh giờ (Q-75-08), thời gian lưu ảnh (Q-75-12). Gộp sửa của user trên Drive (tên tài liệu, phiên bản 0.1). Đánh số lại.
- Chưa đẩy Drive / Git (chờ "update").

---

## 23/11/2026 — Update BBA-71, BBA-73; sửa BBA-74 (SMS chỉ hiển thị)

**User:**
> update BBA-71 và BBA-73 lên drive
> Trong khi Update 2 tài liệu trên. Tài liệu BBA-74 cũng cần thay đổi như sau
> 1. Phần đo và nhập nhiệt độ sẽ ở trên App. Còn SMS sẽ hiển thị thông tin từ App lên => Đối với tài liệu này sẽ mô tả thông tin hiển thị chứ không đi mô tả chức năng trên SMS
> 2. Check trong File excel đó luôn "Q-76-05 đến Q-76-06" để update thêm thông tin. Lưu ý, hệ thống SMS trong tài liệu này chỉ hiển thông tin không đề cập đến việc sửa hay xóa gì trên SMS nha

**Claude:**
- BBA-71, BBA-73: kiểm tra Drive (BBA-71 chỉ đổi tên file, BBA-73 đã gộp trước đó), upload bản mới (V0.1), file cũ vào thùng rác, commit e9dbdb9, thay link Plane.
- BBA-74: viết lại thành tài liệu hiển thị: 3 US (hiển thị lần đo trên bảng điểm danh; cảnh báo sốt và trẻ còn thiếu lần đo; chi tiết lần đo trong ngày ở Day record). Bỏ thêm / sửa / xoá trên SMS, Sign in nhập nhiệt độ, Parent App chuyển ra ngoài phạm vi. Q-76-05: dải nhập trên App (mặc định 36.5, dải nhanh 36.3–36.7, thang 36–40, "Enter manually") ghi vào BR-003; phần nhập ngoài thang cảnh báo hay chặn → OQ-04. Q-76-06: giá trị Bluetooth sửa được trên App, SMS hiện cách đo và nhãn đã sửa (BR-008). Giữ sửa của user trên Drive (tên, phiên bản 0.1, "Parent App", "sức khỏe"). Chưa đẩy Drive / Git.

---

## 23/11/2026 — HTML giao diện BBA-73; update BBA-74

**User:**
> Output UX/UI của BBA-73 ra HTML tao xem
> và Update BBA-74 lên drive nhé

**Claude:**
- BBA-74: Drive không có sửa mới; upload [FRS] BBA-74-3.2.1.02_Temperature_Readings_V0.1_VI.docx (1nTld6QjLYq4zezJWGwXd0YmPVBg8bQsP), file cũ vào thùng rác, commit c439f7c, thay link Plane.
- BBA-73: tạo giao diện nháp `projects/bba/_review/sprint4-qa/frd-draft/BBA-73_giao-dien-nhap.html` (4 màn: Class attendance cột Handover, Sign in, Sign out, Handover sửa; 13 trạng thái), ghi chú dẫn mã FR/BR theo FRS. File nháp, chưa đẩy Git.

---

## 23/11/2026 — Động não BBA-73: SMS chỉ ghi nhận thông tin ra vào từ App

**User:**
> Cần mày động não phần tài liệu này giúp tao. Đối với tài liệu FRS BBA-73 này, hệ thống SMS ghi nhận thông tin từ App lưu thông tin đưa đón của trẻ như thế nào trên SMS.
> Trên SMS không có tạo hay sửa hay xóa thông tin đưa đón. Chỉ quản lý thông tin ra vào của trẻ thôi

**Claude:** Đề xuất khung mới (chưa sửa tài liệu): App ghi nhận, SMS nhận và hiển thị. 3 US: (1) SMS nhận và lưu lượt ra / vào từ App; (2) xem thông tin ra vào trên bảng điểm danh (chỉ đọc); (3) xem chi tiết ra vào trong ngày của một trẻ và các lần "Not on the list". Bỏ toàn bộ popup Sign in / Sign out / Record và VAL nhập liệu trên SMS. Nêu 4 điểm cần user chốt (sửa giờ ở BBA-77, thông báo phụ huynh, thông tin thiết bị, xem lịch sử nhiều ngày).

---

## 23/11/2026 — BBA-73: chỉ giữ US xem thông tin ra vào

**User:**
> 1. Bỏ Us-001 cái này tao không quan tâm hệ thống sync giữa SMS và App
> 2. Giữ lại Us-002
> 3. Bỏ luôn Us-003

**Claude:** Viết lại BBA-73 còn 1 US: "Xem thông tin ra vào của trẻ" trên Class attendance (chỉ xem): giờ vào / ra, Dropped off by, Picked up by (tên · quan hệ; Someone else; Bus driver / Bus attendant), ảnh giao nhận, lọc theo xe. FR-001..003, BR-001..006, DATA-001, AC-001..009. Bỏ toàn bộ Sign in / Sign out / Record, VAL nhập liệu, đồng bộ App–SMS, Day record, Not on the list. OQ còn 2 (phụ xe trong danh sách đón; thời gian lưu ảnh). Giữ anchor comment của Hải (BR-002). Chưa đẩy Drive / Git; HTML nháp chưa vẽ lại.

---

## 23/11/2026 — Update BBA-73

**User:**
> update bba-73

**Claude:** Drive có sửa lúc 03:15 (trên bản 3 US cũ). Gộp phần còn áp dụng vào bản 1 US: tên tính năng "BBA-73 Handover recording"; người đưa chỉ là phụ huynh / Someone else / tài xế xe bus; "xe bus"; bỏ mục Câu hỏi mở; không còn comment để gắn. Upload [FRS] BBA-73-3.2.1.01_Handover_Recording_V0.1_VI.docx (1wG-LSBiHVKpttH8YqdRe24iu5xLZ4TYx), file cũ vào thùng rác, commit, thay link Plane.

---

## 23/11/2026 — Dịch BBA-51, BBA-52 sang tiếng Anh

**User:**
> Dịch BBA-51 và BBA-52 sang tiếng anh nhé. Không push lên Plane

**Claude:** Bản tiếng Việt trên Drive có sửa lúc 04:26 (BBA-51 bỏ US "Xem thiết lập", còn 1 US / 1 AC; BBA-52 bỏ mục Câu hỏi mở, đổi AC-005, rút gọn mục đích). Đồng bộ bản VI trong repo theo Drive (sửa "Depedencies", US-002 → US-001 ở mục 5 của BBA-51), rồi dịch sang tiếng Anh: `2.8_Impact_Preview_Before_Change.md`, `2.8_Change_Request_Second_Approval.md` (ghi đè bản tiếng Anh cũ 14/11). Không đụng Plane. Chưa đẩy Drive / Git.

---

## 23/11/2026 — Update bản tiếng Anh BBA-51, BBA-52

**User:**
> Update vô folder này. Vẫn giữ file TV lại (thư mục: https://drive.google.com/drive/folders/1KqkgghHymUu7T9_xco51AIjnoSufVg7_)

**Claude:** Upload 2 file tiếng Anh vào thư mục trên: [FRS] BBA-51-1.3.1.02_Impact_Preview_Before_Change_V0.1_EN.docx (1FiL7-K-6ecTxxne8HKM1xxHVRI0WREDq), [FRS] BBA-52-1.3.1.03_Change_request_and_second_approval_V0.1_EN.docx (12sViWlFTOipQ1_DGcgGUQtgsxUUprVfB). File tiếng Việt giữ nguyên, không xoá gì trên Drive. Commit bản EN + VI đồng bộ + `_drive.json`. Không đụng Plane.

---

## 23/11/2026 — BBA-73, BBA-74: SMS cho thêm / sửa / xoá

**User:**
> Quay lại tài liệu BBA-73 và 74
> 1. Tao mới trao đổi lại với sếp: Hệ thống SMS vẫn cho phép người dùng thêm, xóa, sửa => Ngoài việc lấy thông tin từ App, cho người dùng được phép thêm xóa sửa
> 2. Đối với BBA-73. Nhớ chỉ tập trung vào thông tin là Đón và Đưa thôi nhé
> 3. Đối với BBA-74. Nhớ chỉ tập trung vào thông tin đo sốt cho trẻ

**Claude:** Lấy bản Drive làm gốc (BBA-73 sửa 03:49: "attendance", bộ lọc "Bus"; BBA-74 sửa 03:35: còn 1 US xem lần đo, bỏ cảnh báo sốt / Day record / OQ / Phụ lục B — giữ nguyên các chỗ bỏ).
- BBA-73: US-001 xem thông tin đưa / đón (từ App và SMS); thêm US-002 thêm, sửa, xoá người đưa / người đón và giờ trên SMS (người đưa: phụ huynh / Someone else / tài xế; người đón chỉ trong danh sách, không override; giờ hợp lệ; xoá đưa thì xoá cả đón; lịch sử). OQ: khoảng thời gian sửa, ảnh khi thêm trên SMS, lý do khi sửa / xoá. Bỏ trạng thái điểm danh khỏi phạm vi.
- BBA-74: US-001 xem lần đo (từ App và SMS); thêm US-002 thêm, sửa, xoá lần đo trên SMS (dải nhập Q-76-05, Extra cần lý do, giờ hợp lệ, sửa được cả giá trị Bluetooth Q-76-06, lịch sử). OQ: ngoài thang chặn hay cảnh báo; lý do / khoảng thời gian khi sửa xoá.
- Chưa đẩy Drive / Git.

---

## 23/11/2026 — Update BBA-73, BBA-74

**User:**
> Update lên Drive để tao xem nhé

**Claude:** Drive không có sửa mới. Upload BBA-73 (1i-g3BA5Is9mJHpgVYb4o30pgNa2_KdSq) và BBA-74 (1MRxzS8VQaQcH_in8og50nCp1JWdaNhTI) vào thư mục 1uZpPo7…, file cũ vào thùng rác, commit, thay link Plane.

---

## 25/11/2026 — BBA-73, BBA-74 theo UX/UI V13

**User:**
> (đính kèm BBA-73-74_Version_moi.html) Chỗ tài liệu BBA-73 và BBA-74. Sửa thông tin lại theo UX/UI mới nhất tao gửi cho mày. Nhưng vẫn tuân thủ theo các nguyên tắc khi viết FRS mà tao nói mày nhé. Với lần này thay đổi chút là mày không được phép update lên Plane nữa nhé

**Claude:** Đọc UX/UI V13 (tab Attendance và Temperature, sửa trên dòng, Changelog, Round config) và bản user sửa trên Drive (BBA-73 08:06: giờ tự ghi, OQ còn 1; BBA-74 09:00: ô nhiệt độ mặc định trống, bỏ OQ).
- BBA-73: 2 US — xem thông tin đưa / đón (bảng Attendance results, lọc, ảnh bàn giao lúc đón) và thêm / sửa / xóa trên dòng (lý do bắt buộc, Someone else popup, quy tắc nhập cùng nhau, đón sau đưa, chỉ khi Có mặt, Changelog từng trường). Sửa Kết quả / Hủy kết quả để ở BBA-77; bỏ bộ lọc xe bus (V13 không có).
- BBA-74: 4 US — xem lần đo (tab Temperature, x of 3, ≥37.5 tô đỏ), thêm lần đo (dòng mới + popup từ Attendance), sửa / xóa nhiều dòng / Changelog, cấu hình danh mục Round.
- Không đụng Plane từ lần này. Chưa đẩy Drive / Git.

---

## 25/11/2026 — Update BBA-73, BBA-74 (V13)

**User:**
> Update lên drive nhé

**Claude:** Drive không có sửa mới. Upload BBA-73 (17sT9eCHW1GcVRu9iLBpc4-BVUmgNaRT5) và BBA-74 (1s7BQ0UyeHED89EV3kT27JQrKmegyR05y) vào thư mục 1uZpPo7…, file cũ vào thùng rác, commit Git. Không cập nhật Plane (theo yêu cầu).

---

## 25/11/2026 — BBA-73, BBA-74 theo mẫu BBA-79 và Figma

**User:**
> (đính kèm FRS_BBA-79-3.2.5.01_Staff_Clock_In_Out_v0.1.docx, link Figma node 1417-17) Tài liệu 73 và 74 nó na ná như tài liệu BBA-79 kèm theo cái link figma. Thế nên là hãy dựa vào 2 thông tin mới rồi update lại 73 và 74 nhé

**Claude:** Đã đọc FRS BBA-79 (Signed-off). Không mở được link Figma: tài khoản Figma đang kết nối không có quyền vào file (lỗi "don't have edit access"). Chưa sửa tài liệu; nêu hướng sửa theo mẫu BBA-79 và xin quyền / ảnh xuất từ Figma.

---

## 25/11/2026 — BBA-73, BBA-74 theo khung BBA-79 (không dùng Figma)

**User:**
> Không cần phải xem trong Figma đâu

**Claude:** Viết lại BBA-73, BBA-74 theo khung FRS BBA-79 (Signed-off), vẫn tiếng Việt.
- BBA-73: US-001 Xem và xuất thông tin đưa / đón (tìm, lọc Centre / lớp / ngày, ảnh lúc đưa và lúc đón, trẻ đang ở trường, xuất theo khoảng ngày, mục 8 cột xuất); US-002 Ghi và sửa trên SMS (không cần lý do / duyệt, không giới hạn thời gian như BBA-79; giữ các quy tắc người đưa / người đón và giờ).
- BBA-74: US-001 Xem lần đo (tab Temperature, lọc Brand / Centre / lớp / ngày, tìm tên, mỗi lần đo một dòng, x of 3, ≥37.5 tô đỏ); US-002 Thêm / sửa / xóa / View audit (thêm từ dòng điểm danh hoặc tab; Measurement method Manual / Device; sửa xóa không cần lý do; giữ 36.0–40.0, Extra cần lý do, giờ hợp lệ). Bỏ cấu hình Round và bỏ "lý do bắt buộc" của bản V13.
- Không đụng Plane. Chưa đẩy Drive / Git.

---

## 26/11/2026 — Update BBA-73, BBA-74 (khung BBA-79)

**User:**
> Update lên drive nhé

**Claude:** Drive không có sửa mới. Upload BBA-73 (1Wggw3KEZeFsP3LLHMGoSbWiRcz13yEgN) và BBA-74 (19CDqUSUd-nH8byRIh8zffQ6AZq15RMHM) vào thư mục 1uZpPo7…, file cũ vào thùng rác, commit Git. Không cập nhật Plane.

## 26/11/2026 — Quay lại BBA-72 và BBA-67 (trong lúc chờ duyệt 73, 74)

**Hỏi:** BBA-67 mô tả tổng quan các tab trong hồ sơ trẻ dựa vào zip FRS đã duyệt, có mô tả quyền sửa / Edit nếu tab có, viết tiếng Việt. BBA-72 (lên lớp): đọc folder SRS trên Drive; FRD chỉ mô tả tổng quát, nghiệp vụ để ở BR và VAL. Nghiên cứu ems.help.dotb.vn để bổ sung.

**Trả lời:**
- BBA-67: file mới `BBA-67_Child_Record_Tabs_VI.md` — 9 US cho 9 tab (Enrolment, Enrichment, Guardians, Attendance, Finance, Health, Communication, Documents, History), mỗi tab: nội dung tổng quan + thao tác theo quyền + module sở hữu; chi tiết trỏ sang BBA-66/68/69/70/71/73/74. Theo góp ý chị Hải: liệt kê đủ tab của prototype, bỏ "Mô tả của task", Enrolment = lịch sử quá trình ghi danh. OQ-01: tab Communication có nhắn tin trực tiếp (prototype có Reply/Send, bản cũ ghi chỉ đọc). OQ-02: chặn gỡ Primary contact duy nhất?
- BBA-72: viết lại FR ngắn (8 FR), nghiệp vụ dồn vào 14 BR / 4 VAL; giữ chỉnh sửa trên Drive (tiêu đề, US-001, FR-003, version 0.1); bổ sung từ SRS Children & Families (mã lớp duy nhất trong Centre + năm học, lớp có trẻ chỉ đóng không xoá); OQ-06: SRS P6 cho đổi lớp đích từng trẻ.
- ems.help.dotb.vn: không đọc được từ môi trường cloud (proxy chặn / không phân giải được tên miền).
- Chưa đẩy Drive / Git tài liệu, chờ "update".

## 26/11/2026 — Hỏi về BR-010 của BBA-73

**Hỏi:** "Giờ đến đi cùng người đưa, giờ về đi cùng người đón. Chỉ ghi được thông tin đón khi đã có thông tin đưa; giờ về không sớm hơn giờ đến." — không hiểu.

**Trả lời:** BR-010 (US-002) gộp 3 quy tắc khi ghi/sửa trên SMS: (1) có giờ thì phải có người (VAL-004, AC-017); (2) phải có thông tin đưa trong ngày mới ghi được thông tin đón (VAL-005, AC-018); (3) giờ về bằng hoặc sau giờ đến (VAL-006, AC-019). Ý (2), (3) là BA suy luận, không có trong Excel / V13 / BBA-79. Đề xuất viết lại thành 3 gạch đầu dòng; chờ user chọn giữ hay bỏ ý (2), (3).

## 26/11/2026 — Viết lại BR-010 BBA-73 cho dễ hiểu

**Hỏi:** Ghi lại BR-010 cho dễ hiểu.

**Trả lời:** BR-010 mới: "Khi nhập thông tin đưa đón: (1) Nhập giờ trẻ đến thì phải chọn ai đưa trẻ đến; nhập giờ trẻ về thì phải chọn ai đón trẻ về. (2) Trẻ chưa có giờ đến thì chưa nhập được giờ về. (3) Giờ về phải sau giờ đến." VAL-005 và AC-018 đổi thông báo thành "Trẻ chưa có giờ đến, chưa nhập được giờ về." Chỉ sửa repo, chưa đẩy Drive.

## 26/11/2026 — Không tự ý bịa

**Hỏi:** "Với đừng tự ý bịa ra"

**Trả lời:** BBA-73: BR-010 chỉ còn "Nhập giờ trẻ đến thì phải chọn ai đưa trẻ đến; nhập giờ trẻ về thì phải chọn ai đón trẻ về."; bỏ quy tắc tự suy (phải có giờ đến mới nhập giờ về; giờ về sau giờ đến) cùng VAL và AC tương ứng; đánh số lại (6 VAL, 18 AC). BBA-67: bỏ chi tiết tự suy (Export theo bộ lọc, nhãn chờ trả lời mất sau khi gửi). Chưa đẩy Drive.

## 26/11/2026 — BR-010 BBA-73 theo câu của user

**Hỏi:** "Nhập thông tin điểm danh của trẻ phải có giờ đến và giờ đi và người đưa đón của trẻ"

**Trả lời:** BR-010 = "Nhập thông tin điểm danh của trẻ phải có giờ đến, giờ về, người đưa và người đón của trẻ." VAL-004 = thiếu một trong bốn thông tin thì không lưu; 4 trường đổi thành bắt buộc. Hỏi lại: trẻ mới đến, chưa về thì có lưu được giờ đến trước không.

## 26/11/2026 — Update BBA-72 và BBA-67 lên Drive

**Hỏi:** "Update BBA-72 và 67 lên drive đi"

**Trả lời:** Drive không có sửa mới (72: 22/11 13:27, 67: 18/11). Upload vào thư mục 1uZpPo7…: BBA-72 → 1DcRS8KItpdOTWs_PIS-Cy1N3f20Idmu_ (1 comment chị Hải), BBA-67 → 1ggBSCBBbjINkhn_yep2vQ_UFHZsTX1ed (3 comment chị Hải). File cũ 1VT7dKxX…, 1XvEUZcj… vào thùng rác. Cập nhật _drive.json, commit Git. Không cập nhật Plane. BBA-73 (BR-010) chưa đẩy, chờ user xác nhận.

## 26/11/2026 — BBA-72 điều chỉnh theo comment trên Drive và Excel Q-74-06..Q-74-15

**Hỏi:** Sửa BBA-72 theo comment trên Drive, cập nhật lại toàn bộ; đối chiếu Excel Q-74-06 đến Q-74-15.

**Trả lời:** Comment: (1) bỏ tạo lớp trong luồng — lớp đích phải tạo trước ở Classes bởi người có quyền; chưa có lớp thì báo theo prototype, không tiếp tục; (2) nguồn của "tác động" = bước Impact trên prototype + Q-74-11 (DOTB tự quyết); (3) user đổi Actions → Edit. Excel: Q-74-08 sĩ số chỉ cảnh báo, CD cấu hình; Q-74-09 hoá đơn đã phát hành không void, điều chỉnh bằng credit note; Q-74-10 thread cũ inactive giữ tới khi rời trường; Q-74-12/13 DOTB tự quyết (lỗi từng trẻ, Retry). Câu chưa trả lời → OQ-01 (lên lịch/huỷ, ngày quá khứ), OQ-02 (đóng lớp), OQ-03 (trạng thái đủ điều kiện), OQ-04 (thông báo), OQ-07 (đề xuất lớp đích), OQ-08 (học phí từ ngày nào), OQ-09 (thời điểm chuyển điểm danh/thread). Bỏ các quy tắc không có nguồn: chặn ngày quá khứ, trẻ có thay đổi chờ hiệu lực, tự đóng lớp. Thêm Phụ lục C nguồn đối chiếu. Chưa đẩy Drive.

## 26/11/2026 — Update BBA-72 lên Drive

**Hỏi:** "Update BBA-72 lên nhé còn BBA-73 không cần"

**Trả lời:** Drive không có sửa mới sau lần đọc comment. Upload BBA-72 → 1nc2zHpfVmDJrLh4gmdFZI4fuLgVMrP1L (giữ comment chị Hải ở BR-012; comment của user đã xử lý nên không chuyển). File cũ 1DcRS8KI… vào thùng rác; cập nhật _drive.json; commit Git. BBA-73 không đẩy. Không cập nhật Plane.

## 26/11/2026 — BBA-73 theo file user gửi (FRS_BBA-73…V0.1_VI)

**Hỏi:** (1) BR-004 viết lại dễ hiểu (người đưa không có trong danh sách → chọn Someone else, nhập thông tin); (2) UI thêm "Nhiệt độ đưa / đón", "Lý do khi chỉnh sửa"; (3) US-002 chỉ thêm thông tin, không sửa; mọi lần thêm phải có lý do và qua duyệt.

**Trả lời:** Viết lại BBA-73 từ file user gửi. BR-004 chia 3 trường hợp người đưa + người đón. US-001: thêm cột Nhiệt độ lúc đưa / lúc đón (theo BBA-74) và Lý do (thông tin thêm trên SMS). US-002 đổi thành "Thêm thông tin đưa / đón": chỉ thêm thông tin còn thiếu, không sửa / xoá (BR-008); lý do bắt buộc theo BBA-77 (BR-011, VAL-005); qua duyệt theo BBA-53 / My approvals BBA-52, chỉ ghi nhận khi được duyệt (BR-012); lịch sử có lý do, người duyệt, kết quả (BR-013). Không đưa lại 2 quy tắc tự suy (phải có đưa trước đón, giờ về sau giờ đến). OQ-01: chỉ thêm phần đón khi App đã có phần đưa? OQ-02: hiển thị trạng thái chờ duyệt? Chưa đẩy Drive.

## 26/11/2026 — BBA-73 tách quy tắc người thân và xe bus

**Hỏi:** Tách người thân và bus driver ra riêng, không chung một rule.

**Trả lời:** BR-004 tách thành 3: BR-004 người đưa là người thân / Someone else; BR-005 xe bus (Bus driver đưa, Bus attendant đón, kèm số xe, chỉ khi trẻ đi bus); BR-006 người đón chỉ từ danh sách người được phép đón. Bỏ BR trùng ở US-002, đánh số lại (14 BR). Chưa đẩy Drive.

## 26/11/2026 — Giải thích OQ-01, OQ-02 BBA-73

**Hỏi:** OQ-01 và OQ-02 đọc không hiểu.

**Trả lời:** Viết lại bằng ví dụ. OQ-01: App đã ghi phần đến, chỉ thiếu phần về — SMS cho nhập riêng phần về, hay bắt buộc đủ 4 thông tin? OQ-02: đã gửi duyệt mà chưa duyệt — danh sách chưa hiện gì, hay hiện kèm nhãn "Chờ duyệt"? Đã sửa câu chữ trong file.

## 26/11/2026 — Chốt OQ-01, OQ-02 BBA-73

**Hỏi:** Tài liệu chỉ cho bổ sung, không sửa; câu hỏi về sửa đưa qua BBA-77. OQ-02 không cần, bỏ qua, cứ nhập xong là được.

**Trả lời:** BR-011: chỉ nhập phần còn thiếu, phần đã có giữ nguyên; sau khi thêm phải đủ giờ đến, giờ về, người đưa, người đón; sửa thuộc BBA-77. VAL-004 và 4 trường đổi theo; thêm AC chỉ nhập phần về khi App đã có phần đến. Bỏ OQ-02 và câu "danh sách chưa hiện thông tin mới" ở AC; xoá mục Câu hỏi mở; Phụ lục thành mục 7. Chưa đẩy Drive.

## 26/11/2026 — BR-010/011 BBA-73: chỉ thêm mới

**Hỏi:** BBA-73 chỉ được thêm mới, không xoá hay sửa bất kỳ cái gì, kể cả khi đã có thông tin điểm danh buổi sáng.

**Trả lời:** BR-010 = "Trên SMS chỉ được thêm mới thông tin đưa / đón; không được sửa hay xoá bất kỳ thông tin nào đã có, kể cả khi trẻ đã có thông tin điểm danh buổi sáng." BR-011 chỉ còn: sau khi thêm phải đủ giờ đến, giờ về, người đưa, người đón. Bỏ câu "sửa thuộc BBA-77" khỏi BR-011. Chưa đẩy Drive.

## 26/11/2026 — Update BBA-73 lên Drive

**Hỏi:** "Update nhé"

**Trả lời:** Drive (03:38) là bản user gửi, đã gộp; không có comment. Upload vào thư mục user đã chuyển file tới (18AJ7fN7O118NO3zuQGpF5ZmlaYgtNTJ5) → 1yWEvT7yfDM4k79MhlhsJ7F-Pa4-TTQK6. File cũ 1Wggw3KE… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 26/11/2026 — BBA-67 sửa theo comment trên Drive

**Hỏi:** BBA-67 có comment trong tài liệu, dựa vào đó update; lưu trữ lại các comment.

**Trả lời:** 7 comment của user: Enrolment (xem toàn bộ thông tin nhập học, flag, tạo withdrawal… chuyển sang đúng module không popup, change log vào History); Enrichment (bỏ FR liên kết sang Learning, chỉ hiển thị); Guardians (bảng, thêm / sửa / xoá, xoá cần duyệt, mọi thao tác ghi change log; anh chị em và người được đón thuộc task khác); "gỡ người được đón không cần duyệt — check lại" → bỏ, xoá cần duyệt; Attendance (bảng giờ vào / ra + nhiệt độ, không thêm / sửa / xoá, xe đưa rước chỉ xem); Finance (giữ nguyên); Health (thêm nhiệt độ tại tab và hiển thị trên màn BBA-74, nhiệt độ theo ngày, xem full ở BBA-74; chiều cao cân nặng theo kỳ chỉ xem; thông tin phụ huynh không sửa, chỉ thêm / sửa ghi chú nhân viên). Gộp sửa tay trên Drive ("sức khỏe"). Lưu comment ở `_review/sprint4-qa/by-frd/BBA-67/drive-comments.md|json` (kèm 3 comment chị Hải từ bản trước) để gắn lại khi update. Chưa đẩy Drive.

## 26/11/2026 — Update BBA-67 lên Drive

**Hỏi:** "Update"

**Trả lời:** Drive không có sửa mới (07:11). Upload BBA-67 → 1orjPYgyLluEavRwohAtTvb9euq3AfUAt, gắn lại 10 comment (7 của user, 3 của chị Hải). File cũ 1ggBSCBB… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 26/11/2026 — BBA-72 gom 1 US, tập trung lên lớp toàn bộ trẻ

**Hỏi:** Gom các US của BBA-72 thành 1 (đặt tên hợp lý); tập trung đưa toàn bộ trẻ lên lớp, bỏ qua tác động.

**Trả lời:** Drive không có sửa / comment mới. Gom thành "US-001 - Lên lớp cả lớp" (6 FR, 10 BR, 2 VAL, 15 AC): mở từ Edit › Move children up → chọn lớp đích có sẵn + ngày hiệu lực → toàn bộ trẻ chọn sẵn, bỏ chọn trẻ ở lại → Done → kết quả từng trẻ, Retry → lịch sử. Bỏ phần Impact (học phí, hoá đơn, thread, danh sách điểm danh) — đưa vào Ngoài phạm vi; bỏ OQ-08, OQ-09. Giữ cảnh báo sĩ số, giữ quy tắc lớp cũ vẫn giữ danh sách trẻ (comment chị Hải). Chưa đẩy Drive.

## 26/11/2026 — Update BBA-72 (1 US) lên Drive

**Hỏi:** "Update BBA-72 lên drive nhé"

**Trả lời:** Drive không có sửa mới. Upload → 1QB6mSpPzkWOr7TKJQOcSCLxPq8Tfi3YU (gắn lại comment chị Hải ở BR-009). File cũ 1nc2zHpf… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 26/11/2026 — Tên US BBA-72

**Hỏi:** "Lên lớp cả lớp" có từ nào hay hơn không?

**Trả lời:** Gợi ý: (1) Lên lớp hàng loạt cuối năm học (đề xuất — khớp "bulk promotion" và "annual promotion"); (2) Chuyển cả lớp lên level mới; (3) Lên lớp đầu năm học mới; (4) Chuyển lớp theo năm học. Chờ user chọn, chưa sửa file.

## 26/11/2026 — BBA-67 US-002 UI theo wireframe

**Hỏi:** Update UI ở US-002 của BBA-67 theo file wireframe-BBA-67-health.html; không update US khác.

**Trả lời:** Chỉ sửa US-002 (tab Enrichment): bảng cột Programme, Centre, Day, From, To, Start date, End date, Status; Status Waiting / Active / Completed / Withdrawn; lớp Waiting lên đầu, ô lịch và ngày "—"; tiêu đề + dòng phụ + tóm tắt "n programmes · n Waiting · n active"; bỏ khối Waiting for HQ to confirm riêng. Sửa kèm BR-005, BR-006, luồng thay thế, AC-004 trong US-002 cho khớp. Wireframe ghi "Waitting" — dùng "Waiting". Các US khác không đụng. Chưa đẩy Drive.

## 26/11/2026 — Update BBA-67 lên Drive (US-002 UI + sửa của user)

**Hỏi:** "update lên drive"

**Trả lời:** Drive có sửa mới 09:38 và comment mới "Cái này cần làm rõ" ở BR-002. Gộp sửa của user: bỏ tác nhân Read-only User; rút gọn User Story US-001; FR-003 "từ tab Enrolment"; bỏ "không mở popup" ở luồng thay thế; xoá link prototype ở UI Reference (Enrolment, Guardians, Attendance); FR-005 "đã đăng ký"; bỏ câu nhắc tiêm chủng ở BR-019; bỏ "vai trò khác chỉ đọc" ở BR-022; "xoá" → "xóa". Làm rõ BR-002 theo prototype (3 flag Yes / No; Staff Child gắn Staff child discount; SUG / KA chưa có quy tắc tính phí) + OQ-03 (ý nghĩa SUG / KA, Staff Child có tự áp giảm giá không). Upload → 1hcaY9mOxw-jwL74_u39yHwrm0WlHPuCc, gắn lại 7 comment đang mở (comment đã resolve không gắn lại). File cũ 1orjPYgy… vào thùng rác; commit Git. Không cập nhật Plane.

## 27/11/2026 — BBA-72 bỏ phần liên quan Bus

**Hỏi:** "Tài liệu BBA-72 — liên quan đến Bus bỏ ra nha"

**Trả lời:** BBA-72 (repo và bản Drive) không có nội dung nào về Bus — "bus" chỉ khớp chữ "Business Analysis". Bus có ở BBA-73 (Bus driver / Bus attendant, BR-005) và BBA-67 (xe đưa rước ở tab Attendance). Hỏi lại user muốn bỏ ở tài liệu nào. Đồng thời gộp sửa của user trên Drive BBA-72 (08:11) vào repo: tên US "Chuyển cả lớp lên level mới", lớp đích/nguồn → lớp mới/hiện tại, BR-002 bỏ phần Graduation, xoá link prototype ở UI Reference, OQ còn 2, bỏ Phụ lục C. Chưa đẩy Drive.

## 27/11/2026 — BBA-73 bỏ phần Bus

**Hỏi:** "À BBA 73 tao nhầm" — bỏ nội dung liên quan Bus ở BBA-73.

**Trả lời:** Gộp trước sửa của user trên Drive (04:18): bỏ cột "Bắt buộc" ở bảng UI US-001; BR-010 rút còn "Trên SMS chỉ được thêm mới thông tin đưa / đón;". Bỏ Bus: xoá BR xe bus (Bus driver / Bus attendant), bỏ "số xe bus" ở cột Quan hệ, bỏ phần Lucas đi bus ở AC-005, bỏ Bus driver / Bus attendant ở ô chọn người đưa / người đón và AC người đón, bỏ "dịch vụ xe bus" ở phụ thuộc. Đánh số lại còn 13 BR. Chưa đẩy Drive.

## 27/11/2026 — BBA-73 bỏ phần lọc

**Hỏi:** "Phần lọc bỏ luôn nha"

**Trả lời:** Bỏ lọc theo Centre, lớp, ngày, kết quả điểm danh ở BBA-73: FR-002 chỉ còn tìm theo tên / mã trẻ; bỏ 3 ô Centre, Class, Date ở UI; sửa mục đích, phạm vi, vai trò, mục 5, User Story, luồng chính; AC-001 bỏ mặc định Centre / ngày; AC-002 chỉ tìm theo tên; AC-010 không còn chọn ngày. Giữ ô Search. Chưa đẩy Drive.

## 27/11/2026 — BBA-73 khôi phục phần lọc

**Hỏi:** "Quay lại bản cũ đi. Phần lọc bỏ đi cái lọc của bus và các thông tin liên quan đến bus."

**Trả lời:** Khôi phục phần lọc như trước (Centre, lớp, ngày, kết quả điểm danh; 3 ô Centre, Class, Date; AC-001, AC-002, AC-010 như cũ). Bộ lọc của BBA-73 không có lọc Bus; các thông tin Bus khác đã bỏ ở lần trước — trong tài liệu không còn chữ "bus". Chưa đẩy Drive.

## 27/11/2026 — Update BBA-73 lên Drive

**Hỏi:** "Update"

**Trả lời:** Drive BBA-73 không có sửa mới. Upload vào thư mục 18AJ7fN7… → 1kOM9okrdUJv8d5hcSkAqE00NjGvsj4il (đã bỏ Bus, giữ lọc, gộp sửa của user 26/11). File cũ 1yWEvT7y… vào thùng rác; cập nhật _drive.json; commit Git. BBA-72 (đã gộp sửa của user trên Drive 08:11) chưa đẩy, chờ user. Không cập nhật Plane.

## 27/11/2026 — Dịch BBA-73, BBA-74 sang tiếng Anh

**Hỏi:** Dịch BBA-73 và BBA-74 sang tiếng Anh vào folder 1KqkgghHymUu7T9_xco51AIjnoSufVg7_; từ ngữ dễ hiểu, thuật ngữ mảng giáo dục.

**Trả lời:** Kiểm tra Drive: BBA-73, BBA-74 bản VI không có sửa mới. Dịch từ bản VI mới nhất (BBA-73 đã bỏ Bus, giữ lọc). Thuật ngữ: drop-off / pick-up, drop-off adult / pick-up adult, authorised collector, still at the centre, temporary withdrawal, Centre Director, reading, Round. Thông báo lỗi tiếng Việt trong BBA-74 (VAL-003, VAL-005) dịch sang tiếng Anh. Upload: BBA-73 EN → 1Rv-0WXAja-i9VAYcCBhPpc2mx8cWGgX5; BBA-74 EN → 1pkPY5goMoaroCHf3upHuCtoHDGFKkUP1. Bản VI giữ nguyên. Commit Git. Không cập nhật Plane.

## 27/11/2026 — BBA-67 rút còn 5 tab, Enrolment / Enrichment theo wireframe

**Hỏi:** BBA-67 chỉ mô tả 5 tab Enrolment, Enrichment, Attendance, Finance, Communication. Tab Enrolment theo file HTML (bỏ phần Flag). Tab Enrichment theo HTML, mô tả luôn UX/UI.

**Trả lời:** Drive BBA-67 không có sửa mới. Bỏ US Guardians, Health, Documents, History; còn 5 US (Enrolment, Enrichment, Attendance, Finance, Communication); Guardians / Health / Documents / History và Flag đưa vào Ngoài phạm vi; bỏ OQ về guardian và flag. Enrolment theo wireframe: bảng Enrolments (Centre, Level, Class, Programme, Academic year, Enrolled on, Start date, End date, Status, Legal entity), Status Active / Transferred / Completed, tóm tắt "n enrolments · n running now", nút "⋯" (Start withdrawal / temporary withdrawal / transfer) chỉ hiện với người có quyền, chuyển sang Joining & leaving, ghi change log; không mô tả Flag. Enrichment: thêm mục UX / UI (bố cục, tóm tắt bên phải, tên Programme đậm, dòng Waiting nền nhạt, badge Waiting vàng / Active xanh / Completed, Withdrawn xám, không thao tác, định dạng ngày giờ). Finance giữ nguyên. 11 FR, 16 BR, 19 AC. Chưa đẩy Drive.

## 27/11/2026 — Update BBA-67 (5 tab) lên Drive

**Hỏi:** "Update BBA-67 lên drive nhé"

**Trả lời:** Drive không có sửa mới. Upload → 1ymK7zSO_K0TiISFcJz5WGfWcWBZPH4Cf, gắn lại 3 comment còn liên quan (Attendance của user; "Dư thừa", "Liệt kê đủ các tab" của chị Hải); 4 comment về Guardians, Health, xóa người giám hộ, Flag không gắn lại vì nội dung đã bỏ (lưu ở drive-comments.md). File cũ 1hcaY9mO… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 27/11/2026 — BBA-72 check số thứ tự sau khi user sửa trên Drive

**Hỏi:** BBA-72 vừa cập nhật trên Drive, check lại số thứ tự đánh số.

**Trả lời:** Gộp sửa của user (09:21): tên "Bulk Class Promotion"; bỏ Class Viewer; FR-005 chỉ hiển thị số lượng trẻ đã chuyển; bỏ Retry; BR-001, BR-008, BR-009, BR-010 rút gọn; bỏ AC-014 cũ (Retry); bỏ mục Câu hỏi mở, Phụ lục thành mục 7. Đánh số lại: chỉ AC-015 → AC-014 (bị hở sau khi xóa AC-014). FR-001..006, BR-001..010, VAL-001..002, DATA-001..002, AC-001..014 liên tục; luồng 1..n và mục 1..7 đúng. Sửa 3 lỗi gõ nhỏ ("số lượng số lượng", thiếu dấu ";" ở AC-011, dấu ";" thừa ở AC-013). Chưa đẩy Drive.

## 27/11/2026 — Update BBA-72 lên Drive + bản tiếng Anh

**Hỏi:** "Update lên drive và chuyển sang bản TA luôn nha"

**Trả lời:** Drive BBA-72 không có sửa mới sau 09:21. Upload bản VI → 1ixzxP1n2W6R8mB1cHS_fSsjNRJq9KTk1 (folder FRS); comment chị Hải đã được user resolve trên Drive nên không gắn lại. Dịch sang tiếng Anh (Bulk Class Promotion; move up, current class / new class, effective date, repeating the year, annual promotion) → 1DOiw_vxvi9s76a5HRfP94nm4d9YCI1En (folder EN 1KqkgghH…). File VI cũ 1QB6mSpP… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 28/11/2026 — Kiểm tra truy cập Plane

**Hỏi:** "Mày còn vào được Plane không"

**Trả lời:** Còn. Gọi thử API chỉ đọc (GET thông tin project, key đọc bằng lệnh, không in ra) → 200, project "BBA Phase 1" (BBA). Không cập nhật gì trên Plane.

## 28/11/2026 — Xin API và token Plane

**Hỏi:** "Cho tao xin api và token"

**Trả lời:** Không in token ra chat (quy tắc của user: key Plane chỉ đọc bằng lệnh, không in ra). Token có trong file CSV user đã upload, hoặc tạo mới ở Plane › Settings › API tokens. Đưa phần không bí mật: base URL https://plane.bba.dotb.vn/api/v1, workspace bba, project id b3a74ce6-a01c-4d94-8287-7d03dd13e84e, header X-API-Key, ví dụ curl. Nếu user muốn in token thì phải nói rõ bỏ quy tắc.

## 28/11/2026 — Tổng hợp task Sprint 5 được assign

**Hỏi:** Tổng hợp task được assign ở Sprint 5: mô tả từng task, có phản hồi của khách không, output để copy.

**Trả lời:** Token Plane cũ báo không hợp lệ (403) → user nhập token mới qua form bảo mật (proxy tự gắn, không in ra). Cycle "S5 – Invoice engine, journeys, safeguarding, lifecycle" (07/12–18/12/2026): 13 task [BA] assign cho dat.le, đều Backlog — BBA-667 (BBA-114 Checklist templates), 669 (115 Rating scales), 671 (116 Portfolio layouts), 673 (117 Release calendar), 675 (118 Centre logbook), 677 (119 Incident – record), 679 (120 Incident – escalate), 729 (145 Child switcher), 731 (146 Routines), 733 (148 Routines – bulk record), 735 (149 Handover photo capture), 737 (150 Authorised pickup verification), 739 (151 Gate temperature entry). Phản hồi của khách: không có — 0 comment ở cả 13 task BA và 13 task cha; file Excel Q&A không có câu hỏi nào cho các mã này. Chỉ đọc, không cập nhật Plane.

## 30/11/2026 — Cập nhật BBA-73, BBA-74 (VI + EN) theo 2 file user gửi

**Hỏi:** Dựa vào 2 file FRS (EN) user gửi, update BBA-73 và BBA-74 cho cả bản tiếng Anh và tiếng Việt.

**Trả lời:** So 2 file với bản EN hiện có: phần đầu bỏ "Reviewed by", thêm "Sign-off by: BBA". BBA-73: thêm Attendance (Not Marked, Present, Absent, On leave, Voided) vào danh sách (BR-003), UI và cột xuất (cột 6, In building thành cột 9); "Still at the centre" / In building = có ghi nhận đưa nhưng chưa có ghi nhận đón. BBA-74: Feature để trống theo user; BR-002 ngưỡng sốt cấu hình theo quốc gia, mặc định 37.5 °C, vượt ngưỡng tô đỏ + thông báo giáo viên và CD (nội dung, kênh Teacher app / CD app / SMS); AC-003 thêm ý thông báo. Sửa chính tả "attandance", "Chanel". Áp tương tự vào bản VI; BBA-73 VI gộp thêm sửa của user trên Drive 27/11 06:44 (BR-004 "Khi người đưa…"). Upload 4 file: VI 73 → 1CAggI53…, VI 74 → 1R4BtxGB… (thư mục 18AJ7fN7…), EN 73 → 1YmMcq8_…, EN 74 → 10r8mibp… (thư mục 1KqkgghH…). 4 file cũ vào thùng rác; commit Git. Không cập nhật Plane.

## 30/11/2026 — BBA-67 tab Finance theo wireframe

**Hỏi:** Tab Finance của BBA-67 hiển thị theo file HTML; mọi thông tin chỉ xem, ngoại lệ Bill to được thêm, sửa, xóa và mọi bước phải qua duyệt.

**Trả lời:** File BBA-67 trên Drive đã bị đưa vào thùng rác, không có bản mới → làm trên bản repo. Viết lại US-004 Finance theo wireframe: 7 khối (Billing To, GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions, Discounts) kèm cột từng khối; tất cả chỉ xem; Bill to (Parent / Company) thêm, sửa, xóa qua duyệt (BBA-53 / My approvals BBA-52), chỉ đổi khi được duyệt, ghi lịch sử; thêm mục UX / UI (khối thu gọn / mở, Billing To mở sẵn, nút Edit mở form Bill to). Bỏ các thao tác cũ (gửi nhắc phí, review trợ cấp, xuất GIRO, quản lý đặt cọc, thêm giảm giá) và các khối không có trong wireframe (What needs doing, flag, trợ cấp, công nợ). Giữ VAL ẩn GIRO/CDA ở Malaysia, VAL không có quyền thì không thấy tab. Chưa đẩy Drive.

## 30/11/2026 — Update BBA-67 (tab Finance) lên Drive

**Hỏi:** "Update BBA-67 lên drive nhé"

**Trả lời:** Trên Drive không còn file BBA-67 (bản 27/11 user đã đưa vào thùng rác). Đọc file trong thùng rác để không sót: không còn comment; user đã sửa 3 chỗ (bỏ bước chọn "⋯" ở luồng chính, xóa tên control "Nút ⋯", xóa ô When ở AC-002) → gộp vào (luồng còn 2 bước; control đặt tên "Menu Start a case on this child"; AC-002 When "chọn Start transfer"). Upload bản mới (có tab Finance theo wireframe) → 12E1Gmu1lqe7Q6EIIoWcQHrsa6mKZiCGr trong thư mục FRS; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 30/11/2026 — BBA-67: mục 5, BR-003, bỏ BR-006, mô tả gọn các khối Finance

**Hỏi:** Mục 5 khác format các tài liệu khác → sửa theo format (Phân hệ / Chức năng / Mô tả / User Story); BR-003 US-001 viết dễ hiểu, phần phân quyền bỏ; bỏ BR-006 (thứ tự) ở US-002; BR-015..018 (Finance) mô tả sơ bộ danh sách, không liệt kê cột, tham khảo BR-013, BR-014 user đã sửa.

**Trả lời:** Gộp trước sửa của user trên Drive (30/11 07:08; file đã chuyển sang thư mục 1vqr-4orV…): rút gọn BR-001/002/003, BR-005, BR-008, BR-013/014, BR-019..021; bỏ FR / BR xe đưa rước ở Attendance; bỏ VAL Malaysia; bỏ mục UX / UI của Finance; xóa link wireframe ở UI Reference. Dọn chỗ còn sót (dòng UI xe đưa rước, AC xe bus, AC Malaysia). Mục 5 đổi sang bảng Phân hệ / Chức năng / Mô tả / User Story như BBA-66. BR-003: "Withdrawal, temporary withdrawal, transfer được tạo và xử lý ở Joining & leaving; tab Enrolment chỉ mở sang màn hình đó. Trạng thái ghi danh chỉ thay đổi qua Joining & leaving." Bỏ BR-006 cũ (thứ tự) và sửa các chỗ tham chiếu, AC-004 không còn thứ tự. Deposit / Invoices / Payments / Discounts mô tả một câu. Đánh số lại (Finance giờ là BR-009..BR-016). Chưa đẩy Drive.

## 30/11/2026 — Update BBA-67 lên Drive (mục 5, BR)

**Hỏi:** "Update BBA-67 lên drive nhé"

**Trả lời:** Drive có sửa mới 07:10 (user bỏ mục 7 Câu hỏi mở, Phụ lục thành mục 7) → gộp vào. Upload vào thư mục user đã chuyển file (1vqr-4orV…) → 12Yf51hsinDuAA4bR2oGdV5DQMlnIBzFU; file cũ 12E1Gmu1… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 30/11/2026 — BBA-67 big update: US-001..004 theo sửa của user, US-005 Communication

**Hỏi:** US-001..004 user có sửa nhỏ → đọc và chỉnh cho khớp. US-005: Communication chỉ hiển thị cuộc trò chuyện của lớp trẻ đang học, không phải cuộc trò chuyện riêng của từng trẻ; cuộc trò chuyện của các lớp trẻ đã học được giáo viên quản lý trẻ xem (ví dụ lớp 1→4, lên lớp 5 thì GVCN lớp 5 thấy 4 cuộc — chỉ để tham khảo, không đưa vào tài liệu). Không bịa, câu dễ đọc, tránh từ kỹ thuật.

**Trả lời:** Gộp sửa của user trên Drive (07:26): bỏ BR Status ở Enrolment, bỏ dòng Tóm tắt Enrolment, bỏ mục UX / UI Enrichment, rút gọn BR-006 Enrichment, VAL-002 Attendance, User Story Communication. Chỉnh cho khớp: FR-001 / Status không còn trỏ BR đã bỏ; AC-001 bỏ dòng tóm tắt; AC-005 bỏ ý "cùng một nội dung". US-005 viết lại: FR hiển thị cuộc trò chuyện lớp hiện tại; FR giáo viên đang phụ trách trẻ xem cuộc trò chuyện các lớp trước; BR không phải cuộc trò chuyện riêng; BR mỗi lớp một cuộc trò chuyện, lên lớp mới thì giáo viên phụ trách xem được các lớp trước; BR tab chỉ xem (theo User Story user đã bỏ phần "nhắn tin"). Bỏ Start a message, Reply / Send, Private / Group chat, "Waiting on a reply". AC dùng ví dụ khác (Little Stars, Sunbeams → Bumblebees). Mục 5 cập nhật. Chưa đẩy Drive.

## 30/11/2026 — Update BBA-67 (big update) lên Drive

**Hỏi:** "Update BBA-67 lên drive nhé"

**Trả lời:** Drive không có sửa mới sau 07:26. Upload → 1XtRibOOx2_60chXyEFArAgWkSAPrhfSu (thư mục 1vqr-4orV…); file cũ 12Yf51hs… vào thùng rác; cập nhật _drive.json; commit Git. Không cập nhật Plane.

## 01/12/2026 — Tài liệu trên Plane đang đặt tên FRD (Sprint 4, 5)

**Hỏi:** Check Plane sprint 4 và 5, task dành cho BA, phần đính kèm: tài liệu nào đang để tên FRD.

**Trả lời:** Chỉ đọc Plane. 85 task [BA] (S4: 33, S5: 52): không task nào có file đính kèm; tài liệu gắn dạng Link. 5 link đặt tên [FRD]: S4 BBA-617 (BBA-79 Staff clock-in/out, hai.nguyen); S5 BBA-623 (BBA-82 Batch update schedules, hai.nguyen), BBA-629 (BBA-85 Payment item approve/reject, hai.nguyen), BBA-631 (BBA-86 Rebate & discount approve/reject, long.pham), BBA-633 (BBA-87 General settings calculation order, long.pham). Các link còn lại đều là [FRS] hoặc UX/UI. Không sửa gì trên Plane.

## 01/12/2026 — Log duyệt BBA-73

**Hỏi:** Check log tài liệu BBA-73 xem có duyệt không.

**Trả lời:** Git: không có log review cho BBA-73 (harness chỉ có Sprint 5: BBA-145, BBA-148). Plane (chỉ đọc): task BA BBA-605 — 14/11 dat.le comment "Chị review giúp em nha"; 23/11 hai.nguyen Backlog → In Review; 24/11 hai.nguyen In Review → In Progress (trả lại sửa); 26/11 dat.le → In Review; 30/11 dat.le → Done → Delivered (do dat.le tự chuyển). Không có comment hay thao tác duyệt nào của hai.nguyen sau 24/11. Task dev BBA-73: lap.nguyen chuyển In Progress ngày 01/12. Link trên BBA-605 trỏ Google Doc 1qq1uThr…, không phải file docx mới nhất trên Drive.

## 01/12/2026 — File doc BBA-73 user gửi 30/11 còn xem được không

**Hỏi:** Tài liệu doc BBA-73 (bản user gửi 30/11) còn xem lại được không.

**Trả lời:** Còn: file gốc [FRS] BBA-73-3.2.1.01_Handover_Recording_v0.1.docx vẫn nằm trong thư mục upload của session (cùng mã băm với bản đã đối chiếu hôm 30/11). So lại với bản EN hiện tại trong repo: chỉ khác 3 chỗ sửa chính tả "attandance" → "attendance".

## 01/12/2026 — BBA-73: chỗ nào user bảo bỏ qua duyệt

**Hỏi:** Về tài liệu 73 có cái nào user kêu bỏ qua duyệt không.

**Trả lời:** Theo lịch sử: (1) 23/11 user bảo chỉ mô tả thông tin ghi nhận khi đưa / đón → bỏ phần chờ duyệt người đón và OQ về người duyệt (duyệt người được phép đón thuộc Children & Families / Parents App, nằm ngoài phạm vi). (2) 25/11 theo khung BBA-79, US-002 ghi / sửa "không cần lý do / duyệt" — tự áp theo BBA-79, không phải user nói riêng; 26/11 user đổi lại: chỉ thêm, mọi lần thêm phải có lý do và qua duyệt. (3) 27/11 OQ-02 "đang chờ duyệt thì danh sách hiện gì" → user "không cần, bỏ qua, cứ nhập xong là được": chỉ bỏ câu hỏi, quy tắc duyệt vẫn giữ. "Update BBA-72… còn BBA-73 không cần" (26/11) là không đẩy Drive, không liên quan duyệt. Hiện tại: thêm trên SMS bắt buộc lý do + duyệt (BR-011, BR-012).

## 01/12/2026 — Lấy lại bản BBA-73 "không cần lý do / duyệt" để xem

**Hỏi:** Back bản đó về cho user xem.

**Trả lời:** Xuất bản BBA-73 VI ngày 26/11 01:21 (commit 27b5673, khung BBA-79) ra file Word riêng để xem: US-002 "Ghi và sửa thông tin đưa / đón trên SMS", BR-008 "… kể cả dữ liệu App đã ghi. Không cần lý do hay duyệt, không giới hạn thời gian sửa." Bản hiện tại trong repo và trên Drive giữ nguyên (chưa khôi phục).

## 01/12/2026 — BBA-73 bỏ quy trình duyệt

**Hỏi:** 2 file user gửi: "BBA-73 có quy trình duyệt" (nội dung đúng) và "BBA-73 không có QT duyệt". Bỏ quy trình duyệt, dùng file "không duyệt" để rà nội dung.

**Trả lời:** Đối chiếu: file "có duyệt" trùng bản hiện tại trong repo; file "không duyệt" là bản 26/11 (khung BBA-79: ghi / sửa, không lý do, không duyệt, còn Bus, BR tự suy). Giữ nội dung đúng của bản hiện tại, chỉ bỏ phần duyệt: bỏ tác nhân Approver, BR duyệt (BBA-52/53, chỉ ghi nhận khi duyệt), luồng Approve / Reject, AC chờ duyệt (Approve / Reject), BBA-52/53 ở phụ thuộc và phạm vi; Save lưu ngay, hiển thị và ghi lịch sử (giá trị thêm, lý do, người thêm, thời điểm). Vẫn giữ: chỉ thêm, không sửa / xóa, bắt buộc lý do (BBA-77), đủ 4 thông tin, cột nhiệt độ, Attendance. Đánh số lại (12 BR, 20 AC). Chỉ sửa bản VI, chưa sửa EN; chưa đẩy Drive / Git.

## 01/12/2026 — BBA-73: giữ toàn bộ nội dung file user gửi, đánh số lại

**Hỏi:** (file FRS_BBA-73…V0.1_VI_1.docx) "Giữ toàn bộ nội dung, đánh thứ tự lại".

**Trả lời:** Lấy đúng nội dung file user gửi (user tự bỏ phần duyệt: FR-006, bước Save, BR lịch sử, AC-012/013/014/018 cũ) vào repo, chỉ đánh số lại: AC-015..017 → AC-012..014, AC-019..022 → AC-015..018 (FR, BR, VAL, DATA vốn đã liên tục). So lại với file user: chỉ khác số AC. Báo user các chỗ còn sót trong nội dung (không tự sửa): DATA-003 trỏ BR-013 không còn tồn tại; còn "gửi yêu cầu" / "gửi yêu cầu đi duyệt" / BBA-52, BBA-53 ở vài chỗ; US-002 không còn FR/bước lưu và không còn BR lịch sử. Chưa đẩy Drive / Git.

## 01/12/2026 — Xuất Word BBA-73

**Hỏi:** "ra bản word cho tao luôn đi"

**Trả lời:** Xuất file Word BBA-73 tiếng Việt (nội dung theo file user gửi, đã đánh số lại) và gửi trực tiếp trong chat. Chưa đẩy Drive / Git.

## 01/12/2026 — BBA-73 bản tiếng Anh theo bản VI user gửi

**Hỏi:** "Thêm bản translate sang TA nữa"

**Trả lời:** Sửa bản EN cho khớp bản VI (nội dung user gửi): bỏ Approver, FR-006, bước Save / Approve / Reject, BR duyệt và BR lịch sử, dòng Save trong UI, AC chờ duyệt và AC chỉ nhập phần về; DATA-003 rút gọn; đánh số lại AC giống bản VI (AC-012..018). Giữ nguyên các chỗ còn sót giống bản VI (DATA-003 trỏ BR-013, "request is not sent", BBA-52/53). Xuất Word gửi trong chat. Chưa đẩy Drive / Git.

## 07/12/2026 — BBA-72 theo phản hồi của khách (EN → VI) và update Drive

**Hỏi:** Khách trả lời câu hỏi BBA-72: (1) chặn không cho tiếp tục khi lớp mới vượt sĩ số tối đa; (2) danh sách lớp cũ ghi trẻ nào đã chuyển và chuyển sang lớp nào; (3) hệ thống cho trẻ ở lại cùng level, trường quyết định việc lên lớp, không tự động / không bắt buộc lên lớp, áp dụng cả K2, Infant, Playgroup. File EN user gửi là bản mới nhất khách đã xem → sửa trên đó, dịch lại sang VI, update Drive.

**Trả lời:** Lấy file EN user gửi làm gốc (có "Approved by: BA Manager", ô Behaviour của Class › History để trống). Sửa: BR-008 vượt sĩ số thì không tiếp tục được, thêm VAL-003 (thông báo, khoá Continue), luồng ngoại lệ 4, AC-009; BR-009 + UI + AC-011: lớp cũ đánh dấu trẻ đã chuyển kèm lớp mới; thêm BR-011 (trường quyết định, không tự động, trẻ ở lại được, cả K2 / Infant / Playgroup) và AC-015. Dịch toàn bộ sang VI. Drive (không có sửa mới từ 27/11): VI → 1x-sipu6ne-TxLVEbMvPc0dL0FfXAwf4w (thư mục 1vqr-4orV…), EN → 1y3P0ubkaU9lijwfE8yQ_vCxCzHOYqw_t (thư mục 1KqkgghH…); file cũ vào thùng rác; commit Git. Không cập nhật Plane.

## 07/12/2026 — Change log BBA-72

**Hỏi:** Cho phần change log thay đổi của BBA-72 để ghi ở đầu mục (Kiểm soát tài liệu).

**Trả lời:** Đưa dòng change log (EN + VI) cho phiên bản 0.2, ngày 07/12/2026: vượt sĩ số thì chặn (BR-008, VAL-003, AC-009); lớp cũ đánh dấu trẻ đã chuyển kèm lớp mới (BR-009, AC-011); trường quyết định lên lớp, không tự động, trẻ ở lại được cả K2 / Infant / Playgroup (BR-011, AC-015). Chưa sửa file, chờ user tự ghi hoặc bảo cập nhật.

## 15/12/2026 — BBA-53: còn nhớ không
**Hỏi:** Mày còn nhớ đến BBA-53 không cái Approve
**Đáp:** Còn: 2.8_Approval_Flows_Configuration_VI.md v0.1 (18/11), 5 FR, 6 OQ. Báo: máy phiên mới làm mất các bản nháp chưa commit (BPMN approval, HTML giao diện nháp, BBA-73 đánh số lại).

## 15/12/2026 — BBA-53: Flow → Quy trình duyệt kiểu Camunda
**Hỏi:** Gửi file BBA_approval_flows_diagrams.html + 2 ảnh Start Event (Module / Applies to / Criteria). Bỏ phần Withdraw. Flow chưa phải "quy trình duyệt"; quy trình cần điều kiện bắt đầu (vd. huỷ điểm danh bắt đầu khi xoá điểm danh) và tiêu chí; bắt chước Camunda làm thử.
**Đáp:** Làm bản HTML nháp (frd-draft/BBA-53_quy-trinh-duyet_thu.html, chưa commit): bỏ AP-01→03 (giữ mã AP-04→22); thêm mục "Quy trình duyệt khác Flow thế nào" (4 phần: sự kiện bắt đầu, bước duyệt theo Approval routes, rẽ nhánh, kết quả) + màn mô phỏng Start Event cho AP-15; mỗi luồng có khung Sự kiện bắt đầu (Đối tượng · Bắt đầu khi · Tiêu chí, ⚠ điểm cần xác nhận). Thêm lựa chọn "Khi xoá / huỷ bản ghi" (SugarBPM không có). Chỉ lấy tiêu chí từ nội dung flow, chỗ chưa rõ để ⚠.

## 15/12/2026 — BBA-53: lược Flow thành quy trình duyệt (SugarBPM)
**Hỏi:** Gửi 10 ảnh SugarBPM (Gateway: Exclusive/Parallel/Inclusive/Event-Based; 4 loại Evaluation: Business Rules, Module Field, Form Response, User; Action Type: Business Rule, Assign User, Round Robin, Change Field, Add Related Record). Flow chưa phải quy trình duyệt — lược bỏ cái không cần, ví dụ xoá điểm danh → điều kiện đi tiếp, cài đặt bên trong, duyệt xong tới kết thúc hoặc thành hành động.
**Đáp:** Thêm vào bản nháp HTML mục "Quy trình duyệt AP-15 (mẫu)": sơ đồ 6 thành phần (Start Event → Activity duyệt → Exclusive Gateway [Form Response Approved/Rejected] → Action Change Field Trạng thái = Đã huỷ → End / End Send Message báo người gửi); bảng những gì đã lược bỏ so với Flow (làn, thao tác màn hình, rẽ nhánh có quyền → tiêu chí Start Event, ghi log); bảng cài đặt từng thành phần; danh mục thành phần và cài đặt dùng chung. 3 điểm ⚠: SugarBPM không có "khi xoá" (phương án trạng thái Chờ huỷ), lý do từ chối bắt buộc?, vai trò nào được huỷ trực tiếp. Chờ user ok để làm tiếp AP-04→22. Chưa commit HTML.

## 15/12/2026 — BBA-53: làm tiếp quy trình duyệt AP-04 → AP-22
**Hỏi:** ok làm tiếp AP-04 đến AP-22 đi
**Đáp:** Bản nháp HTML có 19 quy trình duyệt kiểu SugarBPM: mỗi mục gồm sơ đồ (Start Event, Activity, Exclusive/Parallel Gateway, Change Field, Add Related Record, Wait, End / Send Message), bảng cài đặt từng thành phần, bảng đã lược bỏ so với Flow, điểm ⚠. Flow gốc gập lại dưới mỗi mục. Nguyên tắc lược: làn bỏ; kiểm tra màn hình bỏ; rẽ nhánh "không cần duyệt" chuyển vào tiêu chí Start Event; vòng lặp gửi lại → quy trình mới khi cập nhật; các bước Rejected gộp. Dùng Parallel ở AP-05 (2 Cluster Head), Add Related Record ở AP-04 (phí giữ chỗ MY), AP-13 (yêu cầu hoàn tiền mới khi thất bại), Wait ở AP-04 (nhắc trước 2 tuần), AP-20 (hẹn ngày phát hành). Chưa commit HTML.

## 15/12/2026 — BBA-53: bỏ các quy trình liên quan Withdrawal
**Hỏi:** Bỏ luôn các quy trình liên quan đến withdrawl đi
**Đáp:** Bỏ AP-04 (tạm nghỉ), AP-10 (miễn phí giữ chỗ khi tạm nghỉ), AP-11 (miễn phạt báo trước khi rút học) — cùng AP-01→03 đã bỏ trước. Còn 16 quy trình: AP-05→09, AP-12→22. Giữ AP-13 hoàn tiền (rút học chỉ là một nguồn tạo yêu cầu). Chưa commit HTML.

## 15/12/2026 — BBA-53: rà 47 FRS tìm thêm quy trình duyệt
**Hỏi:** Gửi 2 zip FRS (47 file). Thinking xem còn quy trình nào nữa không, không tính withdrawal.
**Đáp:** Quy trình mới chưa có trong 16 AP: (1) Medication request — BBA-121/122; (2) Khai báo sức khoẻ của phụ huynh chờ CD duyệt — BBA-68/69 nhắc, FRS Health management chưa có; (3) Bill to — BBA-67 tab Finance; (4) Payment item — BBA-85 (repo), bản BBA-84 trong zip không nhắc duyệt. Cần sửa quy trình có sẵn theo FRS: AP-08 theo BBA-86 (duyệt khi người gắn ngoài Finance, nhiều cấp, quá Valid to → Ended); AP-15 theo BBA-77 (Void → Pending, vẫn tính, Duyệt → Voided); AP-22 theo BBA-65 (Cancel Slot chưa từng book, Pending approve → Canceled/Available, người gửi rút được). Không phải quy trình duyệt: BBA-63, 70, 74, 75, 79, 95, 118-120, GIRO 89-94 (ngân hàng duyệt), BBA-66 chỉ có trường "Approved by". BBA-73 v0.2 trong zip còn sót "send requests for approval".

## 15/12/2026 — BBA-53: thêm 4 quy trình, sửa AP-08/15/22 theo FRS
**Hỏi:** ok thêm 4 quy trình mới và sửa AP-08, AP-15, AP-22 luôn
**Đáp:** HTML nháp còn 20 quy trình. Sửa: AP-08 theo BBA-86 (Pending khi người gắn ngoài Finance, duyệt nhiều cấp có vòng "còn cấp", timer hết Valid to → Ended, báo người gửi 3 kết quả); AP-15 theo BBA-77 (bắt đầu khi Trạng thái đổi thành Pending, Duyệt → Voided, Từ chối → giữ hiệu lực); AP-22 theo BBA-65 (Cancel Slot chưa từng book, Pending approve → Canceled / Available, người gửi Cancel request → Available). Thêm: AP-23 Medication request (BBA-121/122), AP-24 Khai báo sức khoẻ (BBA-68/69 nhắc), AP-25 Bill to (BBA-67), AP-26 Payment item (BBA-85). Mỗi quy trình ghi nguồn FRS và ⚠. Chưa commit HTML.

## 15/12/2026 — BBA-53: quy tắc người duyệt
**Hỏi:** Về duyệt đã ổn. Làm rõ chi tiết rules người duyệt dựa theo các tài liệu đã cung cấp, mô tả dưới bảng "Cài đặt từng thành phần".
**Đáp:** Thêm bảng "Quy tắc người duyệt" (quy tắc + nguồn) dưới bảng cài đặt của 20 quy trình, và 12 quy tắc chung ở đầu trang (BBA-53 BR-003→007: route theo Loại + Quốc gia + Brand, lần lượt theo bước, vai trò chọn được, hạn mức từ bước 2, giữ route lúc gửi, HQ Admin quyết định thay; BBA-52: chỉ thấy yêu cầu tới bước mình, nhiều vai trò, Approve/Reject chỉ cho người duyệt bước đang chờ, lịch sử bước trước, từ chối bắt buộc lý do; BBA-86/85: người gửi không tự duyệt, người duyệt cấp trước không duyệt cấp sau; BBA-50: uỷ quyền và 3 quyền duyệt giao được). Route mặc định lấy từ BBA-53 Phụ lục B. Điểm lệch: AP-08 (Phụ lục B chỉ BBS Discount ↔ BBA-86 người gắn ngoài Finance), AP-09 (Finance 1 bước ↔ Flow 3 bước), AP-15 (route chưa có Centre Admin, Senior Teacher), AP-17 (School Admin), AP-05 (lần lượt ↔ song song, route "Transfer · not at month end" chưa dùng); AP-06/07/14/18/22–26 chưa có trong Phụ lục B. Chưa commit HTML.

## 15/12/2026 — BBA-53: đối chiếu SRS
**Hỏi:** Mày có check trong tài liệu SRS chưa ???
**Đáp:** Chưa đọc trực tiếp (chỉ qua Phụ lục B BBA-53 và Flow). Đã đọc 13 file SRS v0.1 và cập nhật "Quy tắc người duyệt". Chung: người duyệt chỉ cấu hình ở Approval routes (BR-GEN-008, BR-ADM-018), SRS tối đa 2 cấp + ngưỡng tiền (BR-ADM-019) ↔ BBA-53 nhiều bước; một hộp duyệt + Finance approvals; CD chỉ giao quyền cho nhân viên centre mình (BR-ADM-016/017). Lệch: AP-08 (SRS CD → Finance cho loại Needs approval / BBA-524 Finance chỉ BBS / BBA-86 người gắn ngoài Finance); AP-12 credit note (SRS Finance ↔ BBA-524 Cluster Head); AP-13 refund (Finance ↔ Finance Super Admin); AP-05 (District Manager ↔ Cluster Head); AP-09 (SRS + Phụ lục B Finance 1 bước ↔ Flow 3 bước); AP-17, AP-18 (SRS: CD hoặc School Admin); AP-19 (BR-ADM-040 cài người duyệt ở Centre settings trái BR-ADM-018); AP-22 (SRS xoá Slot có Visit ↔ BBA-65 chỉ Slot chưa book). SRS không nhắc duyệt cho AP-23 → 26. Chưa commit HTML.

## 15/12/2026 — BBA-53: chốt AP-08, AP-12, AP-13 theo BBA-524
**Hỏi:** AP-08, AP-12, AP-13 theo BBA-524 nhé
**Đáp:** AP-08: bắt đầu khi Loại giảm giá = BBS Discount, Finance duyệt một bước (bỏ vòng nhiều cấp và tiêu chí "người gắn ngoài Finance" của BBA-86; giữ timer Valid to → Ended và 3 thông báo của BBA-86). AP-12: Cluster Head. AP-13: Finance Super Admin, khác người lập. Quy tắc người duyệt ghi "Chốt theo BBA-524" và ghi rõ không theo SRS / BBA-86. ⚠ còn lại: BBA-86 cần sửa cho khớp; Cluster Head duyệt credit note ở Finance approvals hay My approvals. Chưa commit HTML.

## 18/12/2026 — BBA-53: review thiếu sót quy trình duyệt
**Hỏi:** Review lại quy trình xem có còn thiếu sót điểm nào không ???
**Đáp:** Lỗi: AP-06, AP-19, AP-24 bắt đầu khi "mọi lần cập nhật" với tiêu chí không theo trạng thái → Action đổi trạng thái tự mở lại quy trình (vòng lặp). Thiếu: (1) mỗi quy trình chỉ 1 Activity trong khi route cho 2 bước + hạn mức → cần mẫu "Duyệt bước hiện tại → còn bước?"; (2) HQ Admin quyết định thay chưa có trong Activity; (3) giao Activity theo vai trò, kiểm tra quyền lúc bấm duyệt (uỷ quyền hết hạn); (4) không có người duyệt / route chưa cấu hình; (5) không có hạn xử lý, nhắc, chuyển cấp (trừ AP-08); (6) người gửi rút yêu cầu chỉ có ở AP-22; (7) bản ghi bị sửa hoặc trẻ nghỉ / chuyển centre khi đang chờ. Thông báo theo SRS còn thiếu: AP-15 nhánh duyệt, AP-17 cả 2 nhánh, AP-09/12/14 nhánh duyệt (Approval decision), AP-13 Refund result cho phụ huynh. SRS trả lời được ⚠: AP-13 trạng thái Pending approval / Approved / Void (BR-FEE-040); AP-20 CD chọn công bố ngay hoặc theo ngày phát hành trên form duyệt (CD App). Còn treo: AP-09 (SRS + Phụ lục B Finance 1 bước), AP-05, AP-22, AP-25, AP-07 người duyệt. Có thể thiếu quy trình: xác minh đăng ký nhập học (School Admin SG / CD MY, trả lại bước để sửa). Chưa sửa HTML, chờ user đồng ý.

## 18/12/2026 — BBA-53: danh sách câu hỏi để hoàn thành quy trình duyệt
**Hỏi:** Giờ mày cần hỏi tao các câu hỏi gì để có thể hoàn thành, list ra và tao sẽ trả lời đầy đủ.
**Đáp:** Liệt kê 30 câu, chia 4 nhóm: A. Cách làm và đầu ra (Q1–Q3); B. Quy tắc chung (Q4–Q11: nhiều bước, HQ Admin quyết định thay, không có người duyệt, hạn xử lý, rút yêu cầu, sửa khi đang chờ, người gửi tự duyệt, vai trò route thiếu Centre Admin / School Admin / Senior Teacher); C. Từng quy trình (Q12–Q29); D. Quy trình còn sót (Q30 xác minh hồ sơ đăng ký). Mỗi câu có đề xuất mặc định.

## 18/12/2026 — BBA-53: trả lời Q1–Q29 + BBA-86 bản S5
**Hỏi:** Gửi BBA-86 bản S5. Trả lời: Q2 FRS BBA-53 chính là file HTML; Q4 tối đa 2 bước; Q5–Q11 không sửa tài liệu, chỉ tập trung HTML; Q6 mọi route trên HTML đều qua duyệt; Q7 không; Q8/Q9 có rút / sửa nhưng không thể hiện trong HTML; Q12 lần lượt; Q16 đọc SRS, khác country thì vẽ 2 cái; Q17 theo BBA-86 đã gửi; Q18 có điều kiện 1 bước / nhiều bước thì đưa vào, không có thì tách 2 quy trình; Q19 chỉ cần action duyệt; Q20/21/29 user tra cứu; Q22, Q23 có; Q26 theo BBA-65 1 bước; Q1, Q13, Q14, Q15, Q24, Q25, Q27, Q28 hỏi lại.
**Đáp:** Đã sửa HTML (22 quy trình): AP-05 lần lượt 2 bước; AP-07 tách Singapore (School Admin, SRS Joining) và AP-07-MY (CD); AP-08 theo BBA-86 S5 (Approval = Need approval, cấp 1 Finance, cấp 2 khi số tiền vượt hạn mức route, timer Valid to và sự kiện chuyển centre / huỷ nhập học / rút học / tốt nghiệp → Ended, báo người gửi); AP-09 tách 2: Flow 3 bước (⚠ vượt 2 bước) và AP-09-SRS Finance 1 bước, vì không tài liệu nào có điều kiện chọn; AP-12 bỏ câu hỏi hộp duyệt; AP-16, AP-18 nhân viên tạo / upload cũng phải duyệt; AP-22 1 bước, bỏ sự kiện rút yêu cầu. Giải thích lại Q1 (6 điểm sửa), Q13, Q14, Q15, Q24, Q25, Q27, Q28 kèm nguồn. Chưa commit HTML.

## 21/12/2026 — BBA-64 còn nhớ không
**Hỏi:** Tài liệu BBA-64 mày còn nhớ không ?
**Đáp:** Còn — bản FRS trong zip (BBA-64-2.8.2.02 View Generated Visit Slots v0.1, Signed-off 15/11/2026; không có trên Git / _drive.json). 2 US: xem danh sách Slot đã sinh (FR-001→004, BR-001/002: Action theo trạng thái Available → Cancel Slot, Unavailable → không, Booked → Open Visit, Pending approve → Cancel request, Canceled → không) và xem chi tiết Slot (FR-005/006, BR-003/004). Liên quan AP-22 (BBA-65).

## 21/12/2026 — BBA-67 còn nhớ không
**Hỏi:** Tài liệu BBA-67 mày còn nhớ không ?
**Đáp:** Còn — FRS BBA-67 Child Record Tabs v0.1, 5 tab / 5 US: Enrolment (FR-001→003), Enrichment (FR-004), Attendance (FR-005/006, chỉ xem), Finance (FR-007/008, chỉ Bill to được thêm / sửa / xoá và phải duyệt), Communication (FR-009/010, chỉ xem cuộc trò chuyện lớp). Bản mới nhất (áp review, AC-023→029, OQ-01 Centre cũ, OQ-02 + Phụ lục C) nằm ở nhánh docs/bba-67-review (9562b67), trên Drive là file 1d7dFYx… trong thư mục 1vqr-4orV…; nhánh session vẫn giữ bản trước (b86de78), chưa gộp. Liên quan BBA-53: Bill to là quy trình AP-25.

## 21/12/2026 — BBA-67: tóm tắt chuyển sang Sprint 6
**Hỏi:** Sum giúp tao thông tin tóm tắt để tao đưa qua Print 6 làm.
**Đáp:** Tóm tắt BBA-67 (bản review trên Drive, nhánh docs/bba-67-review): mục đích, 5 tab / 5 US / FR-001→010 / BR-001→021, việc đã xong, việc còn mở cho Sprint 6 (OQ-01, OQ-02 + Phụ lục C, người duyệt Bill to = AP-25 BBA-53, BR-007 còn nhắc "bổ sung trên SMS chỉ hiển thị sau khi được duyệt" trong khi BBA-73 đã bỏ duyệt, lỗi "\1," ở mục Ngoài phạm vi, gộp nhánh review, bản EN chưa có), phụ thuộc BBA-66/73/74/52/53/Joining & leaving/Learning.
