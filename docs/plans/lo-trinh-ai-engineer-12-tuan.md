# Lộ trình học AI Engineer - 12 tuần build mỗi ngày

Ngày soạn: 07/12/2026

## Tổng quan

Sau 12 tuần, mục tiêu là có 7 project trên GitHub và 1 app AI chạy thật trên cloud, có số liệu eval chứng minh chất lượng. Mỗi tuần làm một project nhỏ chạy được, mỗi ngày thêm một tính năng hoặc một cải tiến đo được.

**Cách dùng roadmap.sh:** dùng [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer) làm bản đồ để tra cứu, không học tuần tự từ trên xuống. Project của ngày hôm đó cần kiến thức gì thì mở đúng node đó trên roadmap để đọc. Các phần roadmap còn mỏng (evals, observability, structured output, deploy) được bổ sung trong các project 2, 4 và 7.

**Giả định của lộ trình này** (chỉnh lại nếu khác với bạn):

- Mỗi ngày học 1,5-2 giờ, 6 ngày build và 1 ngày ôn tập mỗi tuần.
- Ngôn ngữ chính là Python. Dùng một LLM API (Claude hoặc OpenAI), viết code sao cho dễ đổi provider.
- Đã biết lập trình cơ bản. Nếu đã vững Python và FastAPI thì bỏ qua Tuần 0.

**Nhịp mỗi ngày:**

1. 20 phút: đọc đúng node trên roadmap.sh hoặc tài liệu chính thức mà nhiệm vụ hôm nay cần.
2. 60-80 phút: code nhiệm vụ của ngày, commit lên GitHub khi chạy được.
3. 10 phút: ghi nhật ký theo mẫu ở cuối tài liệu.

**Ngày ôn tập (ngày 7 mỗi tuần):** đọc lại nhật ký cả tuần, viết README cho project, ghi lại 3 điều học được và 1 điều còn chưa hiểu để hỏi hoặc tìm hiểu thêm.

**Quy tắc:**

- Mỗi ngày phải có ít nhất một commit chạy được, dù nhỏ.
- Tự viết bằng code thuần trước, dùng framework sau. Hiểu cơ chế rồi mới để framework che đi.
- Từ Project 4 trở đi, mọi thay đổi prompt hoặc pipeline phải có số eval trước và sau.
- Kẹt quá 30 phút ở một lỗi thì ghi lại, thu nhỏ phạm vi và đi tiếp. Quay lại vào ngày ôn tập.

**Sơ đồ lộ trình:** 12 tuần, 7 project nối tiếp. Từ tuần 6, mọi thay đổi đều có số đo.

```
[Tuần 0 (tùy chọn)]   [Tuần 1-2]          [Tuần 3]            [Tuần 4-5]
 Nền tảng         ->   Chat Assistant ->   Data Extractor ->   RAG
 Python, Git,          LLM API, token,     Structured output   Embeddings,
 FastAPI               prompt                                  vector DB
                                                                   |
     +-------------------------------------------------------------+
     v
[Tuần 6] *            [Tuần 7-8]          [Tuần 9]            [Tuần 10-12]
 Bộ Eval          ->   Agent có tools ->   Local model    ->   Capstone
 Đo chất lượng         Tool calling,       Ollama, so với      Deploy lên
 bằng số               MCP                 API                 production
```

Mỗi project dùng lại code của project trước. Bộ Eval ở tuần 6 là điểm chuyển: từ đó Agent, Local model và Capstone đều được so sánh bằng cùng một bộ số đo.

## Tuần 0: Nền tảng (tùy chọn)

Tuần này dựng đủ công cụ để 11 tuần sau chỉ tập trung vào AI. Bỏ qua nếu bạn đã tự viết được một API bằng FastAPI và đẩy lên GitHub.

**Project: Notes API** - một REST API ghi chú có CRUD, lưu SQLite.

