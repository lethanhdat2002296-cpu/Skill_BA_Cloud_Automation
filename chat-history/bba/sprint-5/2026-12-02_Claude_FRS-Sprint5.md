# Lịch sử trao đổi BA — Claude Code — FRS Sprint 5 (tiếp theo, 02/12/2026)

Tiếp nối `2026-12-01_Claude_FRS-Mobile-Sprint5.md`. Cùng quy ước lược bỏ thông tin nội bộ.

## Người dùng (02/12)

> BBA-114 tao mới summary thông tin lại: mục đích quản lý tập trung các mẫu tài liệu, biểu mẫu, nội dung liên lạc (Financial documents; Registration forms & T&C; Handbooks; Messages & letters); quản lý template, phiên bản và trạng thái, change log, phân quyền, preview, quy tắc sử dụng mẫu; trách nhiệm của Fees & Payments, Joining & Leaving, onboarding, Communication; các điểm cần chốt.

## Claude (02/12)

Đối chiếu: nội dung summary khớp SRS Administration mục 3 Templates (3.1 Financial documents, 3.3 Handbooks, 3.4 Messages & letters, BR-ADM-043, BR-ADM-047) và task Plane BBA-34 "1.4.2.01 BBA template pack", không khớp BBA-114 "3.4.4.01 Checklist templates – CRUD" (Learning). Hỏi BA xác nhận trước khi viết lại.

## Người dùng (02/12)

> [Bảng scope BBA-114: quản lý checklist template (xem, chi tiết, tạo, sửa, xoá; điều kiện xoá mẫu đã dùng cần chốt); phạm vi áp dụng (brand, level, năm học, kỳ học); cấu trúc (Domain, Objective/Goal); sắp xếp thứ tự; sao chép từ năm học trước.] Check thử lại xem scope của BBA-114 có những này không?

## Claude (02/12)

Đối chiếu từng hạng mục với Plane BBA-114 (mô tả task), SRS Learning 2.1, BR-LRN-001..004, SRS General BR-GEN-005: phần lớn có nguồn; xoá, năm học, thứ tự domain, copy từ năm trước chỉ có nguồn một phần; SRS còn có ngôn ngữ, sub-domain, Draft/Published, phiên bản, import Excel, publish cho Centre mà bảng scope chưa có.

## Người dùng (02/12)

> [Bảng scope BBA-114 bản review lại: 1. Quản lý checklist theo Brand, Level, Language, Year; 2. Chỉnh sửa objective trên Draft, sub-domain qua import, quyền với Domain cần xác nhận; 3. Publish và quản lý phiên bản; 4. Import from Excel; 5. Copy into next year; 6. Where this is used.] Check xem thử nhé

## Claude (02/12)

Đối chiếu với prototype Learning setup › Checklist templates (mở bằng trình duyệt headless) và SRS Learning 2.1: cả 6 mục đều có trên prototype; liệt kê các điểm khác SRS (publish cho Centre được chọn vs "Whole brand"; import tạo template mới/ghi đè Draft vs thêm objective; năm học trên template) và các điểm cần chốt.

## Người dùng (02/12)

> Ok dựng bản nháp BBA-114 lên tao xem thử

## Claude (02/12)

Dựng bản nháp BBA-114 V0.2 (02/12/2026) theo 6 mục scope BA đã review, 4 User Story (xem checklist và nơi sử dụng; sửa Draft và Import from Excel; Publish và phiên bản; Copy into next year), mỗi quy tắc ghi nguồn (Prototype, SRS Learning, SRS General, Plane), 5 câu hỏi mở. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> [Tệp đính kèm: FRS_BBA-114…V0.2_VI_nhap_cho_duyet.docx] Tao có đọc và review qua rồi. Nội dung đại khái đã ổn, và tao cũng có comment vài thông tin trên đó. Đọc và chỉnh sửa thêm 2 chỗ đó nhé là được

## Claude (02/12)

Sửa trực tiếp trên file BA gửi (giữ các chỉnh sửa tay của BA): viết lại FR-005 cho khớp luồng Import from Excel; viết lại BR-008 về phiên bản cho dễ hiểu; tô vàng 2 chỗ sửa, xoá 2 comment đã xử lý. Báo lại các tham chiếu OQ còn sót. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> dọn luôn mấy chỗ OQ rồi update lên Drive

## Claude (02/12)

- Dọn 6 chỗ: bỏ "còn câu hỏi mở ở mục 7" ở Mức sẵn sàng; bỏ câu dẫn OQ-05 (Ngoài phạm vi), OQ-03 (BR-006), OQ-02 (BR-007), OQ-04 (BR-010); hoàn chỉnh câu BR-003 theo prototype (không thêm, sửa, xoá domain trên màn hình).
- Drive: chuyển BBA-114 V0.1 vào thùng rác; tải lên `[FRS] BBA-114-3.4.4.01_Checklist_Templates_V0.2_VI.docx`.
- Git: cập nhật `FRS-BBA-114-checklist-templates.md` (chuyển từ file trên Drive) và README.

## Người dùng (02/12)

> Giờ làm tiếp BBA-116. [Bảng scope: cấu hình nội dung mẫu (cover, sections, photo grid; prototype chưa có màn tạo/sửa); quản lý mẫu theo brand (HQ Curriculum, SRS Learning); áp dụng layout cho lớp — điểm lệch BR-LRN-006 (cùng layout cho cả brand) với prototype (dropdown theo lớp).] Check thêm trên Let Quill xem có sót thông tin nào không.

## Claude (02/12)

- Prototype Portfolio layouts: danh sách layout đã duyệt theo brand (tên, mô tả, ngày duyệt); bảng lớp theo năm với ô chọn layout từng lớp; không có màn tạo/sửa layout.
- Let Quill: WF chương trình học "choose from an approved list rather than designing from scratch"; PRD Parents App BR-7.1 (cover, báo cáo, nhận xét, ảnh); màn tạo portfolio có nút Change ở Template; không có nguồn về ai tạo/duyệt layout, lưới ảnh.
- Dựng bản nháp BBA-116 V0.2 (2 US, 4 câu hỏi mở). Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> [Tệp đính kèm: FRS_BBA-116…V0.2_VI_nhap_cho_duyet.docx] Tao đã update thông tin trong file Doc này. Update lên drive nhé

## Claude (02/12)

- File BA gửi = bản nháp V0.2 + chỉnh sửa của BA (bỏ đoạn 2 mục 2, bỏ OQ-01/03/04, BR-006, AC-006, Phụ lục B; BR-004 rút gọn "Chọn layout theo từng lớp").
- Drive: chuyển BBA-116 V0.1 vào thùng rác; tải nguyên văn file BA gửi lên `[FRS] BBA-116-3.4.4.04_Portfolio_Layouts_V0.2_VI.docx`.
- Git: cập nhật `FRS-BBA-116-portfolio-layouts.md` (chuyển từ file BA gửi) và README.
- Báo lại các tham chiếu OQ còn sót (OQ-03, OQ-04 không còn trong bảng; "OQ-02, OQ-03" ở Ngoài phạm vi; "mục 7").

## Người dùng (02/12)

> [Ảnh màn "Bố cục hồ sơ học tập": Milestone book, Học kỳ journal, Bilingual double page] Quay lại Scope: Quản lý mẫu (HQ Curriculum, CRUD theo brand, điều kiện xoá mẫu đã dùng cần chốt); Sử dụng mẫu khi khởi tạo hồ sơ (Centre Director, BR-LRN-006 cùng bố cục cho cả brand); Lịch sử thay đổi mẫu. Phần bố cục có Thêm/Xoá/Sửa nhưng không biết khách hàng muốn chỉnh bố cục như thế nào → hỏi Let Quill.

## Claude (02/12)

Hỏi Let Quill 4 lượt. Kết quả: WF chương trình học "Portfolio — two routes" (layout chọn từ danh sách đã duyệt; khoá layout sau khi publish; giáo viên thêm ảnh trực tiếp; danh sách đóng hay tăng thêm); Open questions: "Should the Portfolio be fully dynamic, or keep some fixed sections? The final structure was not chosen." và "Is the approved portfolio layout list a closed set, or does it keep growing? It was described as growing"; SRS Learning 6.1 (trang: Cover, About me, domain, Chinese, Summary; Add/Remove/Reorder page); màn tạo portfolio (Template "Modern - Colorful"; Cover: Use Child Photo, Use Room Photo, Use Custom Image); ghi chú Taidii (dựng portfolio từng cái một, 6 tháng một lần). Không có tài liệu nào nêu khách hàng muốn chỉnh gì trong bố cục (logo, màu, font, số ảnh, vị trí rating) và chưa có câu trả lời của khách cho 2 câu hỏi mở.

## Người dùng (02/12)

> Ok dựng lại bản nháp BBA-116 theo scope mới. Nhưng không đề cập đến vấn đề chỉnh sửa thêm Portfolio Layout nha

## Claude (02/12)

Dựng bản nháp BBA-116 V0.3: 3 US (quản lý mẫu bố cục theo brand; sử dụng mẫu khi khởi tạo portfolio theo BR-LRN-006; lịch sử thay đổi mẫu), 3 câu hỏi mở (điều kiện xoá mẫu đã dùng; dữ liệu trước/sau; luồng duyệt). Không đề cập cấu hình nội dung bố cục (cover, section, lưới ảnh). Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> (Ảnh trao đổi với khách hàng: "HQ Admin + Curriculum team sẽ design layout và publish, các trường sẽ chỉ đc chọn layout mà đc publish từ HQ admin và curriculum"; "phase 1 thì em cho import lại các layout mà Taidii đang dùng đi". Ảnh bảng Classes · 2026 trên prototype.)
> Scope BBA-116: 1. Quản lý Portfolio Layout (phase 1 chỉ import) 2. Quản lý Class (tạo, sửa, xoá) 3. Import và duyệt Portfolio layout 4. Tạo, sửa, xoá khi giáo viên tạo portfolio cho lớp (chỉ chọn layout đã public) 5. Lưu log của cả 2

## Claude (02/12)

Dựng lại bản nháp BBA-116 V0.3 theo scope 5 mục: 5 US (quản lý layout; import và duyệt; quản lý Class; giáo viên tạo portfolio cho lớp với layout Đã publish; log của layout và Class). Layout chọn theo lớp (prototype, trao đổi KH), ghi rõ khác SRS BR-LRN-006. Còn 1 câu hỏi mở: định dạng file import từ Taidii. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> Ok duyệt, update lên Drive

## Claude (02/12)

Theo quy trình: xoá V0.2 trên Drive, đưa `[FRS] BBA-116-3.4.4.04_Portfolio_Layouts_V0.3_VI.docx` lên, đồng bộ md và README trên git.

## Người dùng (02/12)

> Giờ gộp lại US-001 và 002 lại. Gộp US-003 và 004 lại, trong US-003 và 4 thì theo như SRS có đề cập đến là brand nào chọn Portfolio nào thì cả lớp của brand đó dùng theo => mô tả theo SRS đã chốt dị luôn hen, chứ không còn class nữa

## Claude (02/12)

Dựng bản nháp BBA-116 V0.4: 3 US (quản lý, import và duyệt layout; áp dụng layout cho brand và portfolio theo SRS BR-LRN-006, BR-LRN-029; log của layout và layout áp dụng của brand). Bỏ quản lý Class. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> 1. Gửi thư mục template portfolio (Drive). 2. US-002 chưa hiểu ý. Khi áp dụng Portfolio cho 1 trẻ, người dùng phải tạo 1 phiếu lưu thông tin như Brand và Portfolio đã được publish theo Brand. Tạo xong sẽ quản lý thông tin Brand này.

## Claude (02/12)

Thư mục có 5 portfolio PDF xuất từ Taidii (The Schoolhouse, Brighton, Small Wonder, Odyssey, Agape); mỗi brand có cấu trúc riêng. File có dữ liệu cá nhân của trẻ nên không trích nội dung vào tài liệu, chỉ ghi là nguồn "Mẫu Taidii". Viết lại US-002 thành phiếu áp dụng layout theo brand: tạo phiếu (brand, layout Đã publish của brand), danh sách phiếu, sửa, xoá; mỗi brand một phiếu (BR-LRN-006); phiếu đã dùng không xoá (BR-GEN-005). Log gồm layout và phiếu. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> Ok duyệt, update lên Drive

## Claude (02/12)

Theo quy trình: xoá V0.3 trên Drive, đưa `[FRS] BBA-116-3.4.4.04_Portfolio_Layouts_V0.4_VI.docx` lên, đồng bộ md và README trên git.

## Người dùng (02/12)

> Update thêm BBA-116: 1. Tao có chỉnh sửa vài thông tin và có comment trong đó, đọc qua và check, sau đó điều chỉnh. 2. US-002 đặt tên "Phiếu áp dụng" nghe sao sao, đặt tên lại. US-002 chỉ quan tâm việc tạo và quản lý thông tin; việc áp dụng layout cho trẻ chỉ là BR, không tính trong chức năng.

## Claude (02/12)

Tải file BA đã sửa trên Drive; giữ nguyên các chỉnh sửa của BA (mã FRS, "xóa", bỏ bớt nguồn, BR-002/003/005, lịch sử chỉ còn 0.1, bỏ FR-006 cũ phần CD). Comment BA ở BR-007 ("phiếu đã dùng không xóa": có trong scope không, xóa thế nào, cần duyệt không): không có trong scope, nguồn là SRS GEN BR-GEN-005; đề xuất bỏ BR-007, xóa cấu hình chỉ bỏ khỏi danh sách và ghi log, không cần duyệt. Đổi "Phiếu áp dụng" thành "Cấu hình layout theo brand". US-002 chỉ còn tạo và quản lý thông tin; áp dụng cho trẻ chỉ còn BR-005, đưa vào ngoài phạm vi. Bỏ OQ-01. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> (Gửi file BBA-116 V0.4 đã sửa: US-002 đổi tên thành "Cấu hình portfolio của trẻ theo brand") update lên drive nhé

