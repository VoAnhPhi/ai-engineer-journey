# Ghi chú theo node roadmap.sh

Mỗi node trên [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer) là một file
Markdown. Mỗi section của roadmap là một thư mục. Số thứ tự theo đúng vị trí node
trên roadmap, từ trên xuống. Copy từng file sang Notion thành một trang.

## Cấu trúc một file

Phần cố định ở đầu file:

1. **Đầu file**: node thuộc section nào, học ở tuần nào trong lộ trình, trạng thái.
2. **Nội dung gốc**: đoạn tiếng Anh nguyên văn của node.
3. **Tài liệu đọc thêm**: các link mà node đưa ra.

File mới tạo chỉ có 3 phần này, trạng thái "chưa ghi note". Phần bài viết bên
dưới được thêm khi học node đó.

## Cách ghi một bài

Phi tự viết bài học của từng node rồi gửi cho Claude. Claude đưa bài vào file của
node đó:

1. Giữ nguyên cách viết và bố cục của Phi, đặt dưới phần cố định ở đầu file.
2. Đối chiếu các con số, ví dụ và trích dẫn với nguồn của node. Chỉ sửa lỗi sai rõ
   ràng hoặc ghi nhầm nguồn, và báo lại từng chỗ đã sửa.
3. Sửa định dạng: dấu gạch dài thành `-`, ký hiệu LaTeX như `$\rightarrow$` thành
   `→`, không dùng HTML. Đánh dấu node trong mục lục.

Bài mẫu: [What is an AI Engineer?](01-introduction/01-what-is-an-ai-engineer.md).

## Mục lục

Trạng thái: [x] đã ghi note, [ ] chưa ghi note.

### 01 - Introduction (Tuần 0)

- [x] [01 - What is an AI Engineer?](01-introduction/01-what-is-an-ai-engineer.md)
- [x] [02 - Roles and Responsibilities](01-introduction/02-roles-and-responsibilities.md)
- [x] [03 - Impact on Product Development](01-introduction/03-impact-on-product-development.md)
- [ ] [04 - AI Engineer vs ML Engineer](01-introduction/04-ai-engineer-vs-ml-engineer.md)

### 02 - Common Terminology

- [ ] [01 - AI vs AGI](02-common-terminology/01-ai-vs-agi.md) (Tuần 0)
- [ ] 02 - Large Language Model (LLM)
- [ ] 03 - Embeddings
- [ ] 04 - Training
- [ ] 05 - Inference
- [ ] 06 - Vector DBs
- [ ] 07 - AI Agents
- [ ] 08 - RAGs
- [ ] 09 - Context Window
- [ ] 10 - Fine-tuning
- [ ] 11 - Prompt Engineering
- [ ] 12 - Context Engineering
- [ ] 13 - Harness Engineering
- [ ] 14 - Inference Engineering

Các node chưa có link sẽ được tạo file khi lộ trình tới tuần học node đó.

Thứ tự node lấy từ roadmap.sh ngày 11/12/2026. Roadmap.sh thỉnh thoảng đổi bố cục,
nên thứ tự có thể lệch nhẹ so với trang hiện tại.