- [ ] Ngày 1: Cài Python 3.12+, `uv`, Git, VS Code. Tạo repo `ai-engineer-journey` trên GitHub, mỗi project là một thư mục con.
- [ ] Ngày 2: Ôn Python: type hints, `dataclass`, list/dict comprehension, xử lý exception. Viết script đọc file JSON và in thống kê.
- [ ] Ngày 3: Gọi HTTP API bằng `httpx`, đọc biến môi trường từ file `.env`. Viết script gọi một API công khai bất kỳ.
- [ ] Ngày 4: `async`/`await`: gọi 10 request song song, so sánh thời gian với gọi tuần tự.
- [ ] Ngày 4b (thêm ngày 12/12/2026): Python cơ bản, buổi 1 - kiểu dữ liệu và cấu trúc dữ liệu. `str`, `int`, `float`, `bool`, `None`, `list`, `dict`, f-string. Đọc JSON thành `dict`/`list` rồi lấy dữ liệu lồng nhau. Bài tập: gọi `GET /product` của mockapi, tính tổng giá và tìm sản phẩm hết hàng (`quantity` bằng 0).
- [ ] Ngày 4c: Python cơ bản, buổi 2 - hàm và module. `def`, tham số và giá trị trả về, `import`, `if __name__ == "__main__"`, type hints, vòng lặp, comprehension, `sorted` với `lambda`. Bài tập: tách các script `practice/01` đến `04` thành các hàm `get_products`, `create_product`, `update_product`, `delete_product` trong một file.
- [ ] Ngày 4d: Python cơ bản, buổi 3 - lỗi và class. `try/except`, `raise`, `class`, `dataclass`, `async def`/`await` nhìn lại bằng ngôn ngữ đã học. Bài tập: viết `class ProductClient` bọc 4 hàm trên, tự bắt lỗi `404`. Tự gõ lại `practice/05_async_coffee.py` không nhìn bản mẫu.
- [ ] Ngày 5: FastAPI + Pydantic: CRUD ghi chú, lưu SQLite, xem Swagger UI ở `/docs`.
- [ ] Ngày 6: Viết 3-5 test bằng `pytest` cho API, thêm `ruff` để lint.
- [ ] Ngày 7: Ôn tập, viết README.

**Xong khi:** API chạy được, có test pass, code đã lên GitHub.

**Điều chỉnh ngày 12/12/2026:** thêm 3 buổi Python cơ bản (Ngày 4b, 4c, 4d, mỗi buổi 1,5-2 giờ) trước Ngày 5, vì phần lớn lỗi và chỗ khó hiểu ở Ngày 2-3 đến từ nền Python còn mỏng. Từ Ngày 5 trở đi, mọi mốc của Tuần 0 lùi 3 ngày. Ngày 7 (ôn tập) có thể gộp vào buổi cuối nếu muốn bù thời gian. Các Tuần 1-12 giữ nguyên nội dung, chỉ dời lịch tương ứng.

**Node roadmap.sh liên quan:** phần giới thiệu về vai trò AI Engineer, AI vs AGI.

## Project 1 (Tuần 1-2): CLI Chat Assistant

Một chatbot chạy trong terminal, nhớ hội thoại và biết mỗi phiên tốn bao nhiêu tiền. Đây là nền để hiểu LLM thực sự nhận và trả về gì.

**Node roadmap.sh:** Pre-trained Models, OpenAI/Claude API, Prompt Engineering, Token, Context Window, Temperature.

**Tuần 1**

- [ ] Ngày 1: Lấy API key, gọi model lần đầu, in toàn bộ response để xem cấu trúc (content, usage, stop reason).
- [ ] Ngày 2: Vòng lặp chat: nhập câu hỏi, gửi kèm lịch sử hội thoại, in câu trả lời.
- [ ] Ngày 3: Stream response từng đoạn ra màn hình thay vì chờ cả câu.
- [ ] Ngày 4: System prompt: tạo 3 "persona" (gia sư, reviewer code, người dịch). Thử cùng một câu hỏi với cả 3 và ghi lại khác biệt.
- [ ] Ngày 5: Đếm token và tính chi phí sau mỗi lượt, dựa trên bảng giá của provider.
- [ ] Ngày 6: Thử temperature 0, 0.5 và 1 trên cùng một prompt 5 lần. Ghi lại độ ổn định của câu trả lời.
- [ ] Ngày 7: Ôn tập.

**Tuần 2**

