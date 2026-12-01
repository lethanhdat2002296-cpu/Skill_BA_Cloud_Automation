# BBA-145 — 4.1.1.01 Child switcher (Parents App)

- Sprint: sprint-05 · Branch: (tài liệu trên Drive) · Mở: 2026-12-01
- Plane: https://plane.bba.dotb.vn/bba/projects/b3a74ce6-a01c-4d94-8287-7d03dd13e84e/issues/cce07490-a4fb-487d-91e3-160693faa35f — thô ở `PLANE.md`
- Drive: https://docs.google.com/document/d/1XlJosMglLoD4JxPAxiG2ituDUWRf82z3/edit — `[FRS] BBA-145-4.1.1.01_Child_Switcher_V0.1_VI.docx` (v0.1, 26/11/2026)
- UI: https://bba-parents.lovable.app/children
- Liên quan: BBA-146 (Routines — dùng "trẻ đang chọn" theo BBA-145), BBA-78, BBA-148

## Yêu cầu từ Plane (nguyên văn)
"Tap the child card to switch between children across centres/brands/countries; remembers the last-viewed child; every screen reloads for the selected child."
- Sub-task có Push notification / deep link; Device test phone & shared iPad. Dependency GP-05, GP-12. Effort Dev 0.5 + QA 0.5 = 1 MD.

## Bối cảnh nghiệp vụ (user, 2026-12-01)
- Hồ sơ trẻ trên SMS lưu phụ huynh: ba, mẹ, người giám hộ…; mỗi phụ huynh có tài khoản riêng.
- Phụ huynh muốn xem thông tin trẻ phải được **nhà trường phân quyền**. Ví dụ: gia đình 2 trẻ, vợ chồng ly hôn → vợ được xem, chồng không.

## Scope [đề xuất]
**In:** danh sách con thoả BR-001 (liên kết + được cấp quyền, theo từng trẻ); child card; chuyển trẻ qua Centre/Brand/Country; ghi nhớ trẻ xem gần nhất; mọi màn theo trẻ tải lại theo trẻ đang chọn; mở thông báo/deep link của trẻ khác thì chuyển trẻ; xử lý mất quyền / gỡ liên kết khi đang chọn.
**Out:** cấp/thu hồi quyền, quan hệ phụ huynh–trẻ (SMS Children & Families); đăng nhập; nội dung từng màn (Child profile, Routines…); tạo/gửi thông báo.
**Câu hỏi mở:** xem REVIEW R1 OQ.