## Claude (02/12)

Đưa nguyên file BA gửi lên Drive: xoá V0.4 cũ, đưa `[FRS] BBA-116-3.4.4.04_Portfolio_Layouts_V0.4_VI.docx` mới lên, đồng bộ md trên git.

## Người dùng (02/12)

> (Bảng scope Checklist Template 7 mục: xem và tra cứu; cấu hình nội dung và kỳ áp dụng; import Excel; chỉnh sửa bản nháp; publish; sao chép sang năm học mới; lịch sử phiên bản và nơi sử dụng.) Kiểm tra xem Checklist Template trên prototype hiện đã chốt được gì chưa, xuống Let Quill tìm hiểu.

## Claude (02/12)

Hỏi Let Quill 7 lượt và xem lại prototype (tab Checklist templates). Đã có trong SRS Learning 2.1: template theo brand, level, language (BR-LRN-003); Draft/Published, sửa bản đã publish tạo phiên bản mới, report đã bắt đầu giữ phiên bản cũ (BR-LRN-004); publish "Draft to Published; choose the receiving centres; every class of the level uses it at once"; import "Download sample, upload, row-by-row errors, then create a new template or overwrite a Draft"; View history "Template versions, who, when"; HQ Curriculum thiết lập (BR-LRN-001). Chưa có quyết định/câu trả lời của khách cho: kỳ áp dụng ở cấp nào; dòng lỗi bị bỏ qua hay chặn cả file; mục tiêu trùng; ai tạo/xóa cả template; sửa Domain/Sub-domain trên web; bước duyệt trước publish; copy sang năm mới; "Where this is used"; change log trước/sau.

## Người dùng (02/12)

> Big update BBA-114 | BBA-115 | BBA-116. BBA-114 (Rating): danh sách; thêm, sửa, xoá theo Brand, Centre, Class (hỏi Let Quill, xem prototype), mọi thêm/sửa/xoá phải duyệt; lưu log. BBA-115 (Checklist template): danh sách; thêm mới bằng import theo mẫu, sửa, xoá (nếu có); import hay sửa phải publish mới dùng; lưu log. "BBA-146": quản lý template theo brand; import template theo brand (thiết kế mẫu template nháp, nội dung dạng biến như {student}); quản lý brand áp dụng template nào; chỉ tạo cho brand, áp dụng template đã xác nhận; lớp thuộc brand dùng template của brand.

## Claude (02/12)

Theo Plane: BBA-114 là Checklist templates, BBA-115 là Rating scales; khối "BBA-146" theo nội dung là BBA-116 Portfolio layouts. Làm theo nội dung, giữ số ticket trên Plane.

Let Quill và SRS: thang chấm đặt theo brand (SRS LRN 2.1, BR-LRN-001); không nguồn nào nói Centre hay Class, chỉ có nguyên tắc kế thừa thiết lập country → brand → cluster → centre (SRS ADM BR-ADM-036); không nguồn nào yêu cầu duyệt thay đổi learning setup. Prototype Rating scales: 2–5 mức mỗi brand, tên mức, ký hiệu; What a parent sees theo brand. Checklist import: Domain, Sub-domain (tùy chọn), Objective; "row-by-row errors, then create a new template or overwrite a Draft". Portfolio: Build pages gồm Cover, About me (name, date of birth, class, height, weight), domain pages, Chinese page, Summary.

Dựng 3 bản nháp: BBA-114 V0.3 (3 US: danh sách; import, copy, sửa, xoá Draft, publish; log và phiên bản), BBA-115 V0.2 (3 US: danh sách theo Brand, Centre, Class; thêm, sửa, xoá qua duyệt; log), BBA-116 V0.5 (từ V0.4 BA đã sửa; thêm biến dữ liệu trong template, Phụ lục C mẫu template và danh sách biến, cấu hình chỉ cho brand) và file PDF mẫu template portfolio nháp 6 trang. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (02/12)

> Update lên drive nhé

## Claude (02/12)

Theo quy trình: xoá BBA-114 V0.2, BBA-115 V0.1, BBA-116 V0.4 trên Drive; đưa BBA-114 V0.3, BBA-115 V0.2, BBA-116 V0.5 và `Mau_template_portfolio_nhap_BBA-116.pdf` lên; đồng bộ md, README và PDF mẫu trên git.

## Người dùng (03/12)

> BBA-114 đã oki => Pass. BBA-115 cần sửa: 1. US-001 chỉ quản lý danh sách thang chấm của Brand, phần ẩn hiện cho phụ huynh không nằm trong US-001. 2. US-002 thêm, xóa, sửa đã ổn; phần giáo viên không chấm rồi ẩn hiện cho phụ huynh không nằm trong US-002, loại bỏ. 3. US-003 đã ổn; nội dung ẩn hiện cho phụ huynh không có trong này.

## Claude (03/12)

BA đã sửa trực tiếp file V0.2 trên Drive: thang chấm chỉ theo Brand, bỏ bớt nguồn, lịch sử chỉ còn 0.1, bỏ BBA-49 khỏi BR-004, FR-004 còn dở. Giữ các chỉnh sửa đó, làm thống nhất "chỉ Brand" cho toàn tài liệu (bỏ Centre, Class ở luồng, UI, VAL, AC, dữ liệu), hoàn thiện FR thêm thang. Bỏ toàn bộ phần ẩn hiện objective chưa chấm cho phụ huynh khỏi US-001/002/003 (FR, BR, UI, AC, thuật ngữ, nguồn); chỉ ghi ở ngoài phạm vi. Đánh lại mã cho liên tục. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (03/12)

> (Đổi giới hạn context của phiên sang 1M bằng `/autocompact 1000000`.) Gửi file BBA-115 V0.2 đã tự chỉnh sửa: "Tao có chỉnh sửa lại nội dung rồi nè. Update lên drive nhé"

## Claude (03/12)

So sánh với bản nháp: BA chỉ biên tập câu chữ (viết thành câu hoàn chỉnh, "Log" đổi thành "Lịch sử thao tác", US-003 đổi tên "Lịch sử thang chấm"), không đổi mã hay phạm vi. Theo quy trình: xoá BBA-115 V0.2 cũ trên Drive, đưa file của BA lên với tên `[FRS] BBA-115-3.4.4.03_Rating_Scales_V0.2_VI.docx`, đồng bộ md trên git. README giữ nguyên (vẫn 0.2).

## Người dùng (03/12)

> BBA-115 và BBA-116 đã ổn. Đi tiếp BBA-117: quản lý năm học của 1 Brand; trong năm học tạo nhiều kỳ (check Let Quill xem có ràng buộc số Term không); có Term bị khóa (xem hướng dẫn trong Prototype tab academic-year). Lọc theo Brand, bổ sung lọc niên khóa. Thêm, sửa năm học, không xóa; 1 brand chỉ 1 năm học. Trong năm học tạo kỳ; kỳ được thêm, xóa, sửa; các kỳ không trùng thời gian (Kỳ 1 01/01–01/03, Kỳ 2 01/02–01/04 là không được).

## Claude (03/12)

Nguồn: Plane BBA-117 là "3.4.4.05 Release calendar – CRUD", không có task riêng cho năm học; SRS LRN 2.1 (Manage academic year, Manage terms), BR-LRN-001, BR-LRN-002 (mặc định 4 kỳ). Let Quill: không có nguồn nào quy định số kỳ tối thiểu hoặc tối đa; wireframe BBA-70 (bản nháp) ghi một brand học 2 semester; không có nguồn về xóa năm học, trùng kỳ, khóa kỳ. Prototype: tạo năm học sinh sẵn 4 kỳ trống; kỳ bị khóa khi có báo cáo đã xuất bản hoặc hóa đơn gắn vào, chỉ đổi ngày qua 3 bước Yêu cầu, Ảnh hưởng, Xác nhận; hướng dẫn màn hình bước 3–10. Viết lại BBA-117 thành "Academic Year & Terms – CRUD" V0.2: US-001 danh sách (lọc Brand, niên khóa), US-002 thêm, sửa năm học (không xóa, mỗi Brand một năm học cho mỗi niên khóa), US-003 thêm, sửa, xóa học kỳ (không trùng thời gian, kỳ bị khóa). Lịch phát hành báo cáo để ngoài phạm vi. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (03/12)

> Tao hiểu lầm rồi, có tab Release Calendar (prototype Learning › Setup › Release calendar). Xem thử có tài liệu nào liên quan trên Let Quill.

## Claude (03/12)

Prototype tab Release calendar: chọn Brand; tần suất phát hành Monthly/Termly/Semesterly (lưu ngay); bảng kỳ lấy ngày từ Academic year & terms (chỉ xem); cột Parents (Released kèm người và ngày, hoặc Held đến ngày kết thúc kỳ); thao tác Release to parents và Hold. Hướng dẫn màn hình bước 23–25: Release phát hành mọi báo cáo đã hẹn ngày của Brand; Hold không thu hồi báo cáo đã phát hành; lịch sử phát hành (phạm vi, thời điểm phụ huynh xem, số báo cáo, người đặt). Let Quill: không có tài liệu riêng cho BBA-117; SRS LRN 1.1, BR-LRN-001, BR-LRN-005, BR-LRN-024; SRS Centre Director App P5 (publish now hoặc on the release date); portfolio không có phát hành theo lịch ở Phase 1 (SRS LRN 1.2); không có nguồn về Hold, lịch sử phát hành, thông báo, nhắc giáo viên, theo Centre. Báo lại BA, chờ chốt scope.

## Người dùng (03/12)

> Chỗ phát hành báo cáo (theo kỳ, theo tháng…): check Let Quill vai trò của phần Phát hành đó để làm gì.

## Claude (03/12)

Let Quill: tần suất phát hành (monthly, termly, by semester) do HQ Curriculum đặt theo Brand (BR-LRN-001, BR-LRN-005); tần suất quyết định cách chia kỳ báo cáo, mỗi kỳ báo cáo có ngày bắt đầu nhập, ngày kết thúc nhập, ngày phát hành; báo cáo đã duyệt phát hành ngay hoặc tự động vào ngày phát hành (BR-LRN-024; SRS Centre Director App P5); trẻ học đủ 3 tháng tính đến ngày bắt đầu nhập mới được làm báo cáo (BR-LRN-017); portfolio làm theo semester và gắn báo cáo cùng kỳ (BR-LRN-029, BR-LRN-030). Curriculum workflows: nhịp hiện tại 4 kỳ một năm, phát hành cuối kỳ; yêu cầu theo tháng hoặc semester được thêm trên lịch đó. Mẫu brand: Agape theo term, Odyssey theo semester; không có brand nào theo tháng. Không có nguồn về số báo cáo mỗi năm theo từng lựa chọn, ai yêu cầu và vì sao.

## Người dùng (03/12)

> Hiểu là: chọn "Theo tháng" thì 1 kỳ 3 tháng là 3 báo cáo, 1 năm 12 báo cáo; chọn "Theo kỳ" thì 1 năm 4 kỳ là 4 báo cáo. Có đúng không?

## Claude (03/12)

Đúng về hướng: theo BR-LRN-005 mỗi đợt báo cáo có ngày nhập và ngày phát hành, nên số báo cáo mỗi trẻ mỗi năm bằng số đợt (theo kỳ 4, theo semester 2, theo tháng khoảng 12). Lưu ý: không nguồn nào ghi con số cụ thể; kỳ không phủ kín 12 tháng (prototype có nghỉ giữa kỳ, ví dụ tháng 6), nên số báo cáo theo tháng tùy lịch; trẻ chưa đủ 3 tháng thì chưa có báo cáo (BR-LRN-017). Cần khách xác nhận trước khi ghi vào FRS.

## Người dùng (03/12)

> BBA-117 tạm bỏ qua. Review qua 1 lượt tài liệu BBA-145, DOTB-544, DOTB-567, DOTB-568, BBA-148, DOTB-570, BBA-146.

## Claude (03/12)

Đối chiếu Drive và git: BBA-145 (Drive sửa chính tả "thỏa") và BBA-146 (Drive: BR-004 bỏ "What was served", tách dòng, lịch sử chỉ còn 0.1) mới hơn git; đã đồng bộ md trên git theo Drive. Review chéo 7 tài liệu: OQ treo ở BBA-145 và BBA-148 (không còn mục câu hỏi mở); BBA-148 US-003 trùng HISUINTERN-570 US-001; BBA-146 AC-013 còn "What was served" sau khi BR-004 đã bỏ, BBA-148 BR-009 vẫn có; Sleep không còn ghi hiển thị giờ bắt đầu, kết thúc thay cho Time it happened; mã tài liệu còn FRD-, chính tả "xoá", "khoẻ", "thoả"; phụ lục nguồn có nguồn không dùng; module của HISUINTERN-570 lệch nhau. Gửi BA danh sách, chờ duyệt mới sửa.

## Người dùng (03/12)

> Đi từng cái. Chốt scope BBA-145. Hiểu hiện tại: phụ huynh xem được thông tin trẻ khi (1) trẻ trên SMS có quan hệ với phụ huynh, (2) phụ huynh được cấp quyền xem thông tin trẻ, kể cả danh sách bên ngoài. Hỏi Let Quill Child Switcher đang có yêu cầu gì.

## Claude (03/12)

