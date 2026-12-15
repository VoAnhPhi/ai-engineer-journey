# Impact on Product Development

- Roadmap: Introduction > Impact on Product Development
- Lộ trình: Tuần 0
- Trạng thái: đã ghi note

## Nội dung gốc

> AI engineering transforms product development by automating tasks, enhancing
> data-driven decision-making, and enabling the creation of smarter, more
> personalized products. It speeds up design cycles, optimizes processes, and allows
> for predictive maintenance, quality control, and efficient resource management. By
> integrating AI, companies can innovate faster, reduce costs, and improve user
> experiences, giving them a competitive edge in the market.

## Tài liệu đọc thêm

- [AI in Product Development: Netflix, BMW, and PepsiCo - Virtasant](https://www.virtasant.com/ai-today/ai-in-product-development-netflix-bmw) (Paul Estes, 05/02/2026)
- [AI Product Development: Why Are Founders So Fascinated By The Potential? - TechMagic](https://www.techmagic.co/blog/ai-product-development/) (cập nhật 31/05/2024)

Nguồn tổng hợp thêm:

- [The Impact of AI on Developer Productivity: Evidence from GitHub Copilot - arXiv](https://arxiv.org/abs/2302.06590) (Peng và cộng sự, 02/2023)
- [Rules of Machine Learning: Best Practices for ML Engineering - Google for Developers](https://developers.google.com/machine-learning/guides/rules-of-ml) (Martin Zinkevich)

---

## 1. Đoạn gốc nói gì

Hai node trước nói về con người: AI Engineer là ai và chịu trách nhiệm gì. Node này chuyển sang **kết quả**: khi AI được đưa vào, việc làm ra sản phẩm thay đổi như thế nào. Đoạn gốc liệt kê nhiều lợi ích, nhưng có thể chia thành ba tầng:

- **Thay đổi cách làm ra sản phẩm:** "automating tasks", "speeds up design cycles", "optimizes processes". AI đảm nhận một phần công việc lặp lại hoặc tốn thời gian trong quy trình, ví dụ sinh nhiều phương án thiết kế để chọn, hay kiểm tra lỗi sản phẩm trên dây chuyền.
- **Thay đổi bản thân sản phẩm:** "smarter, more personalized products". AI trở thành một tính năng mà người dùng trực tiếp trải nghiệm, ví dụ danh sách phim được gợi ý riêng cho từng người.
- **Thay đổi cách ra quyết định và vận hành:** "data-driven decision-making", "predictive maintenance", "quality control", "efficient resource management". Quyết định dựa trên dữ liệu thay vì cảm tính. Bảo trì dự đoán (predictive maintenance) nghĩa là dự báo khi nào máy móc sắp hỏng để sửa trước, thay vì đợi hỏng rồi mới sửa.

Câu cuối của đoạn gốc nêu kết quả kinh doanh mà ba tầng trên hướng tới: đổi mới nhanh hơn, giảm chi phí, trải nghiệm người dùng tốt hơn, và từ đó có lợi thế cạnh tranh (competitive edge). Đây là những kết quả có thể đạt được khi triển khai tốt, chứ không phải điều tự động xảy ra khi thêm AI vào sản phẩm.

## 2. Hai vai trò của AI trong một sản phẩm

Các ví dụ trong bài của Virtasant cho thấy AI tác động theo hai cách khác nhau. Tách hai cách này ra giúp đọc các ví dụ rõ ràng hơn.

**AI là công cụ để làm ra sản phẩm.** Người dùng cuối không nhìn thấy AI, nhưng quy trình phía sau nhanh hơn hoặc chính xác hơn.

- **BMW:** Hệ thống AIQX dùng camera và cảm biến để kiểm tra hình ảnh và âm thanh trên dây chuyền lắp ráp, phát hiện điểm bất thường và báo ngay cho công nhân. Theo bài viết, dẫn lại CNBC, một hệ thống AI chỉnh vị trí đinh tán ở nhà máy Spartanburg giúp tiết kiệm hơn 1 triệu USD mỗi năm.
- **PepsiCo:** Dùng AI để tinh chỉnh hình dạng và hương vị của Cheetos. Một tác tử AI (AI agent) được huấn luyện trên mô phỏng của máy đùn, rồi tự điều chỉnh các thông số như nhiệt độ và độ ẩm.
- **Lập trình phần mềm:** Công cụ hỗ trợ viết code như GitHub Copilot cũng thuộc nhóm này. Sản phẩm cuối không chứa AI, nhưng tốc độ làm ra sản phẩm thay đổi.

**AI là tính năng của sản phẩm.** Người dùng trực tiếp tương tác với phần do AI tạo ra.

- **Netflix:** Gợi ý phim dựa trên lịch sử xem, đánh giá và xu hướng. Theo Virtasant, Netflix còn cá nhân hóa cả ảnh bìa của từng phim: mỗi người dùng có thể thấy một ảnh khác nhau, và hệ thống liên tục thử để chọn ảnh hiệu quả nhất với từng người.
- Các ứng dụng như chatbot hỗ trợ khách hàng, tìm kiếm thông minh trong tài liệu, hay tự động trích xuất thông tin từ hóa đơn cũng thuộc nhóm này.

Hai vai trò có thể cùng tồn tại trong một công ty. Phân biệt chúng quan trọng vì cách đo hiệu quả khác nhau: với AI là công cụ, thường đo thời gian, chi phí hoặc tỷ lệ lỗi của quy trình; với AI là tính năng, thường đo hành vi của người dùng như mức độ sử dụng, tỷ lệ giữ chân hay mức độ hài lòng.

## 3. AI tác động ở từng giai đoạn phát triển sản phẩm

Bài của TechMagic chia tác động của AI theo các giai đoạn phát triển. Có thể hình dung quy trình như sau:

**Ý tưởng → thiết kế và prototype → kiểm thử → sản xuất hoặc phát hành → cá nhân hóa và marketing → thu phản hồi → cải tiến**

| Giai đoạn | AI có thể làm gì | Ví dụ |
| --- | --- | --- |
| **Ý tưởng** | Phân tích nhu cầu người dùng, đánh giá phản hồi, tìm xu hướng thị trường | Tổng hợp hàng nghìn đánh giá để tìm tính năng người dùng hay than phiền |
| **Thiết kế và prototype** | Sinh nhiều phương án, mô phỏng trước khi làm thật | Corbion dùng mô phỏng và phân tích dự đoán để chọn nguyên liệu nhanh hơn |
| **Kiểm thử** | Dự đoán lỗi, kiểm tra chất lượng tự động | BMW kiểm tra bằng hình ảnh và âm thanh trên dây chuyền |
| **Sản xuất hoặc phát hành** | Tối ưu thông số, bảo trì dự đoán, phân bổ tài nguyên | PepsiCo để AI điều chỉnh thông số máy đùn |
| **Cá nhân hóa và marketing** | Gợi ý, cá nhân hóa nội dung, rút ngắn chu kỳ chiến dịch | Netflix cá nhân hóa danh sách phim và ảnh bìa |
| **Thu phản hồi và cải tiến** | Phân tích dữ liệu sử dụng để quyết định cải tiến tiếp theo | PepsiCo điều chỉnh sản phẩm dựa trên phản hồi của khách hàng |

Bảng này cho thấy AI có mặt ở gần như mọi giai đoạn, nhưng điều đó không có nghĩa một sản phẩm cần dùng AI ở mọi giai đoạn. Mỗi giai đoạn chỉ nên dùng AI khi lợi ích lớn hơn chi phí xây dựng và vận hành nó.

## 4. Đọc các con số về tác động của AI như thế nào

Các bài viết về tác động của AI thường có nhiều con số ấn tượng. Một kỹ năng quan trọng là phân biệt con số có bằng chứng với con số chỉ được khẳng định.

**Hai link của node có độ tin cậy khác nhau.** Bài của Virtasant dẫn nguồn cho nhiều con số, như khoản tiết kiệm của BMW (CNBC) hay mức tăng thị phần của PepsiCo (Deccan Herald). Tuy vậy, một số khẳng định khác không có nguồn. Ví dụ, bài nói chu kỳ chiến dịch marketing của PepsiCo giảm từ 6-9 tháng xuống 3-4 tháng nhưng không ghi nguồn. Bài của TechMagic do một công ty cung cấp dịch vụ phát triển phần mềm viết, có mục đích quảng bá dịch vụ. Bài liệt kê lợi ích và rủi ro khá đầy đủ, nhưng không có ví dụ công ty cụ thể, và có những câu khẳng định quá mức như AI tự động hóa mọi bước phát triển.

**Một ví dụ về đo lường có kiểm soát.** Nghiên cứu của Peng và cộng sự (2023) về GitHub Copilot là một thí nghiệm có nhóm đối chứng. Các lập trình viên được giao cùng một nhiệm vụ: viết một HTTP server bằng JavaScript nhanh nhất có thể. Một nhóm được dùng Copilot, một nhóm không. Nhóm dùng Copilot hoàn thành nhanh hơn 55,8%. Con số này đáng tin hơn vì có so sánh trực tiếp. Dù vậy, nó chỉ đúng với **một loại nhiệm vụ cụ thể** trong điều kiện thí nghiệm, không thể suy ra rằng mọi dự án phần mềm sẽ nhanh hơn 55,8%.

Từ hai trường hợp trên, có thể rút ra một nguyên tắc chung. Tác động của AI cần được đo trong chính bối cảnh của sản phẩm mình, bằng cách so sánh có đối chứng, ví dụ A/B test. A/B test là chia người dùng thành hai nhóm, một nhóm dùng phiên bản có AI và một nhóm không, rồi so sánh kết quả.

## 5. Khi nào AI chưa phải lựa chọn đúng

Đoạn gốc chỉ nói về lợi ích, nhưng tác động thực tế phụ thuộc vào việc dùng AI đúng lúc và đúng chỗ.

**Có thể ra mắt sản phẩm mà chưa cần machine learning.** "Rules of Machine Learning" của Google mở đầu bằng chính nguyên tắc này. Machine learning cần dữ liệu. Khi chưa có dữ liệu, một quy tắc đơn giản (heuristic) thường cho kết quả đủ dùng. Ví dụ, ứng dụng bán hàng mới ra mắt có thể gợi ý "sản phẩm bán chạy nhất" thay vì xây ngay một hệ thống gợi ý cá nhân hóa. Tài liệu này cũng khuyên xây hệ thống đo lường (metrics) trước khi làm machine learning, để có dữ liệu lịch sử và có căn cứ so sánh. Khi quy tắc đơn giản đã trở nên quá phức tạp và khó bảo trì, đó mới là lúc nên chuyển sang mô hình học từ dữ liệu.

Với các mô hình nền tảng có sẵn qua API, rào cản dữ liệu thấp hơn, vì có thể bắt đầu bằng prompt mà không cần huấn luyện. Nhưng nguyên tắc đo lường trước vẫn giữ nguyên: không có số đo thì không biết AI có thật sự cải thiện sản phẩm hay không.

**Các rủi ro cần cân nhắc.** TechMagic liệt kê một số rủi ro khi đưa AI vào sản phẩm:

- **Dữ liệu lịch sử có thể đã lỗi thời,** nên AI khó dự đoán được những thay đổi đột ngột của thị trường.
- **Phụ thuộc quá nhiều vào AI** có thể làm giảm khả năng sáng tạo, vì AI học từ những gì đã có.
- **Quyền riêng tư và bảo mật dữ liệu,** kèm các yêu cầu pháp lý về dữ liệu cá nhân.
- **Thiên lệch (bias)** khi dữ liệu huấn luyện không đại diện cho mọi nhóm người dùng, dẫn tới sản phẩm phục vụ tốt nhóm này nhưng kém nhóm khác.

## 6. Vai trò của AI Engineer trong các tác động này

Các lợi ích trong đoạn gốc chỉ thành hiện thực khi AI được đưa vào sản phẩm một cách bài bản. Đây là chỗ node này nối với node Roles and Responsibilities:

- **Chọn đúng chỗ dùng AI:** Hiểu bài toán để biết giai đoạn nào thật sự cần AI, giai đoạn nào một quy tắc đơn giản là đủ.
- **Đo được tác động:** Thiết kế số đo và cách so sánh trước khi triển khai, để nói được AI giúp giảm bao nhiêu thời gian hay tăng bao nhiêu mức độ hài lòng.
- **Đưa vào vận hành và duy trì:** Một tính năng gợi ý hay một hệ thống kiểm tra chất lượng chỉ tạo ra giá trị khi chạy ổn định, được theo dõi và cập nhật khi dữ liệu thay đổi.
- **Kiểm soát rủi ro:** Bảo vệ dữ liệu người dùng, kiểm tra thiên lệch và xử lý khi AI trả kết quả sai.

Nói cách khác, "impact on product development" không đến từ bản thân mô hình, mà đến từ hệ thống mà AI Engineer xây quanh mô hình đó.

## 7. Một số cách hiểu dễ gây nhầm

- **Thêm AI không tự động làm sản phẩm tốt hơn.** Các lợi ích trong đoạn gốc là kết quả có thể đạt được, không phải kết quả chắc chắn. Nhiều dự án AI không mang lại giá trị vì giải sai bài toán hoặc không đo được hiệu quả.
- **Con số từ công ty khác không áp dụng nguyên vẹn cho sản phẩm của mình.** Mức tiết kiệm của BMW hay tốc độ tăng 55,8% trong thí nghiệm Copilot gắn với bối cảnh riêng của chúng. Cần đo lại trong bối cảnh của mình.
- **AI không chỉ là tính năng người dùng nhìn thấy.** Nhiều tác động lớn nằm ở quy trình phía sau, như kiểm tra chất lượng, tối ưu sản xuất hay hỗ trợ lập trình.
- **Bài viết của công ty cung cấp dịch vụ thường nghiêng về lợi ích.** Nên đọc chúng để biết các khả năng có thể có, và kiểm tra lại các khẳng định quan trọng bằng nguồn có dữ liệu.
- **"Dùng AI" và "dùng machine learning tự huấn luyện" không giống nhau.** Một sản phẩm có thể tạo ra tác động lớn chỉ bằng cách gọi một mô hình có sẵn, miễn là nó được tích hợp và đo lường đúng cách.

**Tóm lại:** AI tác động đến phát triển sản phẩm theo hai cách: làm quy trình tạo ra sản phẩm nhanh và chính xác hơn, và trở thành tính năng giúp sản phẩm thông minh, cá nhân hóa hơn. Các lợi ích như giảm chi phí, ra mắt nhanh hơn và tạo lợi thế cạnh tranh là có thật ở nhiều công ty. Tuy vậy, chúng chỉ đạt được khi AI được dùng đúng chỗ, được đo bằng số liệu có đối chứng, và được vận hành ổn định cùng với kiểm soát rủi ro về dữ liệu, quyền riêng tư và thiên lệch.