- [ ] Ngày 1: Quản lý context window: khi lịch sử gần đầy thì cắt tin nhắn cũ.
- [ ] Ngày 2: Thay cách cắt bằng tóm tắt: nhờ model tóm tắt phần hội thoại cũ rồi giữ bản tóm tắt.
- [ ] Ngày 3: Lưu và mở lại phiên chat từ file JSON.
- [ ] Ngày 4: Xử lý lỗi: rate limit, timeout, mất mạng. Thêm retry với exponential backoff.
- [ ] Ngày 5: Tách phần gọi model ra một interface riêng để sau này đổi provider hoặc model local dễ dàng.
- [ ] Ngày 6: Đọc về prompt injection và thử tự tấn công chatbot của mình. Ghi lại điều gì xảy ra.
- [ ] Ngày 7: Ôn tập, README.

**Xong khi:** chat liên tục 50 lượt không lỗi, biết chính xác chi phí mỗi phiên, đổi provider chỉ cần sửa một chỗ.

## Project 2 (Tuần 3): Data Extractor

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

## Project 3 (Tuần 4-5): RAG hỏi đáp tài liệu

Hệ thống hỏi đáp trên tài liệu của chính bạn, luôn trích dẫn nguồn. Toàn bộ pipeline tự viết bằng code thuần, không dùng LangChain hay LlamaIndex.

**Node roadmap.sh:** Embeddings, Vector Databases, RAG, Semantic Search, Chunking.

**Tuần 4**

- [ ] Ngày 1: Chọn bộ tài liệu 20-50 file (tài liệu học, docs công việc, ghi chú). Viết code đọc PDF và Markdown ra text sạch.
- [ ] Ngày 2: Chunking: cắt theo số ký tự có overlap, rồi cắt theo heading. In ra vài chunk để xem bằng mắt.
- [ ] Ngày 3: Tạo embedding cho từng chunk. Tự tính cosine similarity bằng numpy để hiểu search hoạt động thế nào.
- [ ] Ngày 4: Chuyển sang vector database (pgvector hoặc Chroma). So sánh kết quả với bản numpy.
- [ ] Ngày 5: Ghép retrieval với LLM: lấy top-k chunk, đưa vào prompt, trả lời kèm trích dẫn file và đoạn.
- [ ] Ngày 6: Xử lý khi tài liệu không có thông tin: hệ thống phải trả lời "không tìm thấy" thay vì bịa.
- [ ] Ngày 7: Ôn tập.

**Tuần 5**

- [ ] Ngày 1: Lưu metadata (tên file, trang, ngày) và cho phép lọc theo metadata khi search.
- [ ] Ngày 2: Hybrid search: kết hợp tìm theo từ khóa (BM25) với tìm theo embedding.
- [ ] Ngày 3: Thêm reranking cho top-k kết quả trước khi đưa vào prompt.
- [ ] Ngày 4: Query rewriting: nhờ model viết lại câu hỏi mơ hồ trước khi search.
- [ ] Ngày 5: Cập nhật tài liệu: thêm, sửa, xóa file mà không phải tạo lại toàn bộ embedding.
- [ ] Ngày 6: Bọc pipeline thành API bằng FastAPI: `/ingest` và `/ask`.
- [ ] Ngày 7: Ôn tập, README có sơ đồ pipeline.

**Xong khi:** mọi câu trả lời đều chỉ ra đoạn tài liệu gốc, câu hỏi ngoài tài liệu được trả lời "không tìm thấy".

## Project 4 (Tuần 6): Bộ Eval cho RAG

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

## Project 5 (Tuần 7-8): Agent có tools

Một agent tự chọn và gọi tool để hoàn thành tác vụ nhiều bước. Tuần 7 tự viết agent loop, tuần 8 mới dùng MCP và framework để so sánh.

**Node roadmap.sh:** AI Agents, Function Calling, ReAct Prompting, Model Context Protocol (MCP), LangChain/LangGraph.

**Tuần 7**