Let Quill không trả về nguồn riêng cho Child switcher; Plane BBA-145 không có mô tả. Nguồn tìm được: SRS Parents App 1.1 (switching between children), 1.2 My children (View linked children, Switch child, View child profile, View classes), BR-PAR-002/003/004/005/007, AC-PAR-001; prototype /children (thẻ trẻ: tên, brand, Centre · lớp, quốc gia, nhãn Viewing; "Switching a child updates the whole app"). Ticket nội bộ HISUINTERN-544 ghi "Đổi con đã có ở BBA-145" và giữ View linked children, profile, classes. Điều kiện (2) cấp quyền theo từng trẻ không có nguồn; gần nhất là BR-PAR-005 (người giám hộ không phải cha mẹ chỉ có tài khoản khi có yêu cầu và cha mẹ đồng ý). Đề xuất scope gửi BA chốt.

## Người dùng (03/12)

> Đọc qua tài liệu SRS này (link Google Drive: BBA-SMS-SRS-Parents-App-v0.1.docx).

## Claude (03/12)

File là SRS Parents App v0.1 (sửa lần cuối 29/10/2026), trùng 100% nội dung với bản đã dùng. Phần liên quan BBA-145: 1.1, 1.2 My children (Switch child), mục 2 Who uses it (Parent/guardian, Primary contact, Billing contact, Second guardian "has an own account and sees the same children"), P1 bước 2, BR-PAR-001 đến BR-PAR-005, BR-PAR-054, AC-PAR-001, 10.2 Profile (View parent profile: children). Không có quy tắc cấp quyền xem theo từng trẻ.

## Người dùng (03/12)

> Quay lại BBA-145: xoay quanh tiêu đề scope "Tap the child card to switch between children across centres/brands/countries; remembers the last-viewed child; every screen reloads for the selected child." Chuyển trẻ A sang B; chọn thì tải thông tin mới nhất; treo ứng dụng, mở ứng dụng khác rồi quay lại vẫn hiển thị thông tin đang xem. Sau đó: phải có điều kiện hiển thị danh sách trẻ nữa.

## Claude (03/12)

Viết lại BBA-145 V0.2 (bản nháp) theo 3 ý của tiêu đề: US-001 danh sách trẻ để chuyển và điều kiện hiển thị (BR-001 hai điều kiện), US-002 chuyển trẻ (tải thông tin mới nhất, không còn dữ liệu trẻ trước kể cả lúc đang tải, lỗi tải thì thử lại), US-003 ghi nhớ trẻ xem gần nhất (quay lại từ nền giữ trẻ và màn hình, làm mới; mở lại app hiện trẻ gần nhất; lần đầu hoặc trẻ không còn hợp lệ thì chọn trẻ đầu tiên). Hồ sơ con, lớp học để ở HISUINTERN-544; tự chuyển trẻ khi mở thông báo để ngoài phạm vi. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (03/12)

> Hỏi lại câu "Một tài khoản thấy mọi trẻ đủ điều kiện, kể cả khác Centre, Brand, quốc gia. Thẻ trẻ gồm tên, Brand, Centre, lớp, quốc gia, trẻ đang xem có nhãn Viewing" là sao; các nội dung còn lại ổn. Sau giải thích: "Nếu vậy thì ghi rõ ra luôn".

## Claude (03/12)

Viết rõ trong BBA-145 V0.2: FR-001 mô tả thẻ trẻ (tên, Brand, Centre · lớp, quốc gia, có ví dụ) và nhãn Viewing chuyển theo trẻ đang xem; BR-002 mô tả một tài khoản đăng nhập một lần thấy đủ các con ở Centre, Brand, quốc gia khác nhau, có ví dụ Sarah với 3 con; cập nhật UI, thuật ngữ, AC-005. Chỉ tô vàng các chỗ sửa lần này. Gửi BA duyệt.

## Người dùng (03/12)

> Gửi file BBA-145 V0.2 đã chỉnh: "update theo nội dung file này lên drive nhe".

## Claude (03/12)

So sánh với bản nháp v2: BA chỉ biên tập câu chữ (viết thành câu hoàn chỉnh, "Hệ thống" thành "Ứng dụng" ở các hành vi trên app, đổi tên US-001 "Xem danh sách trẻ", US-002 "Chuyển sang xem trẻ khác", "Người review" thành "Người rà soát"), không đổi mã hay phạm vi. Theo quy trình: xóa BBA-145 V0.1 trên Drive, đưa file của BA lên với tên `[FRS] BBA-145-4.1.1.01_Child_Switcher_V0.2_VI.docx`, đồng bộ md trên git.

## Người dùng (03/12)

> HISUINTERN-544: View linked children (BR-PAR-002), View child profile (ảnh, tên, brand, centre, lớp, nước), View classes (lớp chính + enrichment kèm giáo viên; không hiện trẻ khác, BR-PAR-003). Này giống mô tả thông tin đúng không?

## Claude (03/12)

Đúng: cả 3 là chức năng xem, chỉ đọc (BR-PAR-006 phụ huynh không sửa ghi danh, lớp, Centre). View linked children trùng BBA-145 US-001 (danh sách và thẻ trẻ). Prototype: /children là danh sách của BBA-145; /profile có phần đầu trẻ (tên, Brand · Centre · lớp, nút Switch) và hồ sơ phụ huynh; không có màn lớp học, lớp enrichment, giáo viên, ảnh trẻ, quốc gia riêng. Đề xuất 544 chỉ giữ hồ sơ con và lớp học, dẫn chiếu BBA-145 cho danh sách.

## Người dùng (03/12)

> HISUINTERN-544: 1. Danh sách con theo BBA-145. 2. Hồ sơ con (trẻ đang xem): ngoài thông tin cơ bản trên Plane còn thông tin theo prototype Parents App (avatar, lớp, trung tâm, tên, brand; Routine, Health… của trẻ; thông tin khác). 3. Lớp học là một tab khác: giáo viên đang dạy lớp và các lớp ngoại khóa của trẻ.

## Claude (03/12)

Prototype Parents App: Home có phần đầu trẻ (tên, Brand, Centre, quốc gia, lớp) và các ô tính năng của trẻ (Routines, Attendance, Announcements, Class Updates, Photo Gallery, Health, Fees & Payments, Survey & Consent; All features thêm Portfolio, Class List, Leave Request); Profile có phần đầu trẻ, dải dị ứng, bệnh lý, lối vào Health. Màn Class List (/class-list): lớp chính trước rồi lớp enrichment; mỗi lớp có tên lớp, loại (Main class, Paid enrichment), Study period, Lead teacher. Đề xuất cấu trúc 2 US gửi BA chốt.

## Người dùng (03/12)

> Nhầm sang Home, sẽ mô tả lại scope HISUINTERN-544 theo Profile. Trước đó cần report sếp: PM xin gia hạn sprint; mục tiêu tài liệu Sprint 5 xong 61/65 item trước 8/12, 9/12 gửi 4 item còn lại, chốt 65 item trước 14/12; mỗi người xem lại số lượng, độ phức tạp, lên kế hoạch, nêu rủi ro và điều kiện hoàn thành. Chỉ lấy task của mình.

## Claude (03/12)

Lấy lại task trên Plane (BBA, DOTB) giao cho BA: 19 task FRS Sprint 5 (BBA-49, 114, 115, 116, 117, 145, 146, 148, 149, 150, 151; HISUINTERN-544, 546, 567, 568, 570, 580, 581, 582). Phân loại theo tình trạng thực tế: 4 đã chốt (114, 115, 116, 145); 7 có bản nháp cần chỉnh theo review; 6 có V0.1 chưa review (cụm Attendance App); 544 đang làm lại scope; 117 chờ khách xác nhận. Soạn báo cáo kế hoạch: 18 item trước 8/12, BBA-117 ngày 9/12; rủi ro và điều kiện. Ghi chú riêng: các task Sprint 4 còn mở trên Plane (BBA-53, BBA-67) không đưa vào báo cáo.

## Người dùng (03/12)

> Sửa tình trạng: đã lên tài liệu chờ review BBA-114/115/116/145/146; đã duyệt BBA-146. Khó khăn: BBA-117 không có tài liệu tham khảo nên pending; các tài liệu còn lại đã soạn nhưng chưa review nên vẫn Todo.

## Claude (03/12)

Viết lại báo cáo theo tình trạng BA đưa: 1 đã duyệt (146), 4 chờ review (114, 115, 116, 145), 13 đã soạn chưa review (Todo), 1 pending (117). Kế hoạch: review 13 item từ 03/12 đến 08/12, gửi 18 item trước 08/12, 117 ngày 09/12 nếu có nguồn.

## Người dùng (04/12)

> HISUINTERN-544 theo màn Profile: 1. Hồ sơ con (trẻ đang xem): họ tên, lớp, brand, Centre; thêm thông tin liên hệ phụ huynh, sức khỏe của trẻ, điểm danh kèm người đưa đón… 2. Lớp học là tab khác: giáo viên đang dạy lớp, lớp ngoại khóa. 3. Danh sách con theo BBA-145.

## Claude (04/12)

Màn Profile trên prototype gồm: phần đầu trẻ (dải dị ứng, bệnh lý, tên, Brand · Centre · lớp, nút Switch), lối vào Health, Parent profile, Family & contacts, Authorised pickup, Account settings, Communication preferences, Referral code, Marketing emails, App language, Withdrawal, Sign out. Đối chiếu Plane: hồ sơ phụ huynh, liên hệ gia đình, cài đặt thông báo thuộc HISUINTERN-564; sức khỏe thuộc HISUINTERN-548; điểm danh kèm người đưa, người đón thuộc HISUINTERN-546; thêm, gỡ người đón thuộc BBA-181, BBA-182; đăng nhập HISUINTERN-543; rút học HISUINTERN-561. HISUINTERN-544 ước lượng 1 MD. Đề xuất 544 giữ phần thông tin trẻ và lối vào các mục, tab Lớp học theo màn Class List; gửi BA chốt.

## Người dùng (04/12)

> Chốt scope HISUINTERN-544: danh sách con theo BBA-145; US-001 hồ sơ trẻ đang xem (màn Profile: họ tên, lớp, Brand, Centre; các phần khác chỉ là lối vào; chỉ xem, BR-PAR-006); US-002 tab Lớp học (màn Class List: lớp chính trước, lớp ngoại khóa sau; tên lớp, loại lớp, thời gian học, giáo viên phụ trách; BR-PAR-003, BR-PAR-007).

## Claude (04/12)

Viết lại HISUINTERN-544 V0.2 (bản nháp) đúng scope đã chốt: 4 FR, 3 BR, 2 DATA, 7 AC, 5 trang; ví dụ theo prototype (Emma, Nursery 2 · Kindness, Creative Movement). Ngoài phạm vi ghi ticket phụ trách từng phần (548, 564, BBA-181, BBA-182, 543, 561, 546). Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (04/12)

> US-001 hiểu sai. Xem profile của trẻ gồm 4 khối: thông tin trẻ (họ tên, lớp, trường…); thông tin phụ huynh và người phụ trách; sức khỏe căn bản (bệnh gì, dị ứng gì); lớp học (lớp hiện tại, lớp năng khiếu). Gộp thành 1 US.

## Claude (04/12)

Viết lại HISUINTERN-544 V0.2 thành 1 US "Xem hồ sơ trẻ" với 4 khối (FR-001 đến FR-004) theo màn Profile và Class List: khối phụ huynh có họ tên, quan hệ, điện thoại, nhãn Billing contact; khối sức khỏe có dị ứng, bệnh lý và lối vào View in Health, phân biệt chưa khai báo (S4-Q Q-70-09); khối lớp học có lớp chính trước, lớp năng khiếu sau, ẩn khi trẻ tạm nghỉ. Người đón được ủy quyền để ngoài phạm vi (BBA-181, BBA-182). Gửi BA duyệt.

## Người dùng (04/12)

> Gửi file HISUINTERN-544 V0.2 đã chỉnh, update lên Drive theo file này.

## Claude (04/12)

BA chỉnh: rút gọn mục đích, phạm vi; bỏ ví dụ và nguồn trong FR-001 đến FR-004 (FR-002 bỏ nhãn Billing contact, FR-003 bỏ lối vào View in Health, FR-004 chỉ còn lớp chính, giáo viên phụ trách, lớp năng khiếu); bỏ BR-004 (tạm nghỉ) và AC-006. Theo quy trình: xóa HISUINTERN-544 V0.1 trên Drive, đưa file của BA lên với tên `[FRS] HISUINTERN-544_My_Children_V0.2_VI.docx`, đồng bộ md trên git.

## Người dùng (04/12)

> Gửi file HISUINTERN-567 V0.1 đã chỉnh, update lên Drive theo file này.

## Claude (04/12)

BA chỉnh câu chữ (viết thành câu hoàn chỉnh, "sức khoẻ" thành "sức khỏe", "update" thành "bài đăng (Moment)", mã tài liệu FRS-, "Module" thành "Phân hệ"), không đổi mã hay phạm vi. Theo quy trình: xóa bản cũ trên Drive, đưa file của BA lên với tên `[FRS] HISUINTERN-567_Student_List_Child_Profile_V0.1_VI.docx`, đồng bộ md trên git.

## Người dùng (04/12)

> Gửi file HISUINTERN-568 V0.1 đã chỉnh: bỏ BR-006, đánh số lại, rồi update lên Drive.

## Claude (04/12)

Bỏ BR-006 (duyệt người đón trên SMS Web) và AC-008 (AC chỉ kiểm tra BR-006). BR-006 và AC-008 là mã cuối nên các mã còn lại không phải đánh lại. Xóa bản cũ trên Drive, đưa bản đã sửa lên với tên `[FRS] HISUINTERN-568_Allergy_List_Authorised_Pickup_V0.1_VI.docx`, đồng bộ md trên git.

## Người dùng (04/12)

> Gửi BBA-114 có comment của lead (4 comment: danh sách template hay object; sửa domain, sub-domain và ghi đè Draft nào; thêm Centre; khi nào lưu phiên bản). Sau đó: phần sửa domain lead dựa vào prototype tab Checklist templates, xin nguồn đúng tài liệu đó.

## Claude (04/12)

