# Lộ trình học AI Engineer - 6 tháng build mỗi ngày

Ngày soạn: 07/12/2026
Cập nhật: 12/12/2026 - mở rộng từ 12 tuần lên 24 tuần (cộng Tuần 0): thêm Python core, ML nền tảng, deep learning và fine-tune, chuẩn bị đi làm.

> **Không còn dùng từ 15/12/2026.** Đã thay bằng [lộ trình tự học theo module](lo-trinh-tu-hoc-ai.md). File này giữ lại để tham khảo các project LLM.

## Tổng quan

**Mục tiêu:** sau khoảng 6 tháng (24 tuần), đủ năng lực để ứng tuyển vị trí AI Engineer. Cụ thể là có 8 project trên GitHub, trong đó có 1 app AI chạy thật trên cloud với số liệu eval chứng minh chất lượng, 1 project ML trên dữ liệu thật và 1 lần fine-tune đo được. Phần toán sâu (chứng minh, đọc và tái hiện paper) nằm ngoài lộ trình này, quyết định sau Tuần 24. Mỗi tuần làm một project nhỏ chạy được, mỗi ngày thêm một tính năng hoặc một cải tiến đo được.

**Thứ tự học:** Python core trước, vì mọi thứ sau dựa vào nó. Ứng dụng LLM đi trước ML để có portfolio và động lực sớm. ML nền tảng và deep learning đi sau, để khi chạm tới fine-tune và quantization bạn đã hiểu cơ chế bên dưới.

**Cách dùng roadmap.sh:** dùng [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer) làm bản đồ để tra cứu, không học tuần tự từ trên xuống. Project của ngày hôm đó cần kiến thức gì thì mở đúng node đó trên roadmap để đọc. Các phần roadmap còn mỏng (evals, observability, structured output, deploy) được bổ sung trong các project 2, 4 và 7.

**Giả định của lộ trình này** (chỉnh lại nếu khác với bạn):

- Mỗi ngày học 1,5-2 giờ, 6 ngày build và 1 ngày ôn tập mỗi tuần.
- Ngôn ngữ chính là Python. Dùng một LLM API (Claude hoặc OpenAI), viết code sao cho dễ đổi provider.
- Đã biết lập trình cơ bản (khái niệm biến, vòng lặp, hàm) nhưng nền Python còn mỏng, nên Giai đoạn 1 dành 3 tuần cho Python core.
- Thời lượng 24 tuần là ước lượng theo kinh nghiệm chung. Hiệu chỉnh sau 2-3 tuần đầu theo tốc độ thực tế của bạn, và dùng Tuần 24 làm tuần đệm.

**Nhịp mỗi ngày:**

1. 20 phút: đọc đúng node trên roadmap.sh hoặc tài liệu chính thức mà nhiệm vụ hôm nay cần.
2. 60-80 phút: code nhiệm vụ của ngày, commit lên GitHub khi chạy được.
3. 10 phút: ghi nhật ký theo mẫu ở cuối tài liệu.

**Ngày ôn tập (ngày 7 mỗi tuần):** đọc lại nhật ký cả tuần, viết README cho project, ghi lại 3 điều học được và 1 điều còn chưa hiểu để hỏi hoặc tìm hiểu thêm.

**Quy tắc:**

- Mỗi ngày phải có ít nhất một commit chạy được, dù nhỏ.
- Tự viết bằng code thuần trước, dùng framework sau. Hiểu cơ chế rồi mới để framework che đi.
- Từ Project 4 trở đi, mọi thay đổi prompt hoặc pipeline phải có số eval trước và sau.
- Ở track ML và deep learning: tự cài cơ chế bằng `numpy` hoặc `PyTorch` thuần trước, rồi mới gọi `scikit-learn` hoặc `transformers`. Cùng tinh thần "tự viết thuần trước, dùng framework sau".
- Kẹt quá 30 phút ở một lỗi thì ghi lại, thu nhỏ phạm vi và đi tiếp. Quay lại vào ngày ôn tập.
- Cuối mỗi giai đoạn có một điểm dừng: xem lại tiến độ thực tế và quyết định tiếp tục, cắt bớt hay đổi hướng. Kế hoạch dài dễ bị bỏ giữa chừng, nên các điểm dừng này quan trọng hơn việc liệt kê thật nhiều chủ đề.

**Các giai đoạn và điểm dừng:**

| Giai đoạn | Tuần | Nội dung | Điểm dừng |
| --- | --- | --- | --- |
| 1 | 0-2 | Nền tảng và Python core | Tự viết được class, hàm async và test mà không nhìn mẫu |
| 2 | 3-10 | Ứng dụng LLM (Project 1-5) | Có chatbot, extractor, RAG, bộ eval, agent |
| 3 | 11-14 | ML nền tảng (Project 6) | Có project ML với bảng số trên dữ liệu thật |
| 4 | 15-18 | Deep learning, fine-tune, local model (Project 7) | Có số trước và sau fine-tune, bảng so sánh local và API |
| 5 | 19-21 | Capstone (Project 8) | Có link demo public |
| 6 | 22-24 | Hồ sơ, phỏng vấn, tuần đệm | CV, portfolio, đã mock interview |

**Sơ đồ lộ trình:** 24 tuần, 8 project nối tiếp. Từ tuần 8, mọi thay đổi đều có số đo.

