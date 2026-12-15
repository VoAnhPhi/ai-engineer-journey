# Roles and Responsibilities

- Roadmap: Introduction > Roles and Responsibilities
- Lộ trình: Tuần 0
- Trạng thái: đã ghi note

## Nội dung gốc

> AI Engineers are responsible for designing, developing, and deploying AI systems
> that solve real-world problems. Their roles include building machine learning
> models, implementing data processing pipelines, and integrating AI solutions into
> existing software or platforms. They work on tasks like data collection, cleaning,
> and labeling, as well as model training, testing, and optimization to ensure high
> performance and accuracy. AI Engineers also focus on scaling models for production
> use, monitoring their performance, and troubleshooting issues. Additionally, they
> collaborate with data scientists, software developers, and other stakeholders to
> align AI projects with business goals, ensuring that solutions are reliable,
> efficient, and ethically sound.

## Tài liệu đọc thêm

- [AI Engineer Job Description - Workable](https://resources.workable.com/ai-engineer-job-description)
- [How To Become an AI Engineer - Indeed](https://www.indeed.com/career-advice/finding-a-job/ai-engineer)

Nguồn tổng hợp thêm:

- [The Rise of the AI Engineer - Latent Space](https://www.latent.space/p/ai-engineer) (30/06/2023)
- [MLOps: Continuous delivery and automation pipelines in machine learning - Google Cloud](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

---

## 1. Đoạn gốc mô tả năm nhóm trách nhiệm

Node trước trả lời AI Engineer **là ai**; node này trả lời họ **chịu trách nhiệm những việc gì**. Đoạn gốc liệt kê khá nhiều động từ, nhưng có thể gom thành năm nhóm, sắp theo thứ tự một dự án thường đi qua:

- **Hiểu bài toán:** Cụm "solve real-world problems" và "align AI projects with business goals" cho thấy điểm xuất phát là một nhu cầu có thật, không phải một mô hình. Trước khi xây dựng, cần biết hệ thống phục vụ ai, giải quyết vấn đề gì và thế nào được xem là thành công. Ví dụ, một phòng kế toán muốn giảm thời gian nhập hóa đơn; "thành công" có thể là trích đúng ít nhất 95% số tiền trên hóa đơn.
- **Dữ liệu:** Gồm thu thập (collection), làm sạch (cleaning), gán nhãn (labeling) và xây đường ống xử lý dữ liệu (data processing pipeline). Gán nhãn nghĩa là ghi đáp án đúng cho từng mẫu, chẳng hạn ghi số tiền thật của từng hóa đơn. Đường ống là chuỗi bước chạy tự động, ví dụ đọc file PDF, lấy văn bản, chuẩn hóa rồi lưu vào cơ sở dữ liệu.
- **Mô hình:** Gồm xây dựng (building), huấn luyện (training), kiểm thử (testing) và tối ưu (optimization) để đạt độ chính xác và hiệu năng cần thiết. Tùy dự án, phần này có thể là tự huấn luyện mô hình, hoặc chọn một mô hình có sẵn rồi điều chỉnh cách sử dụng nó.
- **Đưa vào vận hành:** Gồm tích hợp vào phần mềm đang có (integrating), mở rộng để phục vụ nhiều người dùng (scaling), theo dõi sau khi chạy thật (monitoring) và xử lý sự cố (troubleshooting). Đây là phần biến một thử nghiệm thành sản phẩm.
- **Phối hợp và trách nhiệm:** AI Engineer làm việc cùng data scientist, lập trình viên và các bên liên quan (stakeholder), tức những người bị ảnh hưởng hoặc có quyền quyết định trong dự án. Kết quả phải đáng tin cậy (reliable), dùng tài nguyên hợp lý (efficient) và có đạo đức (ethically sound), ví dụ không làm lộ dữ liệu cá nhân và không đối xử thiên lệch với một nhóm người dùng.

Năm nhóm này không tách rời. Một lỗi ở phần dữ liệu sẽ hiện ra thành mô hình kém chính xác; một quyết định về đạo đức, như không gửi dữ liệu khách hàng ra ngoài, có thể quyết định luôn việc được dùng mô hình nào.

## 2. Phần mô hình chỉ là một phần nhỏ của hệ thống

Khi nghe "AI Engineer", nhiều người hình dung công việc chủ yếu xoay quanh mô hình. Tài liệu MLOps của Google Cloud đưa ra một quan sát ngược lại: huấn luyện được một mô hình cho kết quả tốt trên dữ liệu thử nghiệm không phải phần khó nhất. Phần khó là xây dựng và vận hành cả hệ thống xung quanh nó. Trong sơ đồ của tài liệu này, mã nguồn ML chỉ là một ô nhỏ, bao quanh bởi nhiều thành phần lớn hơn: cấu hình, thu thập và kiểm tra dữ liệu, trích xuất đặc trưng, quản lý tài nguyên, hạ tầng phục vụ (serving) và giám sát.

Google Cloud cũng mô tả một quy trình ML gồm các bước: lấy dữ liệu, phân tích dữ liệu, chuẩn bị dữ liệu, huấn luyện, đánh giá, kiểm định, đưa mô hình vào phục vụ và giám sát. Đặt cạnh đoạn gốc của roadmap, có thể thấy gần như mỗi bước đều tương ứng với một trách nhiệm đã liệt kê. Đó là lý do danh sách trách nhiệm của AI Engineer dài hơn nhiều so với "làm mô hình".

## 3. Các trách nhiệm diễn ra như thế nào trong một dự án

Một dự án AI thường đi theo vòng lặp:

**Hiểu bài toán → chuẩn bị dữ liệu → xây dựng giải pháp → đánh giá → tích hợp và triển khai → theo dõi → cải thiện**

Ví dụ, một công ty muốn tự động lấy số tiền, ngày và tên người bán từ hóa đơn PDF:

1. **Hiểu bài toán:** Làm việc với phòng kế toán để chốt những trường cần lấy, số hóa đơn mỗi tháng và mức sai sót chấp nhận được. Nếu thiếu bước này, nhóm phát triển không có căn cứ để nói hệ thống đã "đủ tốt" hay chưa.
2. **Chuẩn bị dữ liệu:** Lấy một bộ hóa đơn thật, che các thông tin nhạy cảm, rồi ghi đáp án đúng cho từng hóa đơn. Bộ dữ liệu này vừa dùng để thử nghiệm, vừa là thước đo cho các bước sau.
3. **Xây dựng giải pháp:** Chọn cách tiếp cận. Có thể huấn luyện một mô hình nhận dạng riêng, hoặc dùng một mô hình ngôn ngữ có sẵn và yêu cầu nó trả kết quả theo định dạng cố định như JSON.
4. **Đánh giá:** Chạy giải pháp trên bộ dữ liệu đã gán nhãn, đếm tỷ lệ trường trích đúng, điều chỉnh rồi đo lại cho tới khi đạt mức đã thống nhất.
5. **Tích hợp và triển khai:** Gắn chức năng vào phần mềm kế toán đang dùng. Hệ thống cần xử lý được các tình huống như dịch vụ bên ngoài bị lỗi, phản hồi chậm hoặc vượt giới hạn số lần gọi.
6. **Theo dõi và cải thiện:** Ghi lại các hóa đơn bị trích sai, thời gian xử lý và chi phí. Khi có mẫu hóa đơn mới khiến độ chính xác giảm, dự án quay lại bước chuẩn bị dữ liệu.

Vòng lặp này cho thấy trách nhiệm của AI Engineer không kết thúc khi sản phẩm được phát hành. Theo dõi và xử lý sự cố (monitoring, troubleshooting) là phần việc diễn ra liên tục.

## 4. Cùng một trách nhiệm, khác nhau theo loại dự án

Năm nhóm trách nhiệm có mặt trong hầu hết dự án AI, nhưng nội dung cụ thể thay đổi theo cách dự án sử dụng mô hình. Bảng dưới so sánh hai kiểu dự án thường gặp; đây là xu hướng chung, không phải quy tắc cố định:

| Nhóm trách nhiệm | Dự án ML truyền thống (phát hiện giao dịch gian lận) | Ứng dụng dùng mô hình nền tảng có sẵn (trích xuất hóa đơn) |
| --- | --- | --- |
| **Hiểu bài toán** | Bỏ sót bao nhiêu giao dịch gian lận thì chấp nhận được? | Trích sai bao nhiêu hóa đơn thì chấp nhận được? |
| **Dữ liệu** | Lượng lớn giao dịch có nhãn để huấn luyện | Bộ mẫu nhỏ có đáp án để đánh giá |
| **Mô hình** | Tự huấn luyện, chọn đặc trưng, điều chỉnh tham số | Chọn mô hình, viết prompt, ràng buộc định dạng đầu ra |
| **Vận hành** | Phục vụ dự đoán nhanh, phát hiện khi dữ liệu thực tế thay đổi | Xử lý lỗi và giới hạn của API, theo dõi chi phí theo token |
| **Trách nhiệm** | Không chặn nhầm giao dịch của một nhóm khách hàng | Không gửi dữ liệu nhạy cảm ra dịch vụ bên ngoài khi chưa được phép |

Bài "The Rise of the AI Engineer" của Latent Space (2023) giải thích vì sao cột bên phải ngày càng phổ biến. Theo bài viết, khi các mô hình nền tảng (foundation model) đã có sẵn qua API hoặc dưới dạng mã nguồn mở, nhiều sản phẩm AI có thể được xây mà không cần huấn luyện mô hình nào. Cách làm truyền thống là thu thập dữ liệu và huấn luyện mô hình trước rồi mới ra sản phẩm. Với mô hình nền tảng, nhóm phát triển có thể dựng thử sản phẩm bằng prompt trước, rồi thu thập dữ liệu sau. Bài viết cũng cho rằng việc huấn luyện mô hình nền tảng thuộc về ML Engineer và nhà nghiên cứu, còn AI Engineer nên chịu trách nhiệm phần dữ liệu và bộ đánh giá (eval) riêng của sản phẩm mình làm.

Vì vậy, khi đoạn gốc nói "model training", nên hiểu rộng là "làm cho phần mô hình đạt yêu cầu". Với nhiều AI Engineer hiện nay, việc đó gồm chọn mô hình, thiết kế prompt và đánh giá kết quả nhiều hơn là huấn luyện.

## 5. AI Engineer phối hợp với những ai

Đoạn gốc chỉ nêu chung là "collaborate with data scientists, software developers, and other stakeholders". Phần hỏi đáp của Workable mô tả cụ thể hơn: AI Engineer thường làm việc trong nhóm nhiều vai trò, và mỗi mối quan hệ phục vụ một mục đích khác nhau.

- **Data Scientist:** Cùng tìm hiểu dữ liệu cần có và điều chỉnh thuật toán.
- **Lập trình viên (Software Developer):** Cùng tích hợp AI vào ứng dụng, thống nhất API, xử lý lỗi và hiệu năng.
- **Quản lý dự án và quản lý sản phẩm (Project Manager, Product Manager):** Thống nhất phạm vi, thời hạn và tiêu chí phát hành.
- **Phân tích nghiệp vụ và các bộ phận kinh doanh (Business Analyst, business units):** Bảo đảm hướng đi của dự án khớp với mục tiêu của tổ chức.

Indeed bổ sung một ranh giới với vai trò Data Engineer. Theo bài viết, công ty hiếm khi yêu cầu AI Engineer tự viết hệ thống chia sẻ dữ liệu ở quy mô lớn. AI Engineer thường lấy dữ liệu từ nhiều nguồn có sẵn, xây và kiểm thử mô hình, rồi dùng API hoặc mã nhúng để đưa AI vào ứng dụng.

Do phải làm việc với cả người kỹ thuật lẫn người không chuyên, AI Engineer cần giải thích được bằng ngôn ngữ dễ hiểu: hệ thống làm được gì, sai ở đâu, tốn bao nhiêu và rủi ro là gì.

## 6. Các nguồn mô tả trách nhiệm khác nhau thế nào

Bốn nguồn trong bài nói về cùng một vai trò nhưng nhấn mạnh những điểm khác nhau:

| Nguồn | Trọng tâm | Điểm cần lưu ý |
| --- | --- | --- |
| **roadmap.sh** | Toàn bộ vòng đời: dữ liệu, mô hình, vận hành, phối hợp | Cân bằng giữa các nhóm trách nhiệm |
| **Workable** (mẫu tin tuyển dụng, 04/2024) | Thiết kế mô hình và thuật toán từ đầu, tích hợp vào hệ thống doanh nghiệp, quản lý luồng dữ liệu và hạ tầng | Yêu cầu TensorFlow, PyTorch; có thêm trách nhiệm theo dõi xu hướng AI và đề xuất cải tiến |
| **Indeed** (bài hướng nghiệp, 06/2026) | Lấy dữ liệu, xây và kiểm thử mô hình, đưa AI vào ứng dụng qua API | Phân biệt với Data Engineer |
| **Latent Space** (bài bình luận, 06/2023) | Xây sản phẩm trên mô hình nền tảng, đánh giá, đưa vào sản phẩm | Cho rằng AI Engineer có thể không cần huấn luyện mô hình |

Workable và Indeed viết theo cách hiểu gần với ML Engineer, nên đặt việc huấn luyện mô hình ở vị trí trung tâm. Latent Space đại diện cho cách hiểu mới, xoay quanh mô hình nền tảng. Roadmap.sh nằm giữa hai cách hiểu. Khi đọc một tin tuyển dụng cụ thể, phần mô tả nhiệm vụ cho biết vị trí đó nghiêng về phía nào rõ hơn chức danh.

## 7. Một số cách hiểu dễ gây nhầm

- **Trách nhiệm chính không chỉ là phần "AI".** Như tài liệu của Google Cloud chỉ ra, mã nguồn mô hình chỉ là một phần nhỏ. Phần lớn công việc nằm ở dữ liệu, tích hợp, đánh giá và vận hành.
- **"Model training" không có nghĩa mọi AI Engineer đều huấn luyện mô hình.** Với ứng dụng dùng mô hình nền tảng, trách nhiệm này thường chuyển thành chọn mô hình, thiết kế prompt và đánh giá.
- **Triển khai xong chưa phải là hết việc.** Dữ liệu thực tế, cách người dùng sử dụng và cả phiên bản mô hình của nhà cung cấp đều thay đổi, nên theo dõi và xử lý sự cố là trách nhiệm liên tục.
- **Đạo đức không phải việc riêng của bộ phận pháp lý.** Dữ liệu nào được gửi đi, ai được xem kết quả, câu trả lời sai gây hại đến đâu đều phụ thuộc vào cách hệ thống được thiết kế và viết.
- **Tin tuyển dụng mẫu không đại diện cho mọi vị trí.** Workable và Indeed là mô tả chung cho nhiều ngành. Trách nhiệm thực tế của từng vị trí cần đọc trong từng tin cụ thể.

**Tóm lại:** Trách nhiệm của AI Engineer trải dài toàn bộ vòng đời của một hệ thống AI: hiểu đúng bài toán, chuẩn bị dữ liệu, làm cho phần mô hình đạt yêu cầu, đưa vào sản phẩm thật, rồi theo dõi và cải thiện. Song song với đó là phối hợp với nhiều bên để hệ thống đáng tin cậy, tiết kiệm và có đạo đức. Phần mô hình là trung tâm về mặt kỹ thuật, nhưng phần lớn công việc và giá trị nằm ở việc biến mô hình thành một hệ thống người dùng có thể tin dùng.