Trả lời 4 comment theo SRS LRN 2.1, BR-LRN-004 và hướng dẫn màn hình prototype. Kiểm tra prototype tab Checklist templates (Small Wonder · N2 · English · 2026, chọn Edit as a new draft): mỗi domain (Literacy, Numeracy, Motor Skills, Social-Emotional) chỉ có thao tác trên objective (↑, ↓, Edit goal, Delete goal, ô "Add a learning goal…" và Add) và nút Publish; không có thao tác thêm, sửa, xóa domain; không hiển thị sub-domain. Hướng dẫn màn hình bước 18 chỉ nói sửa, đổi thứ tự, xóa, thêm mục tiêu. Domain, sub-domain chỉ vào template qua file import (bước 16). SRS LRN 2.1 "Edit checklist template" lại ghi sửa được domain, sub-domain khi Draft: hai nguồn lệch nhau.

## Người dùng (04/12)

> Comment "Nếu muốn thêm centre cho template thì phải làm sao?": cho nguồn tham khảo trên SRS.

## Claude (04/12)

SRS Learning v0.1 không có chức năng thêm Centre cho template đã publish. Nguồn liên quan: P1 bước 4, 2.1 Publish template, 2.1 Edit checklist template, 2.1 View history, BR-LRN-004, AC-LRN-001; prototype hướng dẫn màn hình bước 21 (Xuất bản cho: toàn thương hiệu hoặc các trung tâm được chỉ định). Cách "Edit as a new draft rồi publish chọn thêm Centre" là suy ra từ các nguồn này, cần lead hoặc khách xác nhận.

## Người dùng (04/12)

> Hiểu câu hỏi của lead: template đã publish rồi thì làm sao thêm được Centre vào.

## Claude (04/12)

Prototype tab Checklist templates: "Where this is used" (Small Wonder · N2 · v3) chỉ liệt kê 4 Centre, lớp đang dùng và số báo cáo theo phiên bản, không có thao tác thêm Centre; hộp thoại Publish có "Effective from" và "Publish to" (The whole brand hoặc Named centres). SRS và prototype đều không có thao tác thêm Centre cho bản đã publish. Đưa 2 phương án: (A) Edit as a new draft rồi publish chọn thêm Centre, tạo phiên bản mới, theo SRS và prototype; (B) thêm thao tác "Thêm Centre" trên bản đã publish, không tạo phiên bản mới, chưa có nguồn, cần khách xác nhận.

## Người dùng (04/12)

> 1 template dùng cho nhiều ngôn ngữ? Có khác gì nhau không hay chỉ translate? Trả lời và hỏi Let Quill.

## Claude (04/12)

Let Quill và SRS: mỗi template thuộc một Brand, một Level, một Language (BR-LRN-003); tiếng Trung là domain riêng với objective riêng, không phải bản dịch (SRS LRN 2.1 Create checklist template). Curriculum Workflows "English and Chinese are not translations of each other": hai bộ kỹ năng liên quan nhưng riêng biệt, mỗi ngôn ngữ (Anh, Trung, Mã Lai) có checklist và domain riêng; ánh xạ một-một làm sai năng lực trẻ. Mẫu Agape có bảng song ngữ Trung–Anh 15 mục, khác bảng Language and Literacy 29 mục. Lớp nhiều giáo viên thì mỗi người chấm domain ngôn ngữ của mình. Còn mở: quan hệ giữa checklist Anh và Trung cùng level (chờ 2 ví dụ thực tế), mẫu tiếng Mã Lai, brand nào dạy Mã Lai, brand nào gộp Anh–Trung.

## Người dùng (04/12)

> Scope BBA-114: còn thiếu quản lý objective của template và áp dụng template cho Centre khi đã publish, muốn bổ sung Centre. Chốt: giao diện cách A (tab trong màn template); publish chưa chọn Centre thì cảnh báo, buộc chọn; bỏ Centre thì báo cáo đang chấm giữ nguyên.

## Claude (04/12)

Viết lại BBA-114 V0.4 (bản nháp) dựa trên bản BA trên Drive, 5 US: US-001 danh sách checklist template (đổi tên theo comment); US-002 thêm, xóa, publish (publish chỉ có Effective from; chưa có Centre thì buộc chọn, VAL-003; mỗi template tối đa 1 Draft, BR-006); US-003 quản lý objective (theo prototype: sửa objective trên Draft, domain và sub-domain chỉ đổi qua import; Edit as a new draft; phiên bản tạo khi publish; objective chung cho mọi lớp của level); US-004 áp dụng template cho Centre (tab Centre áp dụng, thêm hoặc bỏ Centre bất cứ lúc nào, không tạo phiên bản, còn ít nhất 1 Centre; ghi rõ lệch SRS 2.1, AC-LRN-001); US-005 phiên bản và log (thêm log đổi Centre). 13 FR, 13 BR, 5 VAL, 4 DATA, 23 AC, 11 trang. Gửi BA duyệt.

## Người dùng (04/12)

> Hỏi lại FR-006 ngày hiệu lực. Sau đó: suy nghĩ case ngày hiệu lực (bản nháp lưu ở đâu; ý BA: màn quản lý template lưu bản chính và bản nháp đã publish chờ ngày hiệu lực; đến ngày thì bản chính hết hạn, bản nháp thành active; bản nháp chưa set ngày thì import đè; đã set ngày thì import ra bản nháp mới, được xóa). Case áp dụng cho lớp để báo cáo: template đang dùng ở 3 Centre A B C, gần ngày báo cáo bỏ Centre A; một lớp dùng 2 template được không. Tìm thêm trường hợp. Prototype là màn Progress reports.

## Claude (04/12)

Ngày hiệu lực chỉ có trên prototype (hộp thoại Publish "Effective from", hướng dẫn bước 20), SRS 2.1 không có. Xem prototype Progress reports: báo cáo theo lớp và kỳ, hạn nộp (Due 8 Dec 2026), trạng thái Not started, Part-way, Submitted, With the director, Approved, Scheduled, Published; SRS 5.1, BR-LRN-017 đến BR-LRN-027. Phân tích gửi BA: mô hình trạng thái Draft, Chờ hiệu lực, Đang áp dụng, Hết hiệu lực (mỗi loại tối đa 1, trừ Hết hiệu lực); quy tắc import, publish, hủy lịch, chuyển trạng thái theo ngày; case bỏ Centre gần kỳ báo cáo theo trạng thái báo cáo; một lớp dùng nhiều template theo ngôn ngữ, không quá 1 template mỗi ngôn ngữ; chốt phiên bản theo báo cáo hay theo kỳ; các trường hợp thêm.

## Người dùng (05/12)

> Chốt case ngày hiệu lực và áp dụng Centre: (1) publish lần đầu với ngày tương lai xem như tạo mới, không cảnh báo ở Progress reports; (2) ngày hiệu lực rơi giữa kỳ không cần quan tâm, nhưng phải thông báo trước khi publish nếu template đã có báo cáo trong kỳ (chưa có báo cáo: đổi được; đã có báo cáo nộp: thông báo người publish; đã set bản trước: hỏi thay thế); (3) copy năm sau vẫn phải duyệt, không có ngày mặc định; (4) bắt buộc có Centre nên không có case chưa có Centre khi đến ngày. Case 2: thêm Centre phải kiểm tra Centre thuộc Brand và Centre đã có template chưa; bỏ Centre trong kỳ báo cáo thì cảnh báo. Thêm rule: nếu Brand, Level, Language đã có template thì bản nháp tự chép Centre của template trước.

## Claude (05/12)

Viết lại BBA-114 V0.4 (bản nháp v2): mô hình 4 trạng thái Draft, Scheduled, Published, Expired (BR-008); Effective from bắt buộc, không mặc định, không trước hôm nay (BR-009, VAL-004); đến ngày hiệu lực tự chuyển trạng thái (BR-010); publish có kiểm tra thay thế bản Scheduled và cảnh báo khi đã có báo cáo nộp trong kỳ (FR-008); Draft tự chép Centre áp dụng (FR-006, BR-012); thêm Centre kiểm tra thuộc Brand và Centre đã có template cùng Level, Language, Year (FR-014, VAL-006, VAL-007); bỏ Centre trong kỳ nhập báo cáo thì cảnh báo xác nhận (FR-015, BR-017). 17 FR, 20 BR, 8 VAL, 4 DATA, 35 AC, 14 trang. Chưa chốt: hủy lịch bản Scheduled, phiên bản theo báo cáo hay theo kỳ (đang theo báo cáo, đúng SRS BR-LRN-004), Toàn Brand có tự áp dụng Centre mở sau.

## Người dùng (05/12)

> Ok duyệt, update lên Drive.

## Claude (05/12)

Theo quy trình: xóa BBA-114 V0.3 trên Drive, đưa BBA-114 V0.4 (bản nháp v2 đã duyệt) lên với tên `[FRS] BBA-114-3.4.4.01_Checklist_Templates_V0.4_VI.docx`, đồng bộ md trên git; cập nhật README sprint-5 cho BBA-114 (0.4), BBA-145 (0.2) và HISUINTERN-544 (0.2).

## Người dùng (05/12)

> Gửi BBA-145 V0.1 và BBA-146 V0.1 (bản VI đã hoàn thiện): duyệt sang bản tiếng Anh, dùng từ ngữ giáo dục và từ phổ thông dễ đọc.

## Claude (05/12)

Dịch 2 tài liệu sang tiếng Anh bằng cách giữ nguyên file Word của BA (định dạng, bảng, mã FR/BR/AC), thay chữ theo từng đoạn: 262 đoạn duy nhất, không còn chữ tiếng Việt. Từ vựng: child, parent, class, teacher, staff member, Centre, Brand; giữ tên tính năng và field tiếng Anh (Routines, Time it happened…). Ngày đổi sang dạng "03 Dec 2026". Ghi nhận bản VI "done" của BBA-145 khác bản đang có trên Drive (V0.2) và còn vài điểm cần BA xem lại (xem phản hồi). Bản EN gửi BA duyệt; chưa đưa lên Drive hay git.

## Người dùng (05/12)

> Ok duyệt, update bản EN lên Drive.

## Claude (05/12)

Đưa 2 bản tiếng Anh lên Drive (chưa có bản EN cũ nên không xóa gì): `[FRS] BBA-145-4.1.1.01_Child_Switcher_V0.1_EN.docx` và `[FRS] BBA-146-4.1.2.01_Routines_V0.1_EN.docx`. Đồng bộ md `.EN.md` và README trên git. Không đụng bản VI trên Drive.

## Người dùng (05/12)

> Sửa các điểm lệch rồi cập nhật bản VI lên Drive.

## Claude (05/12)

BA đã tạo thư mục con trên Drive (Done cho bản VI đã hoàn thiện, EN cho bản tiếng Anh); đưa file mới vào đúng thư mục của file cũ. Sửa 4 điểm lệch của BBA-145 trên nền file VI "done" của BA: VAL-001 thống nhất với AC-009 (ẩn thông tin trẻ, báo "This information is not available.", đưa về danh sách trẻ); FR-005 giữ trẻ và màn hình đang xem (bỏ "quay lại màn hình home"); BR-003 viết rõ không còn thông tin của trẻ trước, kể cả lúc đang tải; bỏ khoảng trắng thừa ở FR-004, FR-005. Phiên bản 0.2 (đồng bộ tên file trên Drive), footer v0.2. Giữ nguyên các chỉnh sửa khác của BA (bỏ Phụ lục B, bỏ ví dụ ở FR-001, BR-002). Xóa bản VI V0.2 cũ và EN V0.1 trên Drive, đưa VI V0.2 và EN V0.2 lên; đồng bộ md và README. BBA-146 chưa sửa.

## Người dùng (07/12)

> Gửi BBA-148 V0.2 đã điều chỉnh từ ngữ, update lên Drive theo tài liệu; xem lại format, thấy đang dùng format sai.

## Claude (07/12)

So file BA gửi với file trên Drive: nội dung chỉ khác ở từ ngữ; file BA và file Drive đều bị lệch định dạng so với mẫu Sprint 4 (tiêu đề và đề mục mất đậm, đổi font do mở lại qua trình soạn thảo). Dựng lại tài liệu từ toàn bộ chữ của BA vào đúng mẫu: tiêu đề đậm, đề mục đậm màu xanh, bảng theo mẫu. Chuẩn hóa hình thức: "Mức sẵn sàng:" có dấu hai chấm, tiêu đề US và mã UI theo dạng "BBA-148: US-002 - tên" như BBA-145/146, "Người review" thành "Người rà soát" cho khớp BBA-145. Giữ nguyên từ ngữ, tiêu đề tiếng Việt và mọi nội dung BA đã sửa. Xóa bản cũ trên Drive, đưa bản mới lên; đồng bộ md và README. Còn mở: mã OQ-01, 02, 03, 04, 06 vẫn nhắc trong tài liệu nhưng không có mục câu hỏi mở.

## Người dùng (07/12)

> Gửi BBA-149 bản BA biên tập: update theo file này và check format tài liệu.

## Claude (07/12)

Dựng lại BBA-149 từ toàn bộ chữ của BA vào đúng mẫu định dạng (như BBA-148). Chuẩn hóa: tiêu đề US và mã UI dạng "BBA-149: US-001 - tên"; "Mức sẵn sàng:" có dấu hai chấm; "Người rà soát"; phiên bản 0.2 cho khớp tên file trên Drive (file BA ghi 0.1). Giữ nguyên từ ngữ, tiêu đề tiếng Việt, mục 7 Câu hỏi mở (OQ-01). Kiểm tra mã liên tục, độ phủ AC, không còn tham chiếu treo. Xóa bản cũ trên Drive, đưa bản mới lên; đồng bộ md và README.

## Người dùng (07/12)

> BBA-149: loại bỏ các thông tin liên quan đến việc trẻ đi bus.

