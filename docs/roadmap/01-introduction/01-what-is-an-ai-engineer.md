# What is an AI Engineer?

- Roadmap: Introduction > What is an AI Engineer?
- Lộ trình: Tuần 0
- Trạng thái: đã ghi note

## Nội dung gốc

> AI engineers are professionals who specialize in designing, developing, and
> implementing artificial intelligence (AI) systems. Their work is essential in
> various industries, as they create applications that enable machines to perform
> tasks that typically require human intelligence, such as problem-solving,
> learning, and decision-making.

## Tài liệu đọc thêm

- [How to Become an AI Engineer: Duties, Skills, and Salary - Simplilearn](https://www.simplilearn.com/tutorials/artificial-intelligence-tutorial/how-to-become-an-ai-engineer)
- [AI Engineers: What they do and how to become one - TechTarget](https://www.techtarget.com/whatis/feature/How-to-become-an-artificial-intelligence-engineer)
- [I Transitioned from Data Science to AI Engineering - Towards Data Science](https://towardsdatascience.com/i-transitioned-from-data-science-to-ai-engineering-heres-everything-you-need-to-know/)

## 1. Hiểu từng phần trong định nghĩa

Định nghĩa trên roadmap nói AI Engineer **"design, develop, and implement AI systems"**. Ba động từ này mô tả ba phần của công việc:

- **Design (thiết kế):** Xác định vấn đề cần giải quyết, người dùng là ai, dữ liệu nào cần có và hệ thống sẽ được đánh giá bằng tiêu chí nào.
- **Develop (phát triển):** Viết phần mềm và xây dựng giải pháp AI. Tùy bài toán, kỹ sư có thể huấn luyện mô hình, điều chỉnh mô hình có sẵn, hoặc gọi một mô hình qua API.
- **Implement (đưa vào sử dụng):** Kết nối AI với ứng dụng và quy trình làm việc, triển khai cho người dùng, rồi theo dõi để phát hiện và xử lý vấn đề.

Cụm **"tasks that typically require human intelligence"** nói đến những tác vụ như hiểu ngôn ngữ, nhận diện hình ảnh, dự đoán hoặc hỗ trợ ra quyết định. Thông thường, hệ thống được thiết kế để làm một số tác vụ cụ thể; điều đó không có nghĩa máy suy nghĩ như con người hay tự xử lý được mọi tình huống.

## 2. "AI" bao gồm nhiều loại giải pháp

AI không chỉ là chatbot hay ChatGPT. Tùy bài toán, một AI Engineer có thể làm với:

- **Machine Learning (ML):** Mô hình học từ dữ liệu để phân loại, dự đoán hoặc gợi ý, chẳng hạn dự đoán khả năng một giao dịch là gian lận.
- **Deep Learning:** Một nhóm phương pháp ML dùng mạng nơ-ron, thường gặp trong nhận diện hình ảnh, giọng nói và ngôn ngữ.
- **Generative AI:** Mô hình tạo nội dung mới như văn bản, hình ảnh hoặc mã nguồn.
- **Hệ thống kết hợp:** Ví dụ, ứng dụng dùng luật nghiệp vụ, tìm kiếm dữ liệu và mô hình ngôn ngữ cùng lúc.

Vì thế, một AI Engineer không nhất thiết phải tự xây dựng mô hình lớn từ đầu. Có thể họ dùng mô hình đã có, rồi tập trung vào việc kết nối nó với dữ liệu, phần mềm và nhu cầu của người dùng.

## 3. Công việc diễn ra như thế nào?

Có thể hình dung một dự án AI theo chuỗi sau:

**Nhu cầu → dữ liệu → chọn mô hình → xây dựng ứng dụng → đánh giá → triển khai → theo dõi và cải thiện**

Ví dụ, một công ty muốn nhân viên có thể hỏi đáp về quy định nội bộ:

1. **Xác định mục tiêu:** Nhân viên cần tìm đúng quy định nhanh hơn. Chỉ làm chatbot biết trả lời là chưa đủ; cần xác định thế nào là câu trả lời đúng và có ích.
2. **Chuẩn bị nguồn thông tin:** Thu thập tài liệu được phép sử dụng, làm sạch và tổ chức chúng, đồng thời kiểm soát quyền truy cập.
3. **Chọn cách tiếp cận:** Có thể kết hợp tìm kiếm tài liệu với mô hình ngôn ngữ. Một kỹ thuật thường dùng là **RAG**: hệ thống tìm các đoạn tài liệu liên quan rồi đưa chúng làm ngữ cảnh cho mô hình trả lời.
4. **Xây dựng ứng dụng:** Tạo giao diện và API, kết nối hệ thống tìm kiếm với mô hình, xử lý lỗi và phân quyền người dùng.
5. **Đánh giá chất lượng:** Kiểm tra hệ thống có tìm đúng tài liệu, trả lời có căn cứ, và xử lý được câu hỏi không có đáp án hay không.
6. **Triển khai và vận hành:** Theo dõi lỗi, thời gian phản hồi, chi phí và các câu trả lời sai để cải thiện hệ thống.

Một công việc AI chỉ chạy tốt trong bản demo chưa chắc đã sẵn sàng sử dụng rộng rãi. Trong hệ thống thực tế còn có kiểm thử, quản lý dữ liệu và phiên bản mô hình, hạ tầng phục vụ, bảo mật và giám sát. Google Cloud mô tả các phần này trong thực hành MLOps, tức cách xây dựng, triển khai và vận hành hệ thống ML một cách có quy trình.

## 4. AI Engineer khác các vai trò liên quan thế nào?

Các chức danh có phần giao nhau, nên bảng dưới đây mô tả **trọng tâm thường gặp**, không phải ranh giới cứng:

| Vai trò | Trọng tâm thường gặp |
| --- | --- |
| **Data Scientist** | Phân tích dữ liệu, thử nghiệm mô hình và rút ra kết quả phục vụ dự đoán hoặc quyết định. |
| **AI Engineer** | Xây dựng ứng dụng hoặc hệ thống tích hợp AI, từ kết nối dữ liệu và mô hình đến triển khai sử dụng. |
| **ML Engineer** | Tập trung nhiều vào huấn luyện, phục vụ, tối ưu và vận hành mô hình ML; công việc thường giao với AI Engineer. |
| **Data Engineer** | Xây dựng và duy trì các đường ống, kho lưu trữ và hệ thống đưa dữ liệu đến nơi cần dùng. |
| **AI Researcher** | Nghiên cứu phương pháp hoặc mô hình mới, thường tập trung nhiều hơn vào thử nghiệm và đóng góp kỹ thuật. |

TechTarget cũng lưu ý rằng có công ty xem AI Engineer gần với ML Engineer hoặc MLOps Engineer; nơi khác lại tập trung vào ứng dụng dùng mô hình nền tảng. Vì vậy, khi đọc tin tuyển dụng, phần mô tả nhiệm vụ thường hữu ích hơn chỉ riêng chức danh.

## 5. Một AI Engineer cần những nhóm năng lực nào?

Có thể gom thành bốn nhóm:

1. **Lập trình và kỹ thuật phần mềm:** Python thường được dùng nhiều; ngoài ra còn có Git, cơ sở dữ liệu, API, kiểm thử và cách tổ chức phần mềm.
2. **Dữ liệu và nền tảng AI:** Biết dữ liệu được xử lý ra sao, mô hình học và dự đoán thế nào, và cách đánh giá kết quả.
3. **Đưa hệ thống vào vận hành:** Hiểu cách triển khai ứng dụng, theo dõi lỗi, quản lý hiệu năng, chi phí và bảo mật.
4. **Hiểu bài toán và giao tiếp:** Làm rõ nhu cầu người dùng, phối hợp với các nhóm khác và giải thích được vì sao một giải pháp phù hợp.

Tỷ lệ giữa các nhóm này tùy vai trò. Chẳng hạn, người làm mô hình dự đoán có thể cần kiến thức ML sâu hơn; người xây ứng dụng dùng mô hình ngôn ngữ có thể tập trung nhiều vào tích hợp hệ thống, đánh giá câu trả lời và bảo đảm chất lượng vận hành. Một mô tả tuyển dụng Applied AI Engineer hiện nay cũng nhấn mạnh việc đưa hệ thống từ thử nghiệm vào sử dụng, đồng thời cân nhắc độ tin cậy, tốc độ, chi phí, an toàn và bảo mật.

## 6. Một số cách hiểu dễ gây nhầm

- **Prompting là một phần của công việc**, đặc biệt trong ứng dụng mô hình ngôn ngữ; ngoài ra còn cần xây dựng ứng dụng, kết nối dữ liệu, kiểm thử và vận hành.
- **Huấn luyện mô hình từ đầu không phải yêu cầu chung cho mọi vị trí.** Nhiều dự án dùng mô hình có sẵn hoặc điều chỉnh mô hình hiện hữu.
- **Bản demo và sản phẩm thực tế có yêu cầu khác nhau.** Khi có người dùng thật, hệ thống cần xử lý dữ liệu nhạy cảm, lỗi, tốc độ, chi phí và câu trả lời không đáng tin cậy.
- **Tên chức danh chưa thống nhất hoàn toàn.** Bài Towards Data Science trong phần tài liệu đọc thêm, theo phần giới thiệu của tạp chí, nhấn mạnh tư duy xây dựng sản phẩm, MLOps và việc chuyển từ xây mô hình sang triển khai, bảo trì hệ thống.

**Tóm lại:** AI Engineer là người kết hợp AI với kỹ thuật phần mềm để tạo ra một hệ thống có thể giải quyết một nhu cầu cụ thể trong thực tế. Giá trị công việc nằm ở cả việc chọn đúng cách dùng AI lẫn việc làm cho giải pháp đó hoạt động đáng tin cậy khi người dùng thật sử dụng.
