---
name: cv-log
description: Ghi lại thành tích từ việc user đã làm (tài liệu, sơ đồ, công cụ, review) vào sổ thành tích trên branch harness, chấm điểm và chọn ra những dòng hay nhất để đưa vào CV (VI + EN). Tự chạy khi xong một việc đáng kể; chạy khi user nói "ghi vào CV", "cập nhật CV", "tao đã làm được gì", "tổng hợp thành tích".
---

# cv-log: sổ thành tích để cập nhật CV

Mục tiêu: user không phải nhớ lại mình đã làm gì. Mỗi việc đáng kể được ghi ngay khi xong, kèm con số và một dòng CV viết sẵn. Khi cần CV, chỉ cần mở `career/CV.md`.

Trả lời bằng tiếng Việt, xưng hô theo cách user dùng, viết ngắn.

## Nơi lưu

Dữ liệu nằm trên branch `harness`, gắn ở `.harness/career/`. Branch này dùng chung cho mọi branch tài liệu và mọi phiên, và hook tự đẩy nó lên.

| File | Nội dung |
|---|---|
| `achievements.jsonl` | nguồn: một dòng JSON một thành tích (chỉ sửa qua `tools/career.py`) |
| `ACHIEVEMENTS.md` | sổ đầy đủ theo tháng (sinh tự động) |
| `CV.md` | dòng CV hay nhất, VI + EN, kỹ năng hay dùng (sinh tự động) |

Lệnh (`C` = `python tools/career.py`; Windows dùng `python`, cloud dùng `python3`):

```
C add --date YYYY-MM[-DD] --theme <nhóm> --score 1-5 --title "…" --what "…" \
      --metrics "…" --skills "a,b" --project bba --task "BBA-53,BBA-524" \
      --evidence "projects/bba/…" --vi "dòng CV tiếng Việt" --en "CV line in English"
C list [--theme X] [--min-score 4]
C harvest [--since YYYY-MM-DD]     # liệt kê việc đã làm mà chưa ghi → .tmp/career-harvest.md
C render                            # sinh lại ACHIEVEMENTS.md + CV.md
```

`add` trùng `id` (mặc định: tháng + slug tiêu đề) thì ghi đè, không nhân đôi. `add` và `render` tự commit + push branch `harness`; thêm `--no-push` khi ghi nhiều mục liền, rồi chạy `render` một lần ở cuối.

## Khi nào ghi (tự động, không hỏi user)

Ghi **một** mục ngay sau khi một việc sau xong và đã được push / đẩy Drive / merge:

- Tài liệu chính hoàn thành một phiên bản: FRS/FSD/SRS/URD, bộ test case, backlog. Gộp các ticket làm cùng đợt thành một mục, ví dụ "5 FRS Sprint 6".
- Sơ đồ / mô hình: BPMN, activity, swimlane, ERD, wireframe bộ màn.
- Công cụ / skill / script mới làm việc BA nhanh hơn.
- Review có kết quả đo được: số lỗi tìm ra, mức độ, đã sửa bao nhiêu.
- Làm rõ nghiệp vụ lớn: chốt Q&A nhiều câu, gỡ mâu thuẫn giữa nguồn, đề xuất được khách / sếp nhận.

Không ghi: sửa chính tả, đồng bộ lại bản Drive, đổi tên file, việc dở chưa xong. Sửa tiếp một việc đã ghi thì cập nhật mục cũ (cùng `--id`), không thêm mục mới.

Báo user đúng một dòng ở cuối câu trả lời: `CV: đã ghi "<tiêu đề>" (★★★★)`.

## Cách viết một mục

1. **Lấy con số từ nguồn, không ước lượng.** Ví dụ số US/FR/BR/AC trong HANDOFF hoặc kết quả `check_fsd`, số sơ đồ, số màn, số lỗi review, số câu Q&A, số commit. Không có số thì bỏ trống `--metrics`, không bịa.
2. **Chọn `--theme`**:
   - `tai-lieu`: đặc tả yêu cầu;
   - `mo-hinh-hoa`: sơ đồ, quy trình;
   - `tu-dong-hoa`: công cụ, skill;
   - `chat-luong`: review, QA tài liệu;
   - `phan-tich`: làm rõ nghiệp vụ, Q&A;
   - `phoi-hop`: quy trình làm việc nhóm, bàn giao.
3. **Chấm `--score`** theo độ đáng đưa lên CV:
   - **5:** khác biệt rõ (tự làm công cụ / phương pháp mới, quy mô lớn, có tác động đo được);
   - **4:** khối lượng lớn hoặc phức tạp, có con số;
   - **3:** việc chuẩn của BA làm tốt;
   - **1–2:** việc nhỏ (vẫn ghi để `harvest` không hỏi lại).
4. **Viết dòng CV** (`--vi`, `--en`). Một câu, tối đa khoảng 30 từ, theo công thức *động từ mạnh + làm gì + quy mô / con số + kết quả*:
   - EN bắt đầu bằng động từ quá khứ: Designed, Built, Authored, Modelled, Automated, Led, Reduced.
   - Không "responsible for", không "helped".
   - VI cùng ý, văn phong CV, không xưng "tôi".
   - Kỹ năng dùng tên chuẩn ngành: BPMN 2.0, UML Activity, Camunda, Use Case, User Story, Acceptance Criteria, Python, Git, Claude Code.
5. **Bằng chứng** (`--evidence`) là đường dẫn trong repo hoặc mã task (BBA-xx). Không dán link.

## Bảo mật: repo đang Public

- Không ghi: tên thật, email, số điện thoại, lương, token / key, link Google Docs / Drive. `career.py` chặn các mẫu này và báo lỗi.
- Dòng CV **ẩn tên khách hàng**. Mô tả theo ngành và quy mô, ví dụ "hệ thống quản lý trường mầm non đa quốc gia (SG/MY, ~150 cơ sở)" thay cho tên thương hiệu. Tên dự án nội bộ (`--project bba`) và mã task chỉ để truy vết.
- Không chép nội dung tài liệu của khách vào sổ, chỉ tóm tắt việc user đã làm.

## Khi user hỏi về CV

- "Tao đã làm được gì?" / "tổng hợp thành tích":
  1. Chạy `C harvest`.
  2. Đọc `.tmp/career-harvest.md`.
  3. Ghi bù các mục còn thiếu (dấu ★) bằng `add --no-push`.
  4. Chạy `C render`.
  5. Tóm tắt cho user: số mục mới, 3–5 dòng CV hay nhất.
- "Cập nhật CV" / "xuất CV":
  1. Chạy `C render`.
  2. Đưa nội dung `career/CV.md`, gồm VI, EN và kỹ năng.
  3. User đưa CV hiện tại thì so với CV.md và đề xuất dòng thay / thêm. Không tự thêm thông tin cá nhân.
  4. Cần file Word thì xuất vào `projects/<du-an>/.output/` hoặc scratchpad, không commit.
- User chỉnh điểm hoặc câu chữ một mục: `C add` với đúng `--id` cũ.

## Liên kết

- `doc-review-harness`: HANDOFF.md của từng task có sẵn con số; `harvest` đọc từ đó.
- Hook SessionEnd / PreCompact của harness đẩy luôn `career/`, nên mục ghi với `--no-push` cũng không mất.