## Claude (07/12)

Bỏ luồng thay thế lọc theo xe buýt, BR-002 (bộ lọc xe buýt, tài xế, phụ xe, Q-75-10, BR-ATT-008) và AC-003 (xe buýt A có 7 trẻ). Đánh lại mã: BR-003..005 thành BR-002..004, AC-004..006 thành AC-003..005. Thêm vào ngoài phạm vi "Check-in, check-out trẻ đi xe buýt (HISUINTERN-583)" (tô vàng). Kiểm tra mã liên tục, không còn chữ xe buýt. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (07/12)

> Ok duyệt, update lên Drive.

## Claude (07/12)

Trước khi thay file: BA đã sửa file BBA-149 trên Drive lúc 03:18 (đổi tên thành V0.1; tiêu đề về "Handover Photo Capture"; phiên bản 0.1; bỏ câu "Chính sách lưu ảnh còn chờ BBA xác nhận ở mục 7"; FR-002 bỏ "toàn màn hình" và "chuyển giữa camera trước và sau"). Gộp các chỉnh sửa đó vào bản bỏ xe buýt (không tô vàng), xóa file cũ, đưa lên với tên `[FRS] BBA-149-4.4.1.03_Handover_Photo_Capture_V0.1_VI.docx`; đồng bộ md và README.

## Người dùng (07/12)

> Gửi BBA-150 V0.2 bản BA biên tập: update BBA-150.

## Claude (07/12)

Dựng lại BBA-150 từ toàn bộ chữ của BA vào đúng mẫu định dạng. Chuẩn hóa: mã tài liệu và thuật ngữ FRD thành FRS; tiêu đề US và mã UI dạng "BBA-150: US-001 - tên"; "Mức sẵn sàng:"; "Người rà soát"; tiêu đề tài liệu giữ tên tiếng Anh "Authorised Pickup Verification" (BA vừa đổi BBA-149 về tên tiếng Anh). Giữ nguyên từ ngữ và lịch sử 0.1, 0.2 BA đã sửa. Xóa bản cũ trên Drive, đưa bản mới lên; đồng bộ md và README.

## Người dùng (07/12)

> BBA-151 chỉ đo nhiệt độ khi check-in và check-out tại cổng; bỏ các thông tin cho phép thêm mới hay đo trong ngày (ví dụ FR-002 "thêm lần đo nhiệt độ bất kỳ lúc nào trong ngày").

## Claude (07/12)

Lấy bản BBA-151 mới nhất trên Drive (BA sửa lúc 06:56), sửa: FR-002 thành nhập nhiệt độ khi check-out; BR-001 chỉ đo tại cổng khi check-in, check-out, không thêm lần đo khác (ghi khác SRS ATT BR-ATT-013); bỏ luồng đo thêm trong ngày, nhãn lần đo (On arrival, After nap…), thay bằng lượt đo (check-in hoặc check-out); sửa mục đích, phạm vi (đo thêm trong ngày đưa ra ngoài phạm vi), tác nhân, tổng quan, User Story, DATA-001, AC-005, thêm AC-006, thuật ngữ, nguồn Scope BA, phụ thuộc check-out. Chuẩn hóa định dạng như BBA-148..150. Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (07/12)

> Ok duyệt, update lên Drive.

## Claude (07/12)

File BBA-151 trên Drive không đổi kể từ bản dùng để sửa (06:56). Xóa bản cũ, đưa bản đã duyệt (không tô vàng) lên với tên `[FRS] BBA-151-4.4.1.05_Gate_Temperature_Entry_V0.2_VI.docx`; đồng bộ md và README.

## Người dùng (07/12)

> Có, bắt buộc đo nhiệt độ khi check-out luôn.

## Claude (07/12)

BBA-151: FR-002 thành "yêu cầu nhiệt độ khi check-out"; VAL-001 áp dụng cho check-in và check-out; luồng ngoại lệ, bảng UI (bắt buộc khi check-in và check-out), phạm vi, tổng quan, nguồn Scope BA cập nhật theo; thêm AC-007 (lưu check-out khi chưa có nhiệt độ thì không lưu). Gửi BA duyệt; chưa đưa lên Drive.

## Người dùng (07/12)

> Mô tả lần cuối BBA-151: (1) chỉ ghi nhận đo nhiệt độ của trẻ tại cổng cho 2 trường hợp check-in, check-out; (2) bỏ FR-004 (hiển thị các lần đo), Attendance App không quan tâm đo mấy lần; (3) FR-003 tham khảo FRS BBA-74 Temperature Readings v0.2 xem ngưỡng gì.

## Claude (07/12)

BBA-74 (Signed-off 02/12/2026) BR-002: ngưỡng sốt theo quốc gia, mặc định 37.5°C; số đo trên ngưỡng hiện đỏ, thông báo cho giáo viên và CD qua Teacher app, CD app, SMS, nội dung "{Child Name} – {Class Name} has a temperature above the fever threshold of {X}°C. Current temperature: {Y}°C."; BR-006: nhận 36.0–40.0°C bước 0.1. Viết lại BBA-151: bỏ FR-004, bước hiển thị trong ngày, AC thêm lần đo; BR-001 chỉ ghi nhận khi check-in, check-out; luồng chính gộp check-in, check-out; FR-003, BR-004 theo BBA-74 (trên ngưỡng, ghi chú khác SRS "bằng hoặc trên"); thêm BR-006, VAL-002, AC-007 (37.5 không sốt), AC-008 (41.0 không lưu) theo BBA-74 BR-006, bỏ mục Câu hỏi mở OQ-01; bỏ nguồn không dùng (SRS CHF, SRS PAR). Gửi BA duyệt.

## Người dùng (07/12)

> Update lên Drive.

## Claude (07/12)

File BBA-151 trên Drive có lần lưu lúc 07:18 nhưng nội dung không đổi so với bản đưa lên lúc 07:15. Xóa bản cũ, đưa bản chốt (không tô vàng) lên với tên `[FRS] BBA-151-4.4.1.05_Gate_Temperature_Entry_V0.2_VI.docx`; đồng bộ md và README.

## Người dùng (07/12)

> Gửi BBA-151 bản BA biên tập cho dễ đọc: update lại tài liệu.

## Claude (07/12)

BA chỉ sửa câu chữ, không đổi mã hay phạm vi. Dựng lại vào đúng mẫu định dạng; chuẩn hóa tiêu đề US và mã UI dạng "BBA-151: US-001 - tên", "Mức sẵn sàng:"; sửa lỗi gõ "Phiên bản: 0." thành 0.2; tiêu đề tài liệu giữ tên tiếng Anh "Gate Temperature Entry" như BBA-149, BBA-150 (file BA ghi "Ghi nhận nhiệt độ tại cổng"). Xóa bản cũ trên Drive, đưa bản mới lên; đồng bộ md và README.

## 07/12/2026 — BBA-114: tái cấu trúc 4 US (nháp chờ duyệt)
- User: gộp US-001 (danh sách) và US-002 (import/xóa); chỉ lọc, không tìm kiếm; xóa template Draft/Scheduled phải duyệt, duyệt sau ngày hiệu lực thì không có hiệu lực; US quản lý object (thêm/sửa/xóa Domain, Sub-domain, Objective; tối thiểu 1-1-1; copy năm sau kèm Centre, ở Draft; sắp xếp); US Centre (thêm/xóa; không xóa Centre đã có lớp chấm điểm khi Published; bỏ rule thêm Centre); US log.
- Claude: dựng bản nháp dựa trên bản Drive user sửa ngày 07/12 08:38; 4 US, 18 FR, 21 BR, 8 VAL, 5 DATA, 34 AC; highlight phần thay đổi. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive." → Claude: kiểm tra Drive không có sửa mới sau 08:38; bỏ highlight; xóa bản V0.4 cũ, đưa bản mới lên cùng thư mục; đồng bộ md và README.

## 07/12/2026 — BBA-114: sửa theo comment review (nháp chờ duyệt)
- User sửa trực tiếp trên Drive (09:28): bỏ "số objective" ở FR-001, xóa FR-006 (cảnh báo trước publish), bỏ nguồn FR-005/FR-007, Sub-domain bắt buộc trong file mẫu, bỏ câu cuối BR-007. 9 comment: BR-007 không giới hạn Scheduled; viết rõ BR-009, BR-010; BR-011..013 trùng FR; gộp FR thêm/sửa/xóa với FR sắp xếp; nghiên cứu sửa Scheduled → về bản nháp, ghi đè nháp hiện có.
- Claude: giữ các chỗ user sửa; gộp nội dung BR-011..013 vào FR rồi bỏ; gộp FR-010/011; viết lại BR-009/BR-010 kèm ví dụ; thêm FR chuyển Scheduled về Draft; đề xuất VAL chặn trùng ngày hiệu lực giữa các bản Scheduled; đánh số lại. Chưa đưa lên Drive.

## 08/12/2026 — BBA-148/149/150/151: sửa theo comment review của sếp (nháp chờ duyệt)
- User gửi 4 file đã review, yêu cầu làm đúng theo comment, không tự đổi chỗ không comment; bỏ phụ lục nguồn tham chiếu và mọi trích dẫn nguồn (SRS, PRD, task nội bộ…).
- Claude: bỏ Phụ lục B và trích dẫn nguồn ở cả 4 file. BBA-148: FR-004 mô tả cách chỉnh riêng từng trẻ theo prototype Teacher App (chỉnh nhanh Amount eaten / Contents / Mood trên dòng trẻ; Open form cho đủ trường; Milk, Sleep chỉ qua Open form); BR-007 đồng bộ với FR-001 (chỉ trẻ đã check-in); BR-012 ghi rõ Logged by hiển thị gì. BBA-149: tên nhân viên không hiển thị trên Parents App nhưng hệ thống vẫn lưu; sau khi lưu không sửa/xóa, hủy kèm lý do (void). BBA-150/151: Module "Kiosk" → Attendance App (Plane: 4.4 Attendance App (gate kiosk) › Kiosk). BBA-151: bỏ các mục ngoài phạm vi theo comment, ghi đo các round khác thuộc Temperature entry (Teacher App) và Temperature readings (SMS Web); BR-002 cho nhập thay vì chọn; bỏ Dependencies. Chưa đưa lên Drive.
- User: "Ok duyệt, update 4 file lên Drive" → Claude: kiểm tra Drive không có sửa mới sau 07/12; bỏ highlight; xóa 4 bản cũ, đưa 4 bản mới lên cùng thư mục (giữ tên file như trên Drive); đồng bộ md và README. Các câu hỏi còn mở (giữ "Hiển thị nhiệt độ cho phụ huynh" ở 151, Kiosk ở 149, Dependencies ở 148/149, OQ treo, phiên bản) giữ nguyên như bản nháp.

## 08/12/2026 — BBA-114: sửa theo 31 comment (nháp chờ duyệt) + mockup tạo thủ công
- User gửi bản nháp có comment: hướng 2 tạo thủ công (nghiên cứu + mockup); FR-003..FR-007 viết ngắn, chuyển rule xuống BR/VAL; kiểm tra trùng Draft theo Brand-Level-Language-Year-Version-Status, không ghi đè; Scheduled sửa → về Draft, xóa ngày hiệu lực, giữ version; chỉ Copy to next year mới chép Centre; xóa template không cần duyệt; gộp BR-006/007; Published không sửa, không có Edit as a new draft; làm rõ "đánh số" = Version; đổi tên US-003, thêm FR thêm/xóa Centre, FR-015 chuyển thành BR.
- Claude: viết lại spec (18 FR, 21 BR, 9 VAL, 4 DATA, 34 AC); bỏ nguồn tham chiếu và Phụ lục B theo quy ước mới; Version cấp khi tạo Draft (max+1, không dùng lại); mockup màn tạo template thủ công đăng dạng artifact riêng tư. Chưa đưa lên Drive.
- User trả lời 4 câu: không ghi đè nữa; vẫn hỏi xác nhận khi chuyển Scheduled về Draft; giữ Edit as a new draft (copy nội dung template thành bản nháp mới, có kiểm tra trùng); BR-010 cũ không cần thêm.
- Claude: FR-011 giữ Edit as a new draft trên Published (chép domain, sub-domain, objective, thứ tự; Version mới; kiểm tra trùng BR-007); BR-007, BR-010, luồng, UI, log cập nhật; thêm AC-024/AC-025, đánh số lại AC. Chưa đưa lên Drive.
- User: Edit as a new draft cũng chép Centre; Copy to next year = tạo template năm sau; Edit as a new draft = tạo bản sao template Published để sửa thay vì import mới.
- Claude: FR-011, BR-010, luồng thay thế, UI, AC-024 cập nhật (bản sao gồm cả Centre áp dụng). Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: kiểm tra Drive không có sửa mới sau 07/12 09:28; bỏ highlight; xóa bản V0.4 cũ, đưa bản mới lên cùng thư mục; đồng bộ md và README.