- [ ] Ngày 1: Định nghĩa 1 tool đơn giản (máy tính hoặc xem giờ). Cho model gọi tool, code thực thi và trả kết quả về.
- [ ] Ngày 2: Tự viết agent loop: gọi model, nếu có tool call thì thực thi rồi lặp lại, dừng khi model trả lời xong. Giới hạn số vòng lặp tối đa.
- [ ] Ngày 3: Thêm tool đọc và ghi file, giới hạn trong một thư mục sandbox.
- [ ] Ngày 4: Thêm tool tìm kiếm web và tool truy vấn RAG của Project 3.
- [ ] Ngày 5: Log từng bước agent làm (tool nào, input gì, kết quả gì) ra file để trace lại được.
- [ ] Ngày 6: Xử lý khi tool lỗi: trả lỗi về cho model để nó tự thử cách khác. Thêm bước hỏi xác nhận trước khi agent ghi hoặc xóa file.
- [ ] Ngày 7: Ôn tập.

**Tuần 8**

- [ ] Ngày 1: Viết 10 tác vụ nhiều bước làm bộ test cho agent (ví dụ: "tìm 3 bài viết về X, tóm tắt, lưu vào file"). Chạy và ghi lại tất cả lần fail.
- [ ] Ngày 2: Đọc về MCP. Viết một MCP server nhỏ cung cấp tool RAG của bạn.
- [ ] Ngày 3: Kết nối MCP server đó với một client có sẵn (ví dụ Claude Desktop hoặc Claude Code) và với agent của bạn.
- [ ] Ngày 4: Viết lại agent bằng một framework (LangGraph hoặc một Agent SDK). So sánh số dòng code, độ dễ debug và kết quả trên 10 tác vụ.
- [ ] Ngày 5: Sửa prompt và mô tả tool cho các tác vụ còn fail, chạy lại bộ 10 tác vụ.
- [ ] Ngày 6: Thử tấn công agent bằng prompt injection giấu trong nội dung web hoặc file. Ghi lại agent phản ứng thế nào và cách giảm rủi ro.
- [ ] Ngày 7: Ôn tập, README.

**Xong khi:** agent hoàn thành được phần lớn 10 tác vụ, bạn trace được từng bước và giải thích được vì sao các tác vụ còn lại fail.

## Project 6 (Tuần 9): Local model

Chạy model open-source trên máy mình và dùng bộ eval của Project 4 để biết khi nào local đủ tốt, khi nào cần API.

**Node roadmap.sh:** Open Source Models, Hugging Face, Ollama, Transformers, Quantization.

- [ ] Ngày 1: Cài Ollama, chạy một model nhỏ phù hợp với RAM/GPU của máy. Gọi nó qua API local.
- [ ] Ngày 2: Cắm model local vào interface đã tách ở Project 1. Cho Project 3 chạy được với cả API và local.
- [ ] Ngày 3: Dùng một embedding model open-source từ Hugging Face thay cho embedding API.
- [ ] Ngày 4: Chạy bộ eval Project 4 với cả hai lựa chọn. Ghi bảng so sánh chất lượng, tốc độ và chi phí.
- [ ] Ngày 5: Đọc về quantization. Thử 2 mức quantization của cùng một model và so sánh bằng eval.
- [ ] Ngày 6: Viết kết luận: với bài toán của bạn, chọn local hay API và vì sao.
- [ ] Ngày 7: Ôn tập.

**Xong khi:** có bảng so sánh local và API bằng số liệu eval, đổi qua lại chỉ bằng một dòng config.

## Project 7 (Tuần 10-12): Capstone - Trợ lý học tập

Gộp các project trước thành một app thật có link public: nạp tài liệu, hỏi đáp có nguồn, agent tạo quiz và tóm tắt. Đây là project chính trong portfolio của bạn. Nếu bạn có ý tưởng app khác giải quyết vấn đề thật của mình, hãy thay ý tưởng nhưng giữ nguyên các bước.

**Node roadmap.sh:** toàn bộ các node đã học, cộng thêm (ngoài roadmap) Observability, Deployment, Security.

**Tuần 10: Backend và UI**

- [ ] Ngày 1: Viết một trang mô tả: người dùng là ai, 3 tính năng chính, sơ đồ kiến trúc. Tạo repo riêng.
- [ ] Ngày 2: Backend FastAPI: gộp RAG (Project 3) và agent (Project 5) thành các endpoint.
- [ ] Ngày 3: Database lưu người dùng, tài liệu và lịch sử chat (PostgreSQL + pgvector).
- [ ] Ngày 4: UI đơn giản (Streamlit nếu muốn nhanh, Next.js nếu muốn học thêm frontend): upload file, chat, xem nguồn.
- [ ] Ngày 5: Tính năng tạo quiz từ tài liệu, dùng structured output của Project 2.
- [ ] Ngày 6: Auth cơ bản, mỗi người chỉ thấy tài liệu của mình.
- [ ] Ngày 7: Ôn tập.