```
[Tuần 0-2]           [Tuần 3-4]         [Tuần 5]            [Tuần 6-7]
 Python core    ->    Chat Assistant ->   Data Extractor ->   RAG
 Git, FastAPI,        LLM API, token,     Structured output   Embeddings,
 pytest               prompt                                  vector DB
                                                                  |
     +------------------------------------------------------------+
     v
[Tuần 8] *           [Tuần 9-10]        [Tuần 11-14]        [Tuần 15-18]
 Bộ Eval         ->   Agent có tools ->   ML nền tảng    ->   Deep learning,
 Đo chất lượng        Tool calling,       numpy, pandas,      fine-tune,
 bằng số              MCP                 scikit-learn        local model
                                                                  |
     +------------------------------------------------------------+
     v
[Tuần 19-21]          [Tuần 22-24]
 Capstone        ->    Hồ sơ và phỏng vấn
 Deploy lên            CV, portfolio,
 production            mock interview
```

Mỗi project dùng lại code của project trước. Bộ Eval ở tuần 8 là điểm chuyển: từ đó Agent, fine-tune, Local model và Capstone đều được so sánh bằng cùng một bộ số đo.

## Giai đoạn 1 (Tuần 0-2): Nền tảng và Python core

Ba tuần này dựng công cụ và nền Python để các giai đoạn sau chỉ tập trung vào AI. Bản đồ tra cứu là [roadmap.sh/python](https://roadmap.sh/python), dùng theo cách tra node khi cần, không học tuần tự. Chỉ học phần phục vụ AI engineering: dữ liệu, hàm, lỗi, class, type hints, async, test. OOP nâng cao và cấu trúc dữ liệu nâng cao để sau.

**Project: Notes API** - một REST API ghi chú có CRUD, lưu SQLite.

### Tuần 0: Công cụ, JSON, HTTP và async

- [ ] Ngày 1: Cài Python 3.12+, `uv`, Git, VS Code. Tạo repo `ai-engineer-journey` trên GitHub, mỗi project là một thư mục con.
- [ ] Ngày 2: Ôn Python: type hints, `dataclass`, list/dict comprehension, xử lý exception. Viết script đọc file JSON và in thống kê.
- [ ] Ngày 3: Gọi HTTP API bằng `httpx`, đọc biến môi trường từ file `.env`. Viết script gọi một API công khai bất kỳ.
- [ ] Ngày 4: `async`/`await`: gọi 10 request song song, so sánh thời gian với gọi tuần tự.

Ngày 4 là điểm kết thúc của Tuần 0. Ngày 5-7 cũ (FastAPI, test, README) được chuyển xuống cuối Tuần 2, sau khi nền Python đã vững hơn.

### Tuần 1: Python core - dữ liệu, hàm, lỗi, class

Mục tiêu tuần này: tự viết được code Python đọc dữ liệu, xử lý và báo lỗi, không cần nhìn ví dụ. Dùng lại `practice/01` đến `04`, `data/orders.json` và `data/broken.json` đã có.

- [ ] Ngày 1: Kiểu dữ liệu và cấu trúc dữ liệu. `str`, `int`, `float`, `bool`, `None`, `list`, `dict`, `set`, `tuple`, f-string, slicing. Đọc JSON thành `dict`/`list` rồi lấy dữ liệu lồng nhau. Bài tập: gọi `GET /product` của mockapi, tính tổng giá và tìm sản phẩm hết hàng (`quantity` bằng 0).
- [ ] Ngày 2: Điều kiện, vòng lặp, comprehension, `sorted` với `lambda`. Bài tập: từ `orders.json`, nhóm đơn hàng theo khách hàng và in top 3 khách có tổng tiền cao nhất.
- [ ] Ngày 3: Hàm và module. `def`, tham số mặc định, `*args`, `**kwargs`, giá trị trả về, type hints, `import`, `if __name__ == "__main__"`. Bài tập: tách các script `practice/01` đến `04` thành các hàm `get_products`, `create_product`, `update_product`, `delete_product` trong một file.
- [ ] Ngày 4: Xử lý lỗi và file. `try/except/finally`, `raise`, tự định nghĩa exception, `pathlib`, đọc ghi file và JSON. Bài tập: đọc `broken.json` mà chương trình không crash, in rõ dòng nào lỗi.
- [ ] Ngày 5: Class cơ bản. `class`, `__init__`, method, thuộc tính, `dataclass`. Bài tập: viết `dataclass Product` và hàm chuyển `dict` từ API thành `Product`.
- [ ] Ngày 6: Bài tập tổng hợp: viết `class ProductClient` bọc 4 hàm trên, tự bắt lỗi `404`. Tự gõ lại `practice/05_async_coffee.py` không nhìn bản mẫu.
- [ ] Ngày 7: Ôn tập. Tự kiểm tra: không nhìn tài liệu, viết lại `ProductClient` trong 30 phút. Ghi lại chỗ vấp.

### Tuần 2: Python core nâng - typing, async, test, rồi FastAPI

- [ ] Ngày 1: Type hints và Pydantic. `Optional`, union, `list[str]`, `dict[str, int]`, `BaseModel`, validation và thông báo lỗi. Pydantic là thứ gần như mọi thư viện LLM dùng để định nghĩa schema.
- [ ] Ngày 2: `generator` và `yield`, `context manager` (`with`), `decorator` đơn giản. Mục đích: hiểu streaming response ở Tuần 3-4 và đọc được code framework.
- [ ] Ngày 3: `async`/`await` ôn lại. Tự viết lại `practice/06_async_requests.py`, dùng `asyncio.gather`, đo thời gian tuần tự và song song.
- [ ] Ngày 4: FastAPI + Pydantic: CRUD ghi chú, xem Swagger UI ở `/docs`.
- [ ] Ngày 5: Lưu ghi chú vào SQLite, tách lớp truy cập dữ liệu khỏi route.
- [ ] Ngày 6: Viết 3-5 test bằng `pytest` cho API, thêm `ruff` để lint.
- [ ] Ngày 7: Ôn tập, viết README, đẩy code lên GitHub.

**Xong khi:** API chạy được, có test pass, code đã lên GitHub, và bạn tự viết được (không nhìn mẫu) một class, một hàm `async`, một test `pytest`.

**Điểm dừng Giai đoạn 1:** nếu sau Tuần 2 vẫn chưa tự viết được ba thứ trên, kéo dài thêm 1 tuần ôn Python trước khi sang Project 1, và lấy lại thời gian đó từ Tuần 24 (tuần đệm). Đừng mang nền mỏng sang các giai đoạn sau.

**Node roadmap.sh liên quan:** các chủ đề cơ bản trên [roadmap.sh/python](https://roadmap.sh/python) (kiểu dữ liệu, hàm, module, OOP cơ bản, package manager, test; theo trang này thì thư viện như Requests, NumPy, Pandas là phần thiết yếu, còn OOP nâng cao và cấu trúc dữ liệu nâng cao thì không cấp bách), và phần giới thiệu vai trò AI Engineer ở roadmap.sh/ai-engineer.

## Project 1 (Tuần 3-4): CLI Chat Assistant

Một chatbot chạy trong terminal, nhớ hội thoại và biết mỗi phiên tốn bao nhiêu tiền. Đây là nền để hiểu LLM thực sự nhận và trả về gì.

**Node roadmap.sh:** Pre-trained Models, OpenAI/Claude API, Prompt Engineering, Token, Context Window, Temperature.

**Tuần 3**

- [ ] Ngày 1: Lấy API key, gọi model lần đầu, in toàn bộ response để xem cấu trúc (content, usage, stop reason).
- [ ] Ngày 2: Vòng lặp chat: nhập câu hỏi, gửi kèm lịch sử hội thoại, in câu trả lời.
- [ ] Ngày 3: Stream response từng đoạn ra màn hình thay vì chờ cả câu.
- [ ] Ngày 4: System prompt: tạo 3 "persona" (gia sư, reviewer code, người dịch). Thử cùng một câu hỏi với cả 3 và ghi lại khác biệt.
- [ ] Ngày 5: Đếm token và tính chi phí sau mỗi lượt, dựa trên bảng giá của provider.
- [ ] Ngày 6: Thử temperature 0, 0.5 và 1 trên cùng một prompt 5 lần. Ghi lại độ ổn định của câu trả lời.
- [ ] Ngày 7: Ôn tập.

**Tuần 4**

- [ ] Ngày 1: Quản lý context window: khi lịch sử gần đầy thì cắt tin nhắn cũ.
- [ ] Ngày 2: Thay cách cắt bằng tóm tắt: nhờ model tóm tắt phần hội thoại cũ rồi giữ bản tóm tắt.
- [ ] Ngày 3: Lưu và mở lại phiên chat từ file JSON.
- [ ] Ngày 4: Xử lý lỗi: rate limit, timeout, mất mạng. Thêm retry với exponential backoff.
- [ ] Ngày 5: Tách phần gọi model ra một interface riêng để sau này đổi provider hoặc model local dễ dàng.
- [ ] Ngày 6: Đọc về prompt injection và thử tự tấn công chatbot của mình. Ghi lại điều gì xảy ra.
- [ ] Ngày 7: Ôn tập, README.

**Xong khi:** chat liên tục 50 lượt không lỗi, biết chính xác chi phí mỗi phiên, đổi provider chỉ cần sửa một chỗ.

## Project 2 (Tuần 5): Data Extractor

Trích xuất dữ liệu có cấu trúc từ hóa đơn, CV hoặc email ra JSON đúng schema. Đây là loại việc AI Engineer làm nhiều nhất trong thực tế.

**Node roadmap.sh:** Structured Output, Function Calling, Multimodal (Image Understanding).

- [ ] Ngày 1: Thu thập 20 file mẫu thật (hóa đơn, CV hoặc email của chính bạn, đã xóa thông tin nhạy cảm). Tự điền đáp án đúng cho từng file.
- [ ] Ngày 2: Định nghĩa schema bằng Pydantic, dùng structured output hoặc tool calling để model trả về đúng schema.
- [ ] Ngày 3: Validate kết quả. Khi sai format thì gửi lỗi lại cho model để sửa, tối đa 2 lần.
- [ ] Ngày 4: Hỗ trợ ảnh và PDF: gửi ảnh chụp hóa đơn trực tiếp cho model.
- [ ] Ngày 5: Viết script so kết quả với đáp án, tính tỉ lệ đúng cho từng field. Đây là bộ eval đầu tiên của bạn.
- [ ] Ngày 6: Sửa prompt cho field sai nhiều nhất, chạy lại script và so sánh số.
- [ ] Ngày 7: Ôn tập, README có bảng độ chính xác từng field.

**Xong khi:** chạy trên 20 file, có bảng tỉ lệ đúng từng field, không file nào làm chương trình crash.

## Project 3 (Tuần 6-7): RAG hỏi đáp tài liệu

Hệ thống hỏi đáp trên tài liệu của chính bạn, luôn trích dẫn nguồn. Toàn bộ pipeline tự viết bằng code thuần, không dùng LangChain hay LlamaIndex.

**Node roadmap.sh:** Embeddings, Vector Databases, RAG, Semantic Search, Chunking.

**Tuần 6**

- [ ] Ngày 1: Chọn bộ tài liệu 20-50 file (tài liệu học, docs công việc, ghi chú). Viết code đọc PDF và Markdown ra text sạch.
- [ ] Ngày 2: Chunking: cắt theo số ký tự có overlap, rồi cắt theo heading. In ra vài chunk để xem bằng mắt.
- [ ] Ngày 3: Tạo embedding cho từng chunk. Tự tính cosine similarity bằng numpy để hiểu search hoạt động thế nào.
- [ ] Ngày 4: Chuyển sang vector database (pgvector hoặc Chroma). So sánh kết quả với bản numpy.
- [ ] Ngày 5: Ghép retrieval với LLM: lấy top-k chunk, đưa vào prompt, trả lời kèm trích dẫn file và đoạn.
- [ ] Ngày 6: Xử lý khi tài liệu không có thông tin: hệ thống phải trả lời "không tìm thấy" thay vì bịa.
- [ ] Ngày 7: Ôn tập.

**Tuần 7**

- [ ] Ngày 1: Lưu metadata (tên file, trang, ngày) và cho phép lọc theo metadata khi search.
- [ ] Ngày 2: Hybrid search: kết hợp tìm theo từ khóa (BM25) với tìm theo embedding.
- [ ] Ngày 3: Thêm reranking cho top-k kết quả trước khi đưa vào prompt.
- [ ] Ngày 4: Query rewriting: nhờ model viết lại câu hỏi mơ hồ trước khi search.
- [ ] Ngày 5: Cập nhật tài liệu: thêm, sửa, xóa file mà không phải tạo lại toàn bộ embedding.
- [ ] Ngày 6: Bọc pipeline thành API bằng FastAPI: `/ingest` và `/ask`.
- [ ] Ngày 7: Ôn tập, README có sơ đồ pipeline.

**Xong khi:** mọi câu trả lời đều chỉ ra đoạn tài liệu gốc, câu hỏi ngoài tài liệu được trả lời "không tìm thấy".

## Project 4 (Tuần 8): Bộ Eval cho RAG

Tuần quan trọng nhất lộ trình. Bạn xây công cụ đo chất lượng để từ nay mọi thay đổi đều có số chứng minh tốt hơn hay tệ hơn. Roadmap.sh chỉ lướt qua phần này.

**Node roadmap.sh:** (bổ sung ngoài roadmap) Evals, LLM-as-judge, Retrieval metrics.

- [ ] Ngày 1: Tự viết 30-50 cặp câu hỏi và đáp án chuẩn từ tài liệu, ghi rõ chunk nào chứa đáp án. Thêm 5-10 câu không có trong tài liệu.
- [ ] Ngày 2: Đo retrieval: tỉ lệ câu hỏi lấy đúng chunk trong top-k (hit rate) và vị trí của chunk đúng (MRR).
- [ ] Ngày 3: Đo answer bằng LLM-as-judge: đúng hay sai, có bám nguồn không. Tự chấm tay 10 câu để kiểm tra xem judge có đáng tin không.
- [ ] Ngày 4: Chạy eval với 3 kích thước chunk khác nhau, ghi bảng so sánh.
- [ ] Ngày 5: So sánh có và không có hybrid search, reranking, query rewriting. Giữ lại những gì thực sự tăng điểm.
- [ ] Ngày 6: Biến eval thành một lệnh duy nhất (`python eval.py`) in bảng điểm và lưu lịch sử từng lần chạy.
- [ ] Ngày 7: Ôn tập, README có bảng điểm trước và sau.

**Xong khi:** có bảng điểm so sánh ít nhất 4 cấu hình, và bạn giải thích được vì sao cấu hình thắng tốt hơn.

## Project 5 (Tuần 9-10): Agent có tools

Một agent tự chọn và gọi tool để hoàn thành tác vụ nhiều bước. Tuần 9 tự viết agent loop, tuần 10 mới dùng MCP và framework để so sánh.

**Node roadmap.sh:** AI Agents, Function Calling, ReAct Prompting, Model Context Protocol (MCP), LangChain/LangGraph.

**Tuần 9**

- [ ] Ngày 1: Định nghĩa 1 tool đơn giản (máy tính hoặc xem giờ). Cho model gọi tool, code thực thi và trả kết quả về.
- [ ] Ngày 2: Tự viết agent loop: gọi model, nếu có tool call thì thực thi rồi lặp lại, dừng khi model trả lời xong. Giới hạn số vòng lặp tối đa.
- [ ] Ngày 3: Thêm tool đọc và ghi file, giới hạn trong một thư mục sandbox.
- [ ] Ngày 4: Thêm tool tìm kiếm web và tool truy vấn RAG của Project 3.
- [ ] Ngày 5: Log từng bước agent làm (tool nào, input gì, kết quả gì) ra file để trace lại được.
- [ ] Ngày 6: Xử lý khi tool lỗi: trả lỗi về cho model để nó tự thử cách khác. Thêm bước hỏi xác nhận trước khi agent ghi hoặc xóa file.
- [ ] Ngày 7: Ôn tập.

**Tuần 10**

- [ ] Ngày 1: Viết 10 tác vụ nhiều bước làm bộ test cho agent (ví dụ: "tìm 3 bài viết về X, tóm tắt, lưu vào file"). Chạy và ghi lại tất cả lần fail.
- [ ] Ngày 2: Đọc về MCP. Viết một MCP server nhỏ cung cấp tool RAG của bạn.
- [ ] Ngày 3: Kết nối MCP server đó với một client có sẵn (ví dụ Claude Desktop hoặc Claude Code) và với agent của bạn.
- [ ] Ngày 4: Viết lại agent bằng một framework (LangGraph hoặc một Agent SDK). So sánh số dòng code, độ dễ debug và kết quả trên 10 tác vụ.
- [ ] Ngày 5: Sửa prompt và mô tả tool cho các tác vụ còn fail, chạy lại bộ 10 tác vụ.
- [ ] Ngày 6: Thử tấn công agent bằng prompt injection giấu trong nội dung web hoặc file. Ghi lại agent phản ứng thế nào và cách giảm rủi ro.
- [ ] Ngày 7: Ôn tập, README.

**Xong khi:** agent hoàn thành được phần lớn 10 tác vụ, bạn trace được từng bước và giải thích được vì sao các tác vụ còn lại fail.

## Project 6 (Tuần 11-14): ML nền tảng

Học máy cổ điển trên dữ liệu thật: biết một bài toán dự đoán được làm từ đầu đến cuối thế nào, và đo mô hình có tốt không. Đây là nền để hiểu fine-tune, embedding và eval ở các giai đoạn sau. Toán chỉ ở mức vừa đủ để hiểu mỗi bước đang làm gì (vector, ma trận, đạo hàm là độ dốc, phân phối). Phần toán sâu để sau Tuần 24.

**Node roadmap.sh:** (bổ sung ngoài roadmap.sh/ai-engineer) `numpy`, `pandas`, `scikit-learn`. Tài liệu chính: user guide của [scikit-learn](https://scikit-learn.org). Ôn lại ghi chú môn Thống kê máy tính và ứng dụng trong vault (`01 Học tập`, Học kì 2).

**Tuần 11: `numpy`, `pandas` và toán vừa đủ**

- [ ] Ngày 1: `numpy`: array, `shape`, broadcasting, tích vô hướng. Bài tập: tự viết cosine similarity cho hai vector, đối chiếu với phần bạn đã dùng ở RAG.
- [ ] Ngày 2: Đại số tuyến tính vừa đủ: vector, ma trận, nhân ma trận, ý nghĩa hình học. Tự kiểm bằng `numpy`.
- [ ] Ngày 3: `pandas`: đọc CSV, lọc, `groupby`, xử lý giá trị thiếu. Chọn một bộ dữ liệu thật (giá nhà, đơn hàng của chính bạn hoặc một bộ trên Kaggle).
- [ ] Ngày 4: `matplotlib`: vẽ phân phối và tương quan, đọc biểu đồ để tìm giá trị bất thường.
- [ ] Ngày 5: Xác suất và thống kê vừa đủ: phân phối, kỳ vọng, phương sai. Vì sao phải chia train và test.
- [ ] Ngày 6: Đạo hàm vừa đủ: đạo hàm là độ dốc, ý tưởng chain rule. Tự vẽ một hàm loss đơn giản và tìm cực tiểu bằng mắt.
- [ ] Ngày 7: Ôn tập.

**Tuần 12: Hồi quy và gradient descent**

- [ ] Ngày 1: Hồi quy tuyến tính và loss MSE. Tính tay trên 5 điểm dữ liệu.
- [ ] Ngày 2: Tự cài gradient descent bằng `numpy`, vẽ đường loss giảm theo từng bước.
- [ ] Ngày 3: So kết quả với `LinearRegression` của `scikit-learn`.
- [ ] Ngày 4: Chia train, validation và test. Thử đa thức bậc cao để tự gây ra và nhìn thấy overfitting.
- [ ] Ngày 5: Regularization và feature scaling: làm một thí nghiệm có và không có để thấy khác biệt.
- [ ] Ngày 6: Metrics hồi quy (MAE, RMSE, R²) và luôn so với một baseline đơn giản.
- [ ] Ngày 7: Ôn tập.

**Tuần 13: Phân loại**

- [ ] Ngày 1: Logistic regression: hàm sigmoid và cross-entropy. Đọc và hiểu, tự cài nếu kịp.
- [ ] Ngày 2: Pipeline phân loại bằng `scikit-learn` từ dữ liệu thô đến dự đoán.
- [ ] Ngày 3: Metrics phân loại: accuracy, precision, recall, F1, confusion matrix. Tự tạo một ví dụ lệch lớp để thấy accuracy đánh lừa. Liên hệ với bộ eval ở Project 4.
- [ ] Ngày 4: Cây quyết định, random forest, gradient boosting (ở mức dùng được và đọc được kết quả).
- [ ] Ngày 5: Cross-validation và tinh chỉnh siêu tham số.
- [ ] Ngày 6: Data leakage: tự gây ra một lần rồi phát hiện bằng cách so điểm validation với điểm thật.
- [ ] Ngày 7: Ôn tập.

**Tuần 14: Project ML hoàn chỉnh**

- [ ] Ngày 1: Chọn bài toán thật có dữ liệu (ví dụ dự đoán hoặc phân loại từ dữ liệu đơn hàng của bạn). Viết rõ metric thành công trước khi làm.
- [ ] Ngày 2: Khám phá dữ liệu và làm baseline đơn giản nhất.
- [ ] Ngày 3: Thử ít nhất 3 mô hình, ghi bảng so sánh trên cùng một tập validation.
- [ ] Ngày 4: Cải tiến mô hình tốt nhất, chạy trên tập test đúng một lần.
- [ ] Ngày 5: Đóng gói: lưu mô hình bằng `joblib`, bọc thành endpoint `/predict` bằng FastAPI.
- [ ] Ngày 6: Nối với phần LLM: dùng embedding của Project 3 để làm clustering hoặc kNN bằng `scikit-learn`, so với tìm kiếm vector đã làm.
- [ ] Ngày 7: Ôn tập, README có bảng số và nhận xét vì sao mô hình thắng.

**Xong khi:** có project ML chạy được, bảng so sánh ít nhất 3 mô hình và baseline, giải thích được overfitting và data leakage bằng ví dụ của chính bạn.

## Project 7 (Tuần 15-18): Deep learning, fine-tune và local model

Từ `numpy` sang `PyTorch`, hiểu transformer ở mức cơ chế, fine-tune một model nhỏ và đo bằng bộ eval, rồi so local với API. Đây là nơi hai mảng (ứng dụng LLM và ML) gặp nhau.

**Node roadmap.sh:** Open Source Models, Hugging Face, Ollama, Transformers, Quantization. Tài liệu bổ sung: [PyTorch tutorials](https://pytorch.org/tutorials) và [Hugging Face Learn](https://huggingface.co/learn).

**Tuần 15: `PyTorch` nền**

- [ ] Ngày 1: Tensor và `autograd`. So với `numpy` cùng một phép tính.
- [ ] Ngày 2: Tự viết vòng huấn luyện: forward, loss, backward, bước của optimizer. Không dùng lớp trừu tượng cấp cao.
- [ ] Ngày 3: Mạng nhiều lớp (MLP) phân loại trên bộ dữ liệu của Tuần 13, so điểm với `scikit-learn`.
- [ ] Ngày 4: `Dataset`, `DataLoader`, batch, epoch. Chạy trên GPU nếu máy có, hoặc dùng Colab.
- [ ] Ngày 5: Theo dõi loss train và validation, early stopping, lưu checkpoint.
- [ ] Ngày 6: Cố ý làm overfit rồi sửa bằng dropout và weight decay.
- [ ] Ngày 7: Ôn tập.

**Tuần 16: Transformer và Hugging Face**

- [ ] Ngày 1: Ý tưởng attention ở mức trực giác. Tự cài một khối self-attention nhỏ bằng `PyTorch` để nhìn được hình dạng tensor ở từng bước.
- [ ] Ngày 2: Tokenizer (BPE): tự đếm token và đối chiếu với số token tính ở Project 1.
- [ ] Ngày 3: Thư viện `transformers`: chạy một model pretrained qua `pipeline` và qua API cấp thấp.
- [ ] Ngày 4: Dùng một embedding model open-source thay cho embedding API trong RAG.
- [ ] Ngày 5: Sinh văn bản: sampling, temperature, top-p. Đối chiếu với thí nghiệm temperature ở Project 1.
- [ ] Ngày 6: Đọc model card và license, chọn model theo bài toán và giới hạn phần cứng.
- [ ] Ngày 7: Ôn tập.

**Tuần 17: Fine-tune**

- [ ] Ngày 1: Khi nào fine-tune, khi nào dùng prompt hoặc RAG. Viết quyết định ngắn cho bài toán của bạn kèm lý do.
- [ ] Ngày 2: Chuẩn bị dataset 100-500 mẫu cho một tác vụ hẹp (ví dụ trích dữ liệu của Project 2). Chia train và test, tuyệt đối không để lẫn.
- [ ] Ngày 3: LoRA và QLoRA ở mức dùng (`peft`): đọc cấu hình và hiểu mỗi tham số làm gì.
- [ ] Ngày 4: Fine-tune một model nhỏ trên Colab hoặc GPU, lưu checkpoint.
- [ ] Ngày 5: Đo bằng bộ eval của Project 2 hoặc 4: điểm trước và sau fine-tune, cùng tập test.
- [ ] Ngày 6: Ghi chi phí, thời gian, và kết luận có đáng fine-tune cho bài toán này không.
- [ ] Ngày 7: Ôn tập.

**Tuần 18: Local model và serving**

- [ ] Ngày 1: Cài Ollama, chạy một model nhỏ phù hợp với RAM/GPU của máy. Gọi nó qua API local.
- [ ] Ngày 2: Cắm model local vào interface đã tách ở Project 1. Cho Project 3 chạy được với cả API và local.
- [ ] Ngày 3: Chạy bộ eval Project 4 với cả hai lựa chọn. Ghi bảng so sánh chất lượng, tốc độ và chi phí.
- [ ] Ngày 4: Đọc về quantization. Thử 2 mức quantization của cùng một model và so sánh bằng eval.
- [ ] Ngày 5: Đo độ trễ và thông lượng khi chạy nhiều request. Ghi lại giới hạn phần cứng.
- [ ] Ngày 6: Viết kết luận: với bài toán của bạn, chọn local, API hay model đã fine-tune, và vì sao.
- [ ] Ngày 7: Ôn tập, README có bảng so sánh.

**Xong khi:** có số điểm trước và sau fine-tune trên cùng tập test, có bảng so sánh local và API bằng số liệu eval, đổi qua lại chỉ bằng một dòng config.

**Điểm dừng Giai đoạn 3-4 (sau Tuần 18):** nếu đã chậm quá 2 tuần so với kế hoạch, cắt Tuần 17 (fine-tune) xuống còn phần đọc và một lần chạy thử, giữ lại Tuần 18. Fine-tune thường ít xuất hiện trong công việc AI Engineer hơn RAG, agent và eval, nên đây là phần cắt được nếu cần.

## Project 8 (Tuần 19-21): Capstone - Trợ lý học tập

Gộp các project trước thành một app thật có link public: nạp tài liệu, hỏi đáp có nguồn, agent tạo quiz và tóm tắt. Đây là project chính trong portfolio của bạn. Nếu bạn có ý tưởng app khác giải quyết vấn đề thật của mình, hãy thay ý tưởng nhưng giữ nguyên các bước.

**Node roadmap.sh:** toàn bộ các node đã học, cộng thêm (ngoài roadmap) Observability, Deployment, Security.

**Tuần 19: Backend và UI**

- [ ] Ngày 1: Viết một trang mô tả: người dùng là ai, 3 tính năng chính, sơ đồ kiến trúc. Tạo repo riêng.
- [ ] Ngày 2: Backend FastAPI: gộp RAG (Project 3) và agent (Project 5) thành các endpoint.
- [ ] Ngày 3: Database lưu người dùng, tài liệu và lịch sử chat (PostgreSQL + pgvector).
- [ ] Ngày 4: UI đơn giản (Streamlit nếu muốn nhanh, Next.js nếu muốn học thêm frontend): upload file, chat, xem nguồn.
- [ ] Ngày 5: Tính năng tạo quiz từ tài liệu, dùng structured output của Project 2.
- [ ] Ngày 6: Auth cơ bản, mỗi người chỉ thấy tài liệu của mình.
- [ ] Ngày 7: Ôn tập.

**Tuần 20: Chất lượng và độ tin cậy**

- [ ] Ngày 1: Thêm tracing (Langfuse hoặc tự log): mỗi request ghi prompt, response, token, latency, chi phí.
- [ ] Ngày 2: Dashboard đơn giản xem chi phí và latency theo ngày.
- [ ] Ngày 3: Đưa bộ eval Project 4 vào CI (GitHub Actions): mỗi lần đổi prompt thì tự chạy và báo điểm.
- [ ] Ngày 4: Guardrails: chặn prompt injection cơ bản, giới hạn độ dài input, rate limit theo người dùng.
- [ ] Ngày 5: Giảm chi phí: cache câu trả lời lặp lại, dùng model nhỏ cho việc đơn giản. Đo lại chi phí trước và sau.
- [ ] Ngày 6: Viết test cho các endpoint chính.
- [ ] Ngày 7: Ôn tập.

**Tuần 21: Deploy và portfolio**

- [ ] Ngày 1: Dockerize backend và database bằng Docker Compose, chạy được bằng một lệnh.
- [ ] Ngày 2: Deploy lên cloud (Railway, Render, Fly.io hoặc một VPS). Quản lý API key bằng biến môi trường, không commit lên Git.
- [ ] Ngày 3: Cho 3-5 người dùng thử, ghi lại lỗi và góp ý.
- [ ] Ngày 4: Sửa các lỗi quan trọng nhất từ góp ý, chạy lại eval.
- [ ] Ngày 5: README hoàn chỉnh: demo GIF, sơ đồ kiến trúc, bảng eval, chi phí trung bình mỗi request, những quyết định kỹ thuật và lý do.
- [ ] Ngày 6: Viết một bài blog hoặc bài LinkedIn về điều học được nhiều nhất từ capstone.
- [ ] Ngày 7: Ôn tập, đánh dấu phần đã xong của checklist kỹ năng bên dưới.

**Xong khi:** có link demo public người khác dùng được, eval chạy tự động trong CI, README đủ để nhà tuyển dụng hiểu bạn đã làm gì trong 5 phút.

## Giai đoạn 6 (Tuần 22-24): Hồ sơ, phỏng vấn và tuần đệm

Ba tuần cuối không thêm kiến thức mới. Mục tiêu là biến những gì đã làm thành hồ sơ có sức thuyết phục, và luyện nói về nó. Dùng lại tài liệu trong vault: `04 Sự nghiệp` (CV, giới thiệu bản thân, STAR, bộ câu hỏi phỏng vấn) và `02 Kiến thức/DSA`.

**Tuần 22: Portfolio**

- [ ] Ngày 1: Chọn 3-4 project mạnh nhất (gợi ý: Capstone, RAG kèm eval, Agent, project ML hoặc fine-tune có số). Các project còn lại để ở chế độ ít nổi bật.
- [ ] Ngày 2-3: Viết lại README từng project theo cùng một khuôn: bài toán, kiến trúc, bảng số, quyết định kỹ thuật và lý do, cách chạy.
- [ ] Ngày 4: Dọn GitHub: ghim repo, xóa file thừa, kiểm tra không còn API key hoặc dữ liệu cá nhân trong lịch sử commit.
- [ ] Ngày 5: Cập nhật CV theo từng project, mỗi dòng có một con số (độ chính xác, chi phí, độ trễ).
- [ ] Ngày 6: Viết phần giới thiệu bản thân bằng tiếng Việt và tiếng Anh, 1 phút.
- [ ] Ngày 7: Ôn tập.

**Tuần 23: Phỏng vấn**

- [ ] Ngày 1-2: Ôn câu hỏi LLM và RAG: token, context window, hallucination, chunking, retrieval metrics, vì sao cần eval. Tự trả lời thành tiếng.
- [ ] Ngày 3: Ôn ML nền tảng: overfitting, bias và variance, metrics phân loại, data leakage.
- [ ] Ngày 4: Ôn Python và DSA vừa đủ: `dict`, `list`, độ phức tạp cơ bản, vài bài mức dễ và trung bình.
- [ ] Ngày 5: Câu hỏi thiết kế hệ thống nhỏ: "thiết kế chatbot hỏi đáp tài liệu cho 1.000 người dùng". Vẽ sơ đồ và nói về chi phí, độ trễ, eval.
- [ ] Ngày 6: Mock interview với bạn bè hoặc tự ghi âm, nghe lại.
- [ ] Ngày 7: Ôn tập, nộp thử 3-5 hồ sơ ứng tuyển.

**Tuần 24: Tuần đệm và quyết định tiếp theo**

- [ ] Ngày 1-4: Bù những phần chưa xong hoặc còn yếu nhất, theo nhật ký và các "điểm dừng" ở trên.
- [ ] Ngày 5: Đánh dấu checklist kỹ năng, so với lúc bắt đầu.
- [ ] Ngày 6: Viết một trang tổng kết: đã học gì, còn yếu gì, hướng tiếp theo. Cân nhắc có học thêm toán sâu (đại số tuyến tính, giải tích đa biến, xác suất) và đọc paper hay không.
- [ ] Ngày 7: Ôn tập.

## Mẫu nhật ký mỗi ngày

Copy mẫu này vào file `journal/YYYY-MM-DD.md` trong repo, mỗi ngày một file. Viết trong 10 phút, không cần hay.

```markdown
# Ngày X - Project Y

## Hôm nay làm gì
- 

## Lỗi gặp và cách sửa
- 

## Học được
- 

## Còn chưa hiểu
- 

## Ngày mai
- 
```

## Checklist kỹ năng sau 24 tuần

Tự đánh dấu khi bạn giải thích được cho người khác và có code chứng minh.

- [ ] Giải thích được token, context window, temperature và vì sao model hallucinate.
- [ ] Gọi LLM API có streaming, retry và đếm chi phí.
- [ ] Viết prompt có cấu trúc và đo được prompt nào tốt hơn.
- [ ] Lấy structured output đúng schema, có validation.
- [ ] Tự viết RAG từ đầu: chunking, embedding, vector search, reranking.
- [ ] Xây bộ eval cho retrieval và answer, biết khi nào LLM-as-judge không đáng tin.
- [ ] Tự viết agent loop có tool calling, giới hạn vòng lặp và trace được từng bước.
- [ ] Viết được MCP server.
- [ ] Tự viết class, hàm `async`, test `pytest` và type hints trong Python mà không nhìn mẫu.
- [ ] Làm được một bài toán ML từ dữ liệu thô đến mô hình đóng gói, có baseline và metrics.
- [ ] Giải thích được overfitting, data leakage và vì sao accuracy có thể đánh lừa.
- [ ] Tự viết vòng huấn luyện bằng `PyTorch` và đọc được kiến trúc transformer ở mức cơ chế.
- [ ] Fine-tune một model nhỏ và chứng minh bằng eval là nó tốt hơn hoặc không.
- [ ] Chạy model local và so sánh với API bằng số liệu.
- [ ] Biết các rủi ro bảo mật chính (prompt injection, lộ dữ liệu) và cách giảm.
- [ ] Deploy app AI có tracing, theo dõi chi phí và eval trong CI.

## Tài nguyên

- [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer): bản đồ kiến thức, tra theo node khi project cần.
- Tài liệu chính thức của provider bạn chọn ([Claude docs](https://docs.claude.com) hoặc [OpenAI docs](https://platform.openai.com/docs)): đọc phần prompt engineering, tool use, structured output.
- [Model Context Protocol](https://modelcontextprotocol.io): tài liệu cho Project 5.
- [Ollama](https://ollama.com) và [Hugging Face](https://huggingface.co): model open-source cho Project 6.
- [roadmap.sh/python](https://roadmap.sh/python): bản đồ tra cứu cho Python core.
- [scikit-learn](https://scikit-learn.org), [PyTorch tutorials](https://pytorch.org/tutorials), [Hugging Face Learn](https://huggingface.co/learn): tài liệu chính cho Project 6 và 7.
- [FastAPI docs](https://fastapi.tiangolo.com): backend cho Giai đoạn 1 và Project 8.

Trước khi dùng, hãy kiểm tra lại phần giới hạn miễn phí và bảng giá hiện tại của từng dịch vụ, vì chúng thay đổi thường xuyên.