## 08/12/2026 — BBA-115: sửa theo 4 comment của sếp (nháp chờ duyệt)
- Comment: danh sách hiển thị dạng bảng?; "dạng sao hoặc dạng mức" chưa rõ; giới hạn 2–5 mức?; yêu cầu duyệt ở đâu?
- Claude: tra prototype Rating scales (mỗi mức có Label, Printed symbol, How many symbols; để trống ký hiệu thì bản in hiện chữ; "Two to five levels per brand"; Edit scale → Save scale, không có bước duyệt; màn My approvals chưa có loại Rating scale). Sửa FR-001 + UI sang dạng bảng; FR-003 mô tả ký hiệu/chữ và số lượng ký hiệu; FR-005 + luồng + UI: duyệt ở màn My approvals, loại Rating scale; DATA-001 thêm số lượng ký hiệu; bỏ trích dẫn nguồn và Phụ lục B. Giữ giới hạn 2–5. Chưa đưa lên Drive.
- User: comment danh sách là hỏi cách tổ chức quản lý thang chấm; đổi thành "dạng ký hiệu hoặc chữ"; check giới hạn số mức và yêu cầu duyệt trên Let Quill và SRS.
- Claude: SRS Learning 2.1 chỉ ghi "Create rating scale: Per brand; stars or levels, with a name for each level" và "Edit rating scale: Level names and order"; không có giới hạn số mức, không có bước duyệt, không có chức năng xóa; quy tắc chung "records that have been used are never deleted". Let Quill xác nhận như vậy. SRS Administration: người duyệt chỉ cấu hình ở Approval routes (BR-ADM-018), các route mặc định không có rating scale. Giới hạn 2–5 chỉ có trên prototype. Trả FR-001/UI về như cũ, bổ sung BR-002 mô tả cách tổ chức; FR-005 thêm Approval routes. Chưa đưa lên Drive.
- User: (1) màn quản lý Brand (thêm, sửa, xóa); bấm Brand mở chi tiết, trong đó thêm, sửa, xóa thang chấm; (2) mỗi Brand tối thiểu 1 thang, không giới hạn số thang; (3) không có quy trình duyệt.
- Claude: viết lại BBA-115: US-001 Quản lý Brand, US-002 Quản lý thang chấm của Brand, US-003 Lịch sử; bỏ duyệt, trạng thái, vai trò người duyệt; bỏ giới hạn 2–5 mức (mỗi thang ít nhất 1 mức); không xóa được thang cuối cùng của Brand. 7 FR, 5 BR, 3 VAL, 3 DATA, 14 AC. Chưa đưa lên Drive.
- User trả lời: bỏ giới hạn số mức (ít nhất 1 mức) — đúng; màn chỉ liệt kê Brand có sẵn để vào chi tiết; 1 Brand chỉ có 1 thang; Brand đã có Centre/lớp/báo cáo không cho xóa; Brand mới không bắt buộc tạo thang ngay.
- Claude: US-001 thành Danh sách Brand (không thêm/sửa/xóa Brand); US-002 thêm thang khi Brand chưa có, sửa thang, không xóa thang; tối đa 1 thang/Brand (VAL-002). 6 FR, 5 BR, 2 VAL, 2 DATA, 12 AC. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: Drive không có sửa mới sau 03/12; bỏ highlight; xóa bản V0.2 cũ, đưa bản mới lên cùng thư mục (lần gọi đầu bị gián đoạn do worker khởi động lại, đã kiểm tra rồi đưa lại); đồng bộ md và README.
- User (kèm ảnh màn Rating scales): "Còn thêm xóa sửa của Brand đâu ??" → Claude giải thích đã bỏ theo câu trả lời số 2, nhận câu số 4 lệch với câu số 2, đề xuất đưa lại; user: "Ok làm theo hướng đó đi".
- Claude: US-001 Quản lý Brand: thêm, sửa tên, xóa Brand (tên bắt buộc, không trùng; xóa hỏi xác nhận; Brand đã có Centre, lớp hoặc báo cáo không xóa được); lịch sử ghi thao tác Brand; đánh số lại FR/BR/VAL/DATA/AC. 7 FR, 6 BR, 4 VAL, 3 DATA, 15 AC. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: Drive không có sửa mới; bỏ highlight; xóa bản cũ, đưa bản mới lên cùng thư mục; đồng bộ md và README.
- User hỏi có nên tách thang chấm theo năm → Claude đề xuất; user: không cần, chỉ hỏi. User nhắc quy tắc tô vàng các phần đã cập nhật.
- Claude: dựng lại BBA-115 bản đã duyệt, tô vàng mọi chỗ khác bản sếp review (so sánh tự động theo dòng và ô bảng, sau khi bỏ trích dẫn nguồn ở bản gốc). Chưa thay trên Drive, chờ user chọn.
- User: "Thay bản tô vàng lên Drive, làm luôn cho 114, 148–151".
- Claude: tô vàng tự động mọi chỗ khác bản reviewer review (114: bản có comment của BA; 115, 148–151: bản sếp review), không tính phần bỏ trích dẫn nguồn. Kiểm tra Drive: BBA-115 (09:08, đổi phiên bản về 0.1) và BBA-148 (04:13, BR-009 thêm dấu "+" từng loại, bỏ câu Mood chờ OQ-04) có sửa sau lần đưa lên; đã gộp vào. Xóa 6 bản cũ, đưa 6 bản tô vàng lên cùng thư mục, giữ tên file; đồng bộ md (115, 148) và README.
- User gửi bản BBA-115 do GPT biên tập (md), yêu cầu chắt lọc rồi cập nhật vì bản GPT sai so với gốc.
- Claude: giữ cấu trúc, mã và template của bản đã duyệt; lấy các câu GPT viết rõ hơn (mục 2, tác nhân, tổng quan, user story, luồng, BR-002, lịch sử chung/theo Brand, thuật ngữ Mức chấm); không lấy các chỗ sai/mất nội dung (FR-004–006 rút gọn mất chi tiết, BR-004 "FRS không đặt số mức tối đa", BR-005 bỏ ý Brand luôn còn thang, đổi tên tiêu đề mục, bỏ Given/When/Then, mất thông tin phiên bản/tính năng ở đầu trang). Bản nháp tô vàng, chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: Drive không có sửa mới; xóa bản cũ, đưa bản biên tập (giữ tô vàng so với bản sếp review) lên cùng thư mục; đồng bộ md. 3 điểm GPT nêu (tên tính năng có "+ show unrated", xử lý thang khi xóa Brand, mức đã dùng bị đổi tên/bỏ) chưa chốt, giữ nguyên.
- User hỏi phần "What a parent sees" (prototype) nghĩa là gì, đặt bật/tắt ở đâu; Claude giải thích (theo Brand, chỉ áp dụng cho mục tiêu giáo viên bỏ qua; nguồn: tên task Plane BBA-115 "+ show unrated to parents per brand", SRS LRN 2.1 "Set display of unrated objectives", BR-LRN-018), đề xuất đặt trong chi tiết Brand. User đồng ý, yêu cầu viết US-004 và dựng giao diện.
- Claude: thêm US-004 (FR-008–010, BR-007–009, VAL-005, DATA-004, AC-016–021); mặc định công tắc tắt theo prototype; 2 câu mặc định đánh dấu Chờ BBA xác nhận; bỏ mục này khỏi ngoài phạm vi; lịch sử ghi thao tác sửa cấu hình. Dựng mockup tương tác (artifact riêng tư). Chưa đưa lên Drive.

## 08/12/2026 — Quy ước mới cho tài liệu nội bộ (task DOTB / HISUINTERN)
- User: tài liệu nội bộ chỉ cần danh sách tính năng, rule, flow, UI component (label tiếng Anh), prototype; lược bỏ phần khác; không cần bản tiếng Anh. Áp dụng cho các task DOTB đã làm.
- Claude: lấy bản mới nhất trên Drive của HISUINTERN-544, 546, 567, 568, 570, 580, 581, 582 (khớp repo); rút gọn: giữ đầu trang, Danh sách tính năng, theo từng US: FR, luồng chính/thay thế/ngoại lệ, BR, VAL, UI Components (nhãn, loại, bắt buộc bằng tiếng Anh), Prototype; bỏ kiểm soát tài liệu, mục đích, phạm vi, tác nhân, user story, dữ liệu, AC, phụ thuộc, phụ lục, trích dẫn nguồn (giữ tham chiếu chức năng sang task khác như BBA-149). Đổi mã tài liệu FRD- thành FRS-. Tô vàng nhãn đã đổi. Bản nháp, chưa đưa lên Drive.

## 09/12/2026 — Tài liệu nội bộ DOTB: duyệt bản rút gọn, sửa 544 theo review, đưa lên Drive
- User: "oki" bản rút gọn; gửi lại 544, 567, 568 "đợi review", yêu cầu sửa rồi cập nhật Drive.
- Claude: 567, 568 giống hệt bản Drive, không có comment. 544 có comment reviewer: "người phụ trách" → "người giám hộ"; hồ sơ không có lớp ngoại khoá; tách Hồ sơ (định danh, dị ứng, lớp chính, Centre, Brand, Country, phụ huynh/người giám hộ, người đưa đón; thêm người đưa đón; không sửa thông tin cá nhân, phụ huynh) và Danh sách lớp (lớp chính, ngoại khoá + tên lớp, loại lớp, Study period, Lead teacher theo prototype Class List). Thêm BR-006 cho trẻ tạm nghỉ (trước đây nhắc BR-004 không tồn tại). Xóa 8 bản cũ, đưa 8 bản rút gọn (giữ tô vàng) lên cùng thư mục; đồng bộ md và README.

## 09/12/2026 — BBA-114: chia lại US-001 / US-002 (nháp chờ duyệt)
- User hỏi US-001 và US-002 có bị hiểu lầm không (không dẫn dắt). Claude nêu: "template" mang 2 nghĩa (cả bộ vs một Version); các cách tạo Draft rải ở 2 US, quy tắc tạo Draft nằm ở US-001; tạo thủ công lặp với sửa nội dung; VAL-007 và BR-007 dùng phạm vi chặn khác nhau.
- User: màn tạo thủ công = màn sửa nội dung, đề xuất chuyển import/thêm/xóa/sửa sang US-002. Claude đề xuất chuyển mọi cách tạo Draft + quy tắc đi kèm sang US-002, US-001 chỉ còn danh sách, publish, xóa; thống nhất "template" = cả bộ, "Version" = một bản. User đồng ý.
- Claude: US-001 Danh sách, publish và xóa template (FR-001–004, BR-001–007, VAL-001–003, AC-001–012); US-002 Tạo và soạn nội dung template (FR-005–012, BR-008–016, VAL-004–007, AC-013–028); US-003, US-004 giữ nguyên mã. Đánh số lại theo bảng ánh xạ; tô vàng chỗ đổi chữ và cột Linked Rule đổi mã. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: bản Drive đổi thời điểm sửa (03:03) nhưng nội dung giống hệt, không comment; dựng bản tô vàng tích lũy so với bản BA review (196 ô); xóa bản cũ, đưa bản mới lên cùng thư mục; đồng bộ md và README.
- User: xin file mẫu import BBA-114 có sẵn dữ liệu, nhiều trường hợp (1 domain nhiều sub, nhiều objective).
- Claude: prototype ghi định dạng "Domain, Sub-domain (optional), Objective — one row each", nút tải file mẫu không tải được; tạo outputs/bba-sms/sprint-5/mau/BBA-114_Checklist_Import_Mau.xlsx: sheet Template trống; Mau_day_du (5 domain, 11 sub-domain, 18 objective, đủ 5 trường hợp cấu trúc); Mau_toi_thieu_1-1-1; Mau_tieng_Trung; Loi_thieu_du_lieu; Loi_sai_cot; Huong_dan (quy tắc, kết quả mong đợi theo mã FR/BR/VAL). Sub-domain bắt buộc theo BR-008.

## 09/12/2026 — BBA-115: cập nhật theo bản biên tập (bản gọn, nháp chờ duyệt)
- User gửi lại bản GPT biên tập (giống hệt bản 08/12), yêu cầu cập nhật theo nội dung này cho gọn.
- Claude: lấy nội dung bản biên tập (FR, luồng, BR, VAL, UI, AC gọn hơn), giữ khung mẫu FRS (tên mục, Given/When/Then, đầu trang); sửa BR-004 "FRS không đặt số mức tối đa" thành quy tắc "không giới hạn số mức tối đa"; giữ US-004 (hiển thị mục tiêu chưa chấm cho phụ huynh) đã viết theo yêu cầu, đưa phần này vào phạm vi; lịch sử ghi thêm sửa cấu hình hiển thị; Phụ lục B giữ 2 điểm cần xác nhận còn mở. Tô vàng tích lũy so với bản sếp review. Chưa đưa lên Drive.
- User xác nhận US-004 đã bàn hôm 08/12; "Ok duyệt, update lên Drive" → Claude: bản Drive sửa lúc 07:10 chỉ đổi tên thành V0.1, nội dung không đổi; xóa bản cũ, đưa bản gọn (tô vàng tích lũy, 232 ô) lên với tên V0.1; đồng bộ md và README.
- User: gộp US-002 và US-003 (chỉnh sửa đi cùng log) trong BBA-115.
- Claude: gộp Lịch sử thao tác vào US-002 "Thiết lập thang chấm và lịch sử thao tác" (FR-007, BR-006, DATA-003, AC-015, giao diện Lịch sử thao tác, luồng thay thế Xem lịch sử); US-004 đổi thành US-003. Mã FR/BR/VAL/DATA/AC giữ nguyên. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: bản Drive sửa lúc 07:23 nhưng nội dung không đổi, không comment; xóa bản cũ, đưa bản đã gộp US-002/US-003 (giữ tô vàng) lên với tên V0.1; đồng bộ md và README.