**Tuần 11: Chất lượng và độ tin cậy**

- [ ] Ngày 1: Thêm tracing (Langfuse hoặc tự log): mỗi request ghi prompt, response, token, latency, chi phí.
- [ ] Ngày 2: Dashboard đơn giản xem chi phí và latency theo ngày.
- [ ] Ngày 3: Đưa bộ eval Project 4 vào CI (GitHub Actions): mỗi lần đổi prompt thì tự chạy và báo điểm.
- [ ] Ngày 4: Guardrails: chặn prompt injection cơ bản, giới hạn độ dài input, rate limit theo người dùng.
- [ ] Ngày 5: Giảm chi phí: cache câu trả lời lặp lại, dùng model nhỏ cho việc đơn giản. Đo lại chi phí trước và sau.
- [ ] Ngày 6: Viết test cho các endpoint chính.
- [ ] Ngày 7: Ôn tập.

**Tuần 12: Deploy và portfolio**

- [ ] Ngày 1: Dockerize backend và database bằng Docker Compose, chạy được bằng một lệnh.
- [ ] Ngày 2: Deploy lên cloud (Railway, Render, Fly.io hoặc một VPS). Quản lý API key bằng biến môi trường, không commit lên Git.
- [ ] Ngày 3: Cho 3-5 người dùng thử, ghi lại lỗi và góp ý.
- [ ] Ngày 4: Sửa các lỗi quan trọng nhất từ góp ý, chạy lại eval.
- [ ] Ngày 5: README hoàn chỉnh: demo GIF, sơ đồ kiến trúc, bảng eval, chi phí trung bình mỗi request, những quyết định kỹ thuật và lý do.
- [ ] Ngày 6: Viết một bài blog hoặc bài LinkedIn về điều học được nhiều nhất trong 12 tuần.
- [ ] Ngày 7: Tổng kết, đánh dấu checklist kỹ năng bên dưới, chọn hướng học tiếp.

**Xong khi:** có link demo public người khác dùng được, eval chạy tự động trong CI, README đủ để nhà tuyển dụng hiểu bạn đã làm gì trong 5 phút.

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

## Checklist kỹ năng sau 12 tuần

Tự đánh dấu khi bạn giải thích được cho người khác và có code chứng minh.

- [ ] Giải thích được token, context window, temperature và vì sao model hallucinate.
- [ ] Gọi LLM API có streaming, retry và đếm chi phí.
- [ ] Viết prompt có cấu trúc và đo được prompt nào tốt hơn.
- [ ] Lấy structured output đúng schema, có validation.
- [ ] Tự viết RAG từ đầu: chunking, embedding, vector search, reranking.
- [ ] Xây bộ eval cho retrieval và answer, biết khi nào LLM-as-judge không đáng tin.
- [ ] Tự viết agent loop có tool calling, giới hạn vòng lặp và trace được từng bước.
- [ ] Viết được MCP server.
- [ ] Chạy model local và so sánh với API bằng số liệu.
- [ ] Biết các rủi ro bảo mật chính (prompt injection, lộ dữ liệu) và cách giảm.
- [ ] Deploy app AI có tracing, theo dõi chi phí và eval trong CI.

## Tài nguyên

- [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer): bản đồ kiến thức, tra theo node khi project cần.
- Tài liệu chính thức của provider bạn chọn ([Claude docs](https://docs.claude.com) hoặc [OpenAI docs](https://platform.openai.com/docs)): đọc phần prompt engineering, tool use, structured output.
- [Model Context Protocol](https://modelcontextprotocol.io): tài liệu cho Project 5.
- [Ollama](https://ollama.com) và [Hugging Face](https://huggingface.co): model open-source cho Project 6.
- [FastAPI docs](https://fastapi.tiangolo.com): backend cho Tuần 0 và Project 7.

Trước khi dùng, hãy kiểm tra lại phần giới hạn miễn phí và bảng giá hiện tại của từng dịch vụ, vì chúng thay đổi thường xuyên.