## 09/12/2026 — BBA-115 đổi US-001 thành danh sách thang chấm; viết lại BBA-117 (nháp chờ duyệt)
- User (BBA-115): US-001 là danh sách thang chấm theo Brand (Brand | Tên thang chấm | Thao tác), có bộ lọc; thêm mới nhập Brand và thông tin thang; US-002 sửa thông tin bên trong, thêm xóa sửa thoải mái; US-003 ẩn thông tin cho phụ huynh.
- Claude: bỏ thêm/sửa/xóa Brand (về Organisation); US-001 danh sách + lọc Brand + thêm thang (chỉ Brand chưa có thang); US-002 chi tiết thang (sửa tên, thêm/sửa/xóa/sắp xếp mức, không xóa cả thang, ít nhất 1 mức) + lịch sử; US-003 giữ nội dung, đánh số lại. Phụ lục B còn 1 điểm (mức bị đổi/xóa ảnh hưởng báo cáo cũ).
- User (BBA-117): danh sách lịch công bố từng Centre theo Brand; tạo (Brand, Centre, loại lịch 3 loại), kiểm tra trùng Brand-Centre-Năm học; xóa/sửa loại lịch chỉ khi Centre chưa có lớp có báo cáo, nếu có phải đợi hết kỳ; chi tiết sinh bảng theo loại; chỉ bật/tắt hiển thị phụ huynh, tắt thì phụ huynh không thấy dù báo cáo đã công bố; changelog.
- Claude: prototype có Monthly/Termly/Semesterly, cột Term/Starts/Ends/Parents/Action, Released/Held, Release to parents/Hold, liên kết Academic year & terms; SRS LRN BR-LRN-005 "monthly, termly or by semester". Viết lại BBA-117: US-001 danh sách lịch công bố, US-002 chi tiết lịch, US-003 lịch sử thay đổi; mặc định kỳ Held theo prototype; Phụ lục B 3 điểm (Semesterly, tháng ranh giới học kỳ, định nghĩa "đã có báo cáo"). Mã tài liệu FRD- đổi FRS-. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: BBA-115 trên Drive không đổi nội dung; BBA-117 trên Drive là bản cũ tên "(Pending chờ đợi)" (03/12). Xóa 2 bản cũ, đưa BBA-115 (tô vàng tích lũy) và BBA-117 (viết lại, bỏ hậu tố Pending trong tên) lên cùng thư mục; đồng bộ md và README.
- User giải thích lại US-003 BBA-115 (kèm ảnh màn cấu hình "Nội dung phụ huynh thấy" và Bảng đánh giá): 2 ô "Chưa dạy", "Đã dạy nhưng chưa đạt" là chữ in lên báo cáo cho mục tiêu bị bỏ qua, để trống thì in tên lý do; công tắc dành cho mục tiêu "Chưa đánh giá". Claude chỉ ra chiều công tắc mày mô tả ngược nhãn prototype; user chọn cách a: bật thì hiện "Chưa đánh giá", tắt thì ẩn.
- Claude: viết lại US-003 "Nội dung phụ huynh thấy trên báo cáo": công tắc chỉ áp dụng cho mục tiêu chưa đánh giá; mục tiêu đã chấm và bị bỏ qua luôn hiện; 2 ô không bắt buộc, mặc định trống; bỏ VAL-004 và nhãn Chờ BBA xác nhận; AC-014–019 viết lại; thuật ngữ tách Mục tiêu bị bỏ qua / chưa đánh giá. Chưa đưa lên Drive.
- User hỏi gộp US-003 vào US-002 được không và giao diện có đổi được không; Claude đề xuất gộp (cùng màn, cùng Lưu, cùng lịch sử) và liệt kê chỗ màn GPT lệch US-003 mới; user: làm cả 3.
- Claude: (1) BBA-115 nháp gộp US-003 vào US-002 "Chi tiết thang chấm, nội dung phụ huynh thấy và lịch sử thao tác", mã giữ nguyên; (2) cập nhật mockup artifact: danh sách thang chấm theo Brand + lọc + thêm thang; chi tiết thang (Brand, mức, What parents see với 2 ô không bắt buộc, công tắc Not rated, Save chung, lịch sử, xem trước có mục bỏ qua và chưa đánh giá); (3) prompt cho GPT. Chưa đưa lên Drive.
- User: "Ok duyệt, update lên Drive" → Claude: bản Drive không đổi; xóa bản cũ, đưa bản BBA-115 (2 US, tô vàng tích lũy) lên cùng thư mục; đồng bộ md và README.

## BBA-115 — thêm Centre, Display text, tab Parent report settings (09/12/2026)
- User: US-001 thêm Centre (không chọn = Tất cả Centre của Brand, chống trùng Brand–Centre); US-002 thêm "Display text instead of Level name"; US-003 tách thành tab Parent report settings (thêm/sửa/xóa theo Brand–Centre, công tắc bật = hiện "Chưa đánh giá", tắt = ẩn). Nhắc: tài liệu chỉ mô tả FR sơ bộ, tập trung nghiệp vụ, không bê UI.
- Claude: viết bản nháp (FR-001–011, BR-001–008, VAL-001–004, AC-001–020). Lưu ý lệch với HTML: nút Delete thang (BR-004 không cho xóa cả thang, giữ BR); HTML chỉ có ô "Taught but not achieved" (tài liệu giữ 2 ô); tab cấu hình nằm trong chi tiết thang.
- User duyệt → thay file trên Drive (giữ tô vàng so với bản đã review), đồng bộ git.

## BBA-115 — làm gọn BR và viết lại US-003 (09/12/2026)
- User: BR-002 và BR-003 cũ chia nhỏ cho dễ đọc → BR-002 phạm vi, BR-003 chống trùng, BR-004 sử dụng; BR-005 mức chấm, BR-006 chữ hiển thị, BR-007 ký hiệu in.
- User: US-003 FR chỉ mô tả chức năng, BR mô tả nghiệp vụ; bỏ danh sách cấu hình, bỏ chống trùng cấu hình, bỏ BR "mặc định" bịa. Lựa chọn Bỏ qua là ngoại lệ của thang (màn chấm: "Bỏ qua · Chưa dạy", dòng "Phụ huynh thấy: …").
- Chốt US-003: FR-008 thêm/sửa/xóa lựa chọn Bỏ qua và chữ hiển thị; FR-009 bật/tắt "Chưa đánh giá"; FR-010 ghi log. BR-010 không cấu hình thì màn chấm chỉ có các mức; BR-011 có lựa chọn Bỏ qua thì báo cáo lấy chữ đã khai báo, không khai báo thì lấy tên gốc; BR-012 Chưa đánh giá bật hiện/tắt ẩn, mặc định tắt.
- Drive có chỉnh sửa của user (rút gọn FR-001/003/005/006/007, BR-001, BR-009, User Story US-002/US-003, tiêu đề US-003 "Cấu hình hiển thị tiêu đề báo cáo phụ huynh") → đã gộp vào bản mới, thay file trên Drive (giữ tô vàng), đồng bộ git.

## BBA-115 — US-003 tiêu chí Bỏ qua do khách tự nhập (09/12/2026)
- User: "Chưa dạy", "Đã dạy nhưng chưa đạt" chỉ là ví dụ; Centre có thể có nhiều tiêu chí bỏ qua khác, khách tự nhập chứ không chọn.
- Sửa: FR-008 thêm/sửa/xóa tiêu chí Bỏ qua + chữ hiển thị; BR-010 không khai báo thì màn chấm chỉ có các mức; BR-011 HQ tự nhập tên tiêu chí (bắt buộc, không giới hạn số lượng), mỗi tiêu chí thành lựa chọn "Bỏ qua · <tên>", báo cáo lấy chữ hiển thị, trống thì lấy tên tiêu chí. UI: Skip reason, Display text on parent report. AC-015–017 cập nhật.
- User duyệt → Drive không có chỉnh sửa mới, thay file (giữ tô vàng), đồng bộ git.

## BBA-115 — US-003 skip option chọn từ danh sách (10/12/2026)
- Sếp (Mỹ): skip option phải là giá trị chọn từ danh sách để có căn cứ cấu hình; chấm: đã dạy → chọn mức (kể cả "Chưa đạt" nếu thang có), chưa dạy → chọn Chưa dạy, không chọn gì → chưa đánh giá. Muốn thêm skip option thì thêm vào danh sách.
- User: câu hiển thị cho các mức đã có ở US-002 (Display text); "Chưa đánh giá" chỉ bật/tắt như HTML → FR-009/BR-012 giữ nguyên.
- Sửa: FR-008 skip option chọn từ danh sách; BR-011 không nhập tay, mỗi skip option thêm một lần, trống chữ hiển thị thì lấy tên; UI Skip option = dropdown; AC-016/017; Phụ lục B #2 (ai quản lý danh sách skip option); mục 3, 5 cập nhật; thêm câu điều kiện đầu luồng US-002 (đã chọn thang ở US-001) và US-003 (đang ở chi tiết thang).
- User duyệt → Drive không có chỉnh sửa mới, thay file (giữ tô vàng), đồng bộ git.

## BBA-115 — skip option lấy từ mức đã đánh dấu ở US-002 (10/12/2026)
- User: thêm ô tích ngay trong bảng mức của thang (US-002) để chọn mức nào được dùng làm skip option ở US-003.
- Chốt cách 2: chữ phụ huynh thấy dùng Display text của mức (US-002); US-003 bỏ ô Display text, chỉ chọn skip option từ các mức đã đánh dấu và bật/tắt "Chưa đánh giá".
- Sửa: FR-006, BR-010 mới (US-002), cột Skip option, AC-015 mới; US-003 FR-008, BR-011–013 (đổi số), AC-016–020 (đổi số); mục 3, 5, DATA-001; Phụ lục B #2 đổi thành câu hỏi bỏ đánh dấu/xóa mức skip đã dùng.
- User duyệt → Drive không có chỉnh sửa mới, thay file (giữ tô vàng), đồng bộ git.

## BBA-116 — Layout Template theo Brand, gán lớp, Template guide (11/12/2026)
- Review bản Drive (BA sửa 03/12, mới hơn git): còn trích nguồn, lỗi dấu chấm/khoảng trắng, BR-003 cụt câu, thiếu xóa/sửa layout, mâu thuẫn mục 3–4.
- User mô tả lại: (1) danh sách Layout Template theo Brand, thêm (Brand, tên, file; 1 file/template; không giới hạn số template), xóa, lọc Brand; import ban đầu do dev; (2) chi tiết: sửa tên và file, có log; (3) tab gán lớp: chỉ lớp thuộc Brand và chưa dùng template khác cùng Brand, tối thiểu 1 lớp, có log; (4) suy nghĩ mẫu template: kích thước ảnh, thêm/xóa trang như màn Portfolios.
- Claude: xem prototype Portfolios (trang cố định Cover, About Me, Work Sample 2 trang lặp lại, Summary, Checklist, Back cover); đề xuất template = 1 PDF 7 trang nền theo thứ tự cố định + khung vị trí cố định (Template guide), ảnh tự cắt theo khung. Viết lại FRS 0.6: 3 US, 11 FR, 9 BR, 4 VAL, 15 AC; bỏ duyệt/publish, cấu hình theo Brand, biến dữ liệu, nguồn tham chiếu; Phụ lục B 4 câu (lớp chưa gán template, đổi template khi đã có portfolio, gán theo năm học, xác nhận bỏ duyệt). Soạn Template_guide_BBA-116.pdf (nháp, toạ độ là đề xuất chờ dev xác nhận).
- User duyệt → Drive không đổi từ 03/12; xóa bản V0.5, đưa bản V0.6 (giữ tô vàng) và Template guide lên cùng thư mục; đồng bộ git.

## BBA-116 — sửa theo 5 comment trên Drive (11/12/2026)
- Comment: (1) xóa template: có lớp sử dụng thì không xóa; chỉ xóa khi chưa khai báo lớp hoặc lớp chưa có portfolio; portfolio đã submit phải hủy trước; (2) thay file template theo cùng quy tắc; (3) bỏ xem trước (FR, BR, AC); (4) thêm quy tắc bỏ lớp ở US-003 tương tự xóa; (5) nhận PDF hoặc Word, Template guide chỉ để tham khảo, không ép 100%.
- User sửa thẳng trên Drive: FR-001 bỏ "Thao tác"; gộp FR-003..005 thành "thêm, xóa, view"; FR-006 rút gọn; sau đó xóa Phụ lục B và Phụ lục C.
- Claude: viết lại theo comment (9 FR, 9 BR, 6 VAL, 20 AC); định nghĩa "lớp đang sử dụng template" = lớp đã có portfolio làm theo template; Template guide bản nháp 0.2 (PDF hoặc Word, chỉ tham khảo). Khi đưa lên, gộp việc user xóa Phụ lục B, C; dẫn chiếu Phụ lục C đổi sang file Template_guide_BBA-116.pdf.
- User duyệt → thay FRS (giữ tô vàng so với bản V0.5) và Template guide trên Drive, đồng bộ git.

## BBA-116 — thử dựng template từ portfolio mẫu Taidii (11/12/2026)
- Phân tích portfolio mẫu Small Wonder và Learning Vision: file Taidii (PyFPDF) mỗi trang là 1 ảnh JPEG 800×1128 px (~96 dpi), không có lớp chữ hay font; mỗi Brand có bộ loại trang riêng (Small Wonder: Cover, About Me, Work Sample, Progress Report theo domain; Learning Vision: 9 loại trang, Work Sample có 3 bố cục).
- Dựng thử template theo hướng nền + khung: nền làm sạch từ trang mẫu (đã xoá dữ liệu trẻ), đo khung, cắt icon mức chấm; xuất bản demo dữ liệu giả và bản đồ khung; soạn prompt cho GPT dựng màn Portfolio Editor trên prototype. Toàn bộ chỉ nằm trong thư mục làm việc, không đưa lên git hay Drive.
- Còn để ngỏ: cập nhật BR-003 (file thiết kế tham chiếu, dev cấu hình theo từng Brand) và Template guide (danh mục loại trang thay cho 7 trang cố định); quy tắc chọn bố cục Work Sample; xin file nền gốc và font của khách.
- User: tạm chốt BBA-116.

## BBA-117 — FR-007 bỏ nhóm theo học kỳ (11/12/2026)
- User: FR-007 không có nhóm. Claude (trên bản Drive mới nhất, user đã tự xóa Phụ lục B lúc 08:57): FR-007 Monthly = mỗi tháng một dòng; bỏ "Monthly nhóm dòng theo học kỳ" ở UI component; AC-011 sửa theo. User duyệt → thay file trên Drive (tô vàng chỗ sửa), đồng bộ git.

## BBA-114, BBA-117 — bản tiếng Anh (12/12/2026)
- User: dịch BBA-114 và BBA-117 sang tiếng Anh, từ ngữ dễ đọc, đúng ngữ cảnh giáo dục.
- Claude: dịch trên file Word mới nhất (BBA-114 V0.4 trên Drive, có chỉnh sửa của BA ngày 09/12 chưa có trên git; BBA-117 V0.1 bản 11/12), thay chữ theo từng đoạn, giữ định dạng và mã; không còn chữ tiếng Việt; bỏ tô vàng. Từ vựng: Academic year, term, half of the school year, rating, progress report, Release calendar, release period, Release type, Release to parents / Hold, assigned Centres, effective date, sample file.
- User duyệt → đưa 2 file EN lên thư mục EN trên Drive (chưa có bản cũ); đồng bộ git: thêm .EN.md, cập nhật md VI của BBA-114 theo Drive, README.

## BBA-115, BBA-116 — theo góp ý PM và hướng BBA-116 đã chốt (13/12/2026)
- PM (BBA-115): dùng "Skip option" thay cho "Not taught yet"; "Đã dạy nhưng chưa đánh giá" cũng là skip; cấu hình hiển thị cho phụ huynh mở rộng cho mọi mức (cột mới trong bảng mức, mặc định skip = không hiển thị).
- Claude BBA-115: bảng mức thêm Show to parents (BR-011, AC-015–018); bỏ US-003 (chọn skip option, công tắc Chưa đánh giá); gộp chỉnh sửa của BA trên Drive (FR-004, bỏ câu Điều kiện).
- BBA-116 V0.7 theo hướng BA chốt với PM: layout bên triển khai dựng sẵn theo mẫu từng Brand; HQ đặt tên, bật/tắt (không tắt khi đang gán); HQ Curriculum duyệt 1 bước (chờ PM xác nhận), từ chối cần lý do; gán Brand/Centre/lớp, cấp nhỏ ưu tiên; đổi layout chỉ áp dụng portfolio tạo sau; kỳ portfolio theo lịch công bố BBA-117. Gộp chỉnh sửa BR-003 của BA trên Drive.
- Demo tương tác (artifact riêng tư) cho bảng mức và gán layout.
- User duyệt → thay 2 file trên Drive (BBA-116 đổi tên V0.7, giữ tô vàng so với bản reviewer review), đồng bộ git. Template guide V0.6 trên Drive giữ nguyên, chờ user quyết.

## BBA-151 — sửa theo comment của sếp trên prototypemobi (13/12/2026)
- Comment (prototypemobi.vercel.app, mục US · FR · BR · VAL): bộ chọn nhiệt độ mặc định 36.5, nhân viên chọn mức khác hoặc tự nhập, không hiển thị sẵn nhiều mức; khung mức 36.0–40.0 (không phải 36.3). Hai comment thử ở BBA-148 ("â", "đá") không có nội dung, bỏ qua.
- Claude: sửa BR-002, mục 3, UI component Nhiệt độ, AC-002; BR-006/VAL-002 vốn đã 36.0–40.0. User duyệt → thay file trên Drive (giữ tô vàng), đồng bộ git. Chưa đổi trạng thái comment trên prototype.

## BBA-149 + BBA-150 + BBA-151 — gộp thành một tài liệu theo mẫu (14/12/2026)
- User gửi mẫu FRS BBA-80/81/82 (Child Payment Template and Payment Schedule), yêu cầu gộp 149, 150, 151 bắt chước y chang mẫu.
- Claude: dựng trên chính file mẫu (giữ header, footer, style, bảng); phần khung tiếng Anh như mẫu, nội dung tiếng Việt từ bản mới nhất trên Drive (151 bản 13/12); mã đánh liên tục US-001–003 (149, 150, 151), FR-001–010, BR-001–014, VAL-001–004, DATA-001–003, AC-001–018; thêm Related Items, Actors có System, Glossary gộp, Appendix 8.1 thông báo, 8.2 thông báo lỗi; bỏ câu treo OQ-01 ở DATA-001.
- User duyệt → đưa file gộp lên Drive (cùng thư mục), giữ nguyên 3 file riêng; đồng bộ git.

## BBA-149, BBA-150, BBA-151 và tài liệu gộp — bản tiếng Anh (14/12/2026)
- User: dịch 4 tài liệu sang tiếng Anh. Claude: dịch trên file Word mới nhất (149, 150 từ Drive; 151 bản 13/12; tài liệu gộp 14/12), thay chữ theo đoạn, giữ định dạng và mã; không còn chữ tiếng Việt. Ghi chú: DATA-001 bản riêng BBA-149 còn câu "OQ-01" như bản VI.
- User duyệt → đưa 4 file EN lên thư mục EN trên Drive (chưa có bản cũ); đồng bộ git (.EN.md, README).

## BBA-148 — bản tiếng Anh (14/12/2026)
- User: dịch bản VI trên Drive sang tiếng Anh. Claude: dịch trên file Word bản 08/12, giữ định dạng và mã, bỏ tô vàng; giữ nguyên nhãn app và tên trường; OQ-04 (danh mục Mood), OQ-06 (sửa/xóa routine ngày trước) dịch nguyên như bản VI.
- User duyệt → đưa file EN lên thư mục EN trên Drive; đồng bộ git (.EN.md, README).

## BBA-115 — viết lại BR Skip option và hiển thị cho phụ huynh, bản tiếng Anh (14/12/2026)
- User: review nhanh thay đổi 13/12; viết lại BR-010, BR-011 cho dễ hiểu rồi dịch sang tiếng Anh.
- Claude: gộp chỉnh sửa của BA trên Drive (Người rà soát, bỏ Phụ lục B). User đưa câu chữ: Skip option = mức không chấm điểm, mặc định không tích; tách hiển thị cho phụ huynh thành 2 BR (chọn mức phụ huynh được xem; nội dung Display text, trống thì dùng tên mức).
- User duyệt sửa thêm: bỏ BR "Chữ hiển thị" cũ trùng ý (dẫn chiếu chuyển sang BR mới), đánh số lại BR-001–011; bỏ đuôi "(+ show unrated to parents per brand)" ở tên tính năng; sửa thuật ngữ "Chi tiết thang chấm".
- Đưa lên Drive: thay bản VI (tô vàng tích lũy), thêm bản EN vào thư mục EN; đồng bộ git (md, .EN.md, README).

## Tài liệu Mobi — ghi chú UX/UI chưa chốt (17/12/2026)
- User: thêm vào phần UX/UI của mỗi tài liệu Mobi câu "UX/UI hiện tại mang tính tham khảo chưa chốt", cả bản VI và EN.
- Claude: tải 14 file mới nhất trên Drive (BBA-145, 146, 148, 149, 150, 151, tài liệu gộp 149/150/151; VI và EN), chèn câu ghi chú in nghiêng ngay dưới mỗi tiêu đề UI Reference (VI tô vàng; EN "Note: The current UX/UI is for reference only and has not been finalised."), giữ nguyên phần còn lại.
- User duyệt → xóa 14 bản cũ, đưa bản mới lên cùng thư mục, cùng tên; đồng bộ git (md, .EN.md).

## BBA-145 về Home; BBA-146 ngày không có Routine (17/12/2026)
- Người kiểm tra hỏi BBA-145: quay lại app từ background, FR-005 (về Home) lệch AC-010 (giữ màn). User: đã chốt về Home (file V0.1 có FR-005 về Home). Claude nhận lỗi: ngày 05/12 đã sửa FR-005 sai hướng theo AC-010. Sửa lại 6 chỗ theo về Home (phạm vi, tổng quan US-003, User Story, FR-005, luồng chính bước 3, AC-010), VI và EN.
- User (BBA-146): ngày không có Routine có 2 trường hợp: public holiday, event (không có lịch học) hoặc trẻ vắng thì hiển thị thông tin tương ứng; giáo viên/nhân viên chưa nhập hoặc không nhập thì không nêu gì. Claude: luồng thay thế tách 2 trường hợp, thêm BR-006, BR-007; bỏ "xác định lý do ngày không có Routine" khỏi ngoài phạm vi; sửa Trạng thái trống, thuật ngữ, AC-004, thêm AC-018/019, Dependencies thêm lịch Centre và điểm danh. EN thêm AC-017 Mood còn thiếu, bỏ "(Khi)" ở tiêu đề bảng AC.
- User duyệt → thay 4 file (145, 146; VI, EN) trên Drive, cùng tên, cùng thư mục; đồng bộ git.

## BBA-115 — xóa thang, bỏ Progress Report, bỏ Skip option (17/12/2026)
- User: (1) tích Skip option thì Repeat về 1, Printed symbol mất; (2) không đi sâu Progress Report, chỉ mô tả cấu hình và áp dụng thang chấm; (3) thêm chức năng xóa thang ở US-001. Sau đó: bỏ toàn bộ Skip option.
- Claude: thêm FR-005 xóa thang (hỏi xác nhận), luồng thay thế, cột Actions (Sửa, Xóa), AC-009/010; BR-008 ghi lịch sử xóa thang; AC viết lại theo kết quả lưu cấu hình, bỏ AC về chấm và báo cáo; ngoài phạm vi ghi Progress Report. Bỏ Skip option (BR, field, AC, thuật ngữ); Show to parents mặc định tích cho mọi mức. Đánh số lại FR-006–008, BR-009–010, AC-011–018 (8 FR, 10 BR, 18 AC).
- User duyệt → thay bản VI (thư mục hiện tại) và EN trên Drive; đồng bộ git (md, .EN.md, README).

## Trả lời Q03–Q08 theo tài liệu hiện có (20/12/2026)
- User gửi bảng câu hỏi Q03–Q08 (BBA-114 Started Rating; BBA-115 đổi thang khi đang chấm, Show to parents hồi tố; BBA-117 đổi ngày học kỳ sau Released, xóa lịch có kỳ Released, Monthly khi chưa có Term). Claude trả lời theo câu chữ tài liệu, ghi rõ chỗ chưa quy định; đối chiếu lại với bản mới nhất trên Drive (114 V0.4, 115, 117): khớp.
- BBA-115 trên Drive có chỉnh sửa của BA (17/12): bỏ "(quản lý ở Administration › Organisation)" ở ngoài phạm vi (VI), bỏ câu "Brand và Centre lấy từ dữ liệu có sẵn trên SMS" ở BR-004 (VI, EN). Đã đồng bộ md trên git.

## 22/12/2026 — BBA-149: lưu tên tài khoản user đang đăng nhập

- Yêu cầu từ sếp: thay "tên nhân viên" bằng thông tin user đang đăng nhập thực hiện check-in/out, vì Attendance App có thể chỉ dùng một tài khoản chung. Chỉ sửa phần US của BBA-149.
- Đã sửa (VI highlight, EN không highlight): BR-002, DATA-001, AC-005. Theo yêu cầu BA, ghi rõ "tên tài khoản user đang đăng nhập".
- Chưa sửa: bản gộp Gate (BBA-149/150/151) còn nội dung cũ ở BR-002, DATA-001, AC-005.
- Đã kiểm (không sửa): BBA-148 hiện chỉ gửi thông báo khi tạo mới, sửa không gửi (ngược yêu cầu sếp); chưa tìm thấy mẫu thông báo BBA-78. "Ghi chú từ nhà" nằm ở HISUINTERN-570 (Teacher App, khối "From the family").
- Drive: thay bản VI và EN BBA-149 (xoá bản cũ, up bản mới cùng tên, cùng thư mục).
- Đính chính: BA cần sửa bản gộp Gate, không phải bản đơn. Đã sửa bản gộp Gate (BR-002, DATA-001, AC-005, nội dung giống bản đơn) và thay bản VI, EN trên Drive. Bản đơn BBA-149 giữ bản đã sửa nên hai bản khớp nhau.
- Bổ sung log trong bảng lịch sử phiên bản (dòng 0.1.1, 22/12/2026) cho bản gộp Gate và bản đơn BBA-149, cả VI và EN.
- Bản gộp Gate trên Drive có chỉnh sửa của BA sau lần up trước (thêm link Figma ở UI Reference; bản EN đổi danh sách bước sang numbering tự động). Đã thêm log trên chính bản của BA để giữ nguyên các chỉnh sửa. Link Figma là link nội bộ nên không đưa vào git.

## 22/12/2026 — BBA-148 thông báo, ghi chú từ nhà (BBA-146, BBA-148)

- BA chốt vị trí "Ghi chú từ nhà": Parents App › Routines › ngày hôm nay, nút "Add a note for today" ở cuối danh sách, viết xong hiện trong danh sách ngày đó (BBA-146). Teacher App › Routines › chọn trẻ, ô "From the family" kèm "Written by [tên người viết]" (BBA-148).
- BBA-148: gửi push notification cho phụ huynh cả khi tạo mới và khi sửa routine; mẫu thông báo đặt ở FR-006 (Title: Daily Log Update; Content: [Child's Name]'s daily log has been updated. Take a look at your child's day at school!). Sửa FR-006, BR-011, AC-016, AC-023 (đảo: sửa thì có thông báo), phạm vi, System, flow US-002/US-003. Thêm FR-011, AC-025 và UI component ô "From the family".
- BBA-146: thêm US-002 "Viết ghi chú cho ngày hôm nay" (FR-003–004, BR-008–010, DATA-002, AC-020–023), cập nhật mục đích, phạm vi, tác nhân, bảng tính năng, thuật ngữ.
- Log 0.1.1 trong bảng lịch sử phiên bản cả 2 tài liệu (VI, EN).
- Chưa rõ, chưa đưa vào: phụ huynh sửa/xoá ghi chú, số ghi chú mỗi ngày, giới hạn ký tự, ghi chú trống; xoá routine có gửi thông báo không.
- Drive: thay bản VI, EN của BBA-146 và BBA-148.
