# Lộ trình tự học AI theo module

Ngày soạn: 15/12/2026

Thay cho lộ trình 24 tuần trước đó (còn trong lịch sử Git, commit `de0c0fa`). Lộ trình cũ đi vào phần nâng cao quá sớm trong khi nền Python còn mỏng, nên được thay bằng lộ trình chia theo module, mỗi bài một khái niệm.

## Tổng quan

**Mục tiêu:** đi hết 10 module, học đủ cả lớp chính lẫn các chủ đề phụ của mọi hướng nghề (phân tích dữ liệu, kỹ sư dữ liệu, khoa học dữ liệu, ML, AI Engineer, nghiên cứu), nắm chắc từng khái niệm nhỏ trước khi sang khái niệm tiếp theo. Mỗi module kết thúc bằng project có code trên GitHub và một bài ghi chú tự viết.

**Nguyên tắc:**

- **Không đặt giờ, không đặt hạn.** Tiến độ đo bằng mục "Xong khi" của từng bài, không đo bằng số ngày. Bài nào chưa đạt thì làm lại, không chuyển bài.
- **Mỗi bài một khái niệm.** Một chủ đề lớn được tách thành nhiều bài nhỏ. Bài nào thấy to quá thì tách tiếp.
- **Tự gõ, không copy.** Ví dụ trong tài liệu phải gõ lại bằng tay và chạy được trước khi làm bài tập.
- **Bám tương đối, không bám cứng.** Giữ thứ tự và tinh thần của các nguồn tham khảo ở cuối file, nhưng được thêm bài nền khi thấy thiếu. Mỗi chỗ thêm hoặc đổi thứ tự đều ghi rõ lý do.
- **Kẹt thì thu nhỏ.** Kẹt lâu ở một bài thì ghi vào nhật ký mục "Còn chưa hiểu", làm một phiên bản nhỏ hơn của bài tập, rồi quay lại sau.

**Nhãn hướng nghề.** Ngoài lớp chính, mỗi module có các chủ đề phụ. Mỗi chủ đề phụ có nhãn cho biết nó gần với nghề nào. Lộ trình học hết, nhãn chỉ để biết mình đang học kiến thức của nghề nào.

| Nhãn | Ý nghĩa |
| --- | --- |
| `ALL` | Mọi hướng đều cần |
| `PythonBeginner` | Luyện thêm cho người mới: dùng thư viện có sẵn trước, hiểu cơ chế sau |
| `DA` | Data Analyst - phân tích dữ liệu, dashboard, báo cáo |
| `DE` | Data Engineer - pipeline, kho dữ liệu, xử lý dữ liệu lớn |
| `DS` | Data Scientist - thống kê, mô hình, rút insight |
| `ML`, `MLE` | Machine Learning Engineer - huấn luyện và đưa model vào sản phẩm |
| `AIE` | AI Engineer - xây ứng dụng dựa trên model có sẵn, LLM, agent |
| `RD` | Research - chủ đề nghiên cứu, gần với đọc paper |
| `MLOps` | Vận hành model: deploy, theo dõi, CI/CD |

Chỉ có 2 thứ không đưa vào lộ trình: các buổi trong nguồn tham khảo chưa có nội dung (ghi "To Be Determined"), và chương trình nghiên cứu nội bộ của khóa học gốc.

**Vòng lặp của một module:**

```
Lớp chính (bài nhỏ) -> Bài tập tổng hợp -> Chủ đề phụ -> Project -> Tự kiểm tra -> Review (README + ghi chú)
```

**Nhịp một buổi học:**

1. Đọc phần "Đọc" của bài.
2. Gõ lại các ví dụ, sửa vài chỗ để xem kết quả thay đổi ra sao.
3. Làm bài tập.
4. Ghi nhật ký theo mẫu ở cuối tài liệu và commit.

**Cấu trúc thư mục:** mỗi module một thư mục, ví dụ `module-01-python/`. Mỗi bài là một file trong `lessons/`, đặt tên theo mã bài (`1_02_if_else.py`). Thư mục `week-00-foundations/` giữ nguyên làm kho bài cũ.

## Module 0: Công cụ và làm quen (đã xong phần lớn)

Phần lớn đã làm ở Tuần 0 cũ, xem [journal/2026-12-12.md](../../journal/2026-12-12.md).

- [x] Cài Python, `uv`, Git, VS Code. Repo trên GitHub.
- [x] Đọc file JSON và in thống kê (`order_stats.py`).
- [x] Gọi HTTP API bằng `httpx`, đọc `.env` (`github_stats.py`), CRUD với mockapi (`practice/01` đến `04`).
- [x] Tìm hiểu sơ lược vai trò AI Engineer.
- [ ] Đọc lại `git diff --staged` trước mỗi commit cho thành thói quen.

**Hoãn lại:** `async`/`await` (`practice/05`, `06`) chưa cần ở Module 1. Quay lại ở Module 5, khi học FastAPI và deploy.

## Module 1: Python cơ bản và cấu trúc dữ liệu

Module gồm 6 chủ đề chính: điều kiện, chuỗi và vòng lặp, list, dictionary, OOP, graph và tree. Lộ trình tách thành 24 bài nhỏ và thêm 2 phần nền bạn đang thiếu: **hàm** (phần C) và **lỗi, file, module** (phần E). Phần E cũng là chỗ giải thích những thứ bạn thấy khó theo dõi ở Tuần 0 như `.env`, tách module, `Settings`.

Toán bắt đầu từ Module 2, nên Module 1 chỉ có Python.

**Đọc chung cho cả module:** [Python Tutorial chính thức](https://docs.python.org/3/tutorial/) (có thể dùng bản dịch hoặc nguồn khác dễ hiểu hơn, miễn là cùng khái niệm).

Mỗi bài có 3 mức bài tập: **(a)** làm theo ví dụ, **(b)** tự làm, **(c)** thử thách, không bắt buộc.

### Phần A: Biến, kiểu dữ liệu và điều kiện

**Bài 1.1 - Biến và kiểu dữ liệu cơ bản**

- Học: biến, `int`, `float`, `str`, `bool`, `None`, `type()`, ép kiểu `int("5")`, toán tử `+ - * / // % **`, `print`, `input`, f-string.
- Đọc: [An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html).
- Bài tập: (a) nhập tên và năm sinh, in "Xin chào <tên>, bạn <tuổi> tuổi". (b) nhập cân nặng, chiều cao, in chỉ số BMI làm tròn 1 chữ số. (c) nhập số giây, in ra dạng `giờ:phút:giây`.
- Xong khi: giải thích được vì sao `input()` trả về chuỗi và `"5" + "5"` ra `"55"`.

**Bài 1.2 - Điều kiện `if/elif/else`**

- Học: toán tử so sánh, `and`/`or`/`not`, `if/elif/else`, điều kiện lồng nhau, giá trị "truthy" và "falsy" (`0`, `""`, `None`, `[]` được coi là `False`).
- Đọc: [if Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements).
- Bài tập: (a) phân loại BMI ở Bài 1.1 thành gầy, bình thường, thừa cân. (b) nhập điểm 0-10, in xếp loại, báo lỗi nếu điểm ngoài khoảng. (c) kiểm tra một năm có phải năm nhuận không.
- Xong khi: tự viết được chuỗi `if/elif/else` có điều kiện kết hợp mà không nhìn mẫu.

**Bài 1.3 - Mini-app: chatbot theo luật, phiên bản 1**

- Mục tiêu: ghép Bài 1.1 và 1.2 thành chatbot đầu tiên.
- Bài tập: (b) nhập một câu, chatbot trả lời theo từ khóa: có "xin chào" thì chào lại, có "giờ" thì báo chưa biết xem giờ, không khớp thì nói "Mình chưa hiểu". Dùng toán tử `in` để kiểm tra từ khóa.
- Xong khi: chatbot trả lời đúng ít nhất 5 loại câu khác nhau.

### Phần B: Vòng lặp và chuỗi

**Bài 1.4 - Vòng lặp `while`**

- Học: `while`, điều kiện dừng, `break`, `continue`, vòng lặp vô hạn và cách thoát.
- Đọc: [while trong Tutorial](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming) và [break and continue](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements).
- Bài tập: (a) chatbot ở Bài 1.3 chạy liên tục đến khi người dùng gõ "bye". (b) trò đoán số: máy chọn số ngẫu nhiên 1-100 (`random.randint`), báo "cao hơn" hoặc "thấp hơn", đếm số lần đoán.
- Xong khi: giải thích được chương trình dừng ở đâu và vì sao.

**Bài 1.5 - Vòng lặp `for` và `range`**

- Học: `for` trên chuỗi và `range()`, `range(start, stop, step)`, vòng lặp lồng nhau, khi nào dùng `for` thay vì `while`.
- Đọc: [for Statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements), [range()](https://docs.python.org/3/tutorial/controlflow.html#the-range-function).
- Bài tập: (a) in bảng cửu chương 2-9. (b) tính tổng các số chẵn từ 1 đến n. (c) in tam giác sao `*` có n dòng.
- Xong khi: chuyển được một vòng `while` đếm số sang `for` và ngược lại.

**Bài 1.6 - Chuỗi (`str`)**

- Học: index, index âm, slicing `s[a:b:c]`, `len`, chuỗi không sửa được (immutable), các method `lower`, `upper`, `strip`, `split`, `join`, `replace`, `startswith`, `find`, `count`.
- Đọc: [Text](https://docs.python.org/3/tutorial/introduction.html#text), [String Methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Bài tập: (a) đảo ngược một chuỗi bằng slicing. (b) kiểm tra chuỗi đối xứng, bỏ qua hoa thường và dấu cách. (c) đếm số nguyên âm trong câu.
- Xong khi: biết `s.lower()` trả về chuỗi mới chứ không sửa `s`.

**Bài 1.7 - Mini-app: tiền xử lý văn bản**

- Mục tiêu: đây là bước đầu tiên của mọi hệ thống xử lý ngôn ngữ, kể cả RAG ở Module 9.
- Bài tập: (b) viết đoạn code nhận một câu bất kỳ, chuyển về chữ thường, bỏ dấu câu, bỏ khoảng trắng thừa, tách thành danh sách từ, in số từ. (c) bỏ các từ dừng ("là", "và", "của"...) khỏi kết quả.
- Xong khi: chạy đúng với 5 câu "bẩn" do bạn tự nghĩ ra.

### Phần C: Hàm

**Bài 1.8 - Hàm cơ bản**

- Học: `def`, tham số, `return`, khác nhau giữa `print` và `return`, hàm không có `return` trả về `None`, tham số mặc định, gọi hàm bằng tên tham số.
- Đọc: [Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions), [More on Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions) (đọc đến hết phần keyword arguments).
- Bài tập: (a) viết `tinh_bmi(can_nang, chieu_cao)` trả về số. (b) viết `xep_loai_bmi(bmi)` trả về chuỗi, rồi dùng 2 hàm này thay cho code Bài 1.2. (c) viết `lam_sach_cau(cau)` từ Bài 1.7.
- Xong khi: giải thích được vì sao `x = print(5)` làm `x` thành `None`.

**Bài 1.9 - Phạm vi biến và type hints**

- Học: biến cục bộ và biến toàn cục, vì sao không nên sửa biến toàn cục trong hàm, type hints `def f(x: int) -> str`, docstring.
- Đọc: [Function Annotations](https://docs.python.org/3/tutorial/controlflow.html#function-annotations), [Documentation Strings](https://docs.python.org/3/tutorial/controlflow.html#documentation-strings).
- Bài tập: (b) viết lại chatbot ở Bài 1.4 thành các hàm: `doc_cau()`, `tra_loi(cau) -> str`, `main()`. Thêm type hints cho tất cả.
- Xong khi: chatbot không còn đoạn code nào nằm ngoài hàm, trừ dòng gọi `main()`.

### Phần D: Cấu trúc dữ liệu

**Bài 1.10 - List**

- Học: tạo list, index, slicing, `append`, `insert`, `remove`, `pop`, `in`, `len`, `sorted` và `list.sort()`, list lồng nhau, list sửa được (mutable) và hệ quả khi hai biến cùng trỏ vào một list.
- Đọc: [Lists](https://docs.python.org/3/tutorial/introduction.html#lists), [More on Lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists).
- Bài tập: (a) quản lý danh sách việc cần làm: thêm, xóa, in. (b) tìm số lớn nhất, nhỏ nhất, trung bình của một list mà không dùng `max`, `min`, `sum`. (c) gộp 2 list đã sắp xếp thành 1 list sắp xếp.
- Xong khi: giải thích được vì sao `b = a` rồi `b.append(1)` làm `a` thay đổi theo.

**Bài 1.11 - Mini-app: làm sạch dữ liệu**

- Mục tiêu: áp dụng list vào việc làm sạch dữ liệu, bước đầu tiên của mọi bài toán dữ liệu.
- Bài tập: (b) cho list điểm thi lẫn dữ liệu lỗi `[8, None, "7", -1, 9.5, "", 12, 8]`. Viết hàm trả về list chỉ chứa điểm hợp lệ (số từ 0 đến 10), chuyển chuỗi số thành số, bỏ phần tử trùng nhưng giữ thứ tự.
- Xong khi: in được list sạch và số phần tử đã bị loại theo từng lý do.

**Bài 1.12 - List comprehension**

- Học: `[bieu_thuc for x in ds]`, có điều kiện `if`, so sánh với vòng `for` thường. Chỉ dùng khi nó dễ đọc hơn vòng `for`.
- Đọc: [List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions).
- Bài tập: (a) viết lại 3 vòng `for` ở các bài trước thành comprehension. (b) từ list câu, tạo list độ dài từng câu.
- Xong khi: chuyển qua lại được giữa vòng `for` và comprehension.

**Bài 1.13 - Tuple và set**

- Học: tuple (không sửa được, dùng cho dữ liệu cố định như tọa độ), unpacking `a, b = b, a`, set (không trùng, không thứ tự), phép hợp, giao, hiệu.
- Đọc: [Tuples and Sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences), [Sets](https://docs.python.org/3/tutorial/datastructures.html#sets).
- Bài tập: (b) cho 2 danh sách học viên của 2 lớp, in người học cả hai lớp, người chỉ học lớp A. (c) làm lại phần bỏ trùng ở Bài 1.11 bằng set và giải thích vì sao thứ tự bị mất.
- Xong khi: chọn đúng list, tuple hay set cho 3 tình huống tự nghĩ ra.

**Bài 1.14 - Dictionary**

- Học: key và value, `d[key]` và `d.get(key, mac_dinh)`, thêm, sửa, xóa, duyệt bằng `items()`, `keys()`, `values()`, key phải là kiểu không sửa được.
- Đọc: [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries), [Looping Techniques](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques).
- Bài tập: (a) danh bạ: thêm, tìm, xóa số điện thoại theo tên. (b) chatbot: chuyển các cặp từ khóa và câu trả lời ở Bài 1.9 vào một dict thay cho chuỗi `if/elif`.
- Xong khi: giải thích được khi nào `d[key]` báo `KeyError` còn `d.get(key)` thì không.

**Bài 1.15 - Mini-app: histogram tần suất từ**

- Mục tiêu: dùng dict để đếm, kỹ thuật lặp lại rất nhiều lần ở các module sau.
- Bài tập: (b) dùng hàm làm sạch ở Bài 1.8, đếm số lần xuất hiện của từng từ trong một đoạn văn, in top 10 từ, mỗi từ kèm một thanh `*` dài theo số lần. Dùng `sorted` với `key=`. (c) làm lại bằng `collections.Counter` và so sánh.
- Xong khi: tự viết được phần đếm bằng dict mà không nhìn mẫu.

**Bài 1.16 - Dữ liệu lồng nhau và JSON**

- Học: list chứa dict, dict chứa list, truy cập nhiều tầng `data["orders"][0]["items"]`, module `json` (`json.load`, `json.dumps`), JSON đổi sang kiểu Python nào.
- Đọc: [json](https://docs.python.org/3/library/json.html) (chỉ phần ví dụ đầu trang).
- Bài tập: (b) tự viết lại `order_stats.py` từ đầu, không mở bản cũ: đọc `week-00-foundations/data/orders.json`, nhóm đơn theo khách hàng, in top 3 khách có tổng tiền cao nhất. (c) gọi `GET` sản phẩm trên mockapi, tính tổng giá và tìm sản phẩm hết hàng.
- Xong khi: bản tự viết chạy đúng, rồi mới mở bản cũ ra so sánh.

**Bài 1.17 - Bài tập tổng hợp: gợi ý từ**

- Mục tiêu: ghép chuỗi, list, dict và hàm vào một chương trình.
- Bài tập: (b) từ một đoạn văn bản dài, xây dict đếm tần suất từ. Người dùng gõ vài chữ cái đầu, chương trình gợi ý 3 từ bắt đầu bằng chữ đó, xếp theo tần suất. (c) khi gõ sai chính tả, gợi ý từ gần giống nhất bằng cách đếm số ký tự khác nhau.
- Xong khi: chương trình chạy trong vòng lặp như chatbot, gõ "bye" để thoát.

### Phần E: Lỗi, file và module

**Bài 1.18 - Xử lý lỗi**

- Học: đọc traceback từ dưới lên, các lỗi hay gặp (`TypeError`, `ValueError`, `KeyError`, `IndexError`, `FileNotFoundError`), `try/except/else/finally`, `raise`, chỉ bắt đúng loại lỗi cần bắt.
- Đọc: [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) (đến hết phần "Raising Exceptions").
- Bài tập: (a) Bài 1.2 nhập chữ thay vì số thì báo lỗi và hỏi lại, không crash. (b) đọc `week-00-foundations/data/broken.json` mà chương trình không crash, in rõ lỗi ở đâu.
- Xong khi: giải thích được vì sao `except:` trống là thói quen xấu.

**Bài 1.19 - File, đường dẫn và module**

- Học: `pathlib.Path`, đọc ghi file văn bản bằng `with open(...)`, `import` và `from ... import`, tự tách code thành nhiều file, `if __name__ == "__main__":` dùng để làm gì.
- Đọc: [Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files), [Modules](https://docs.python.org/3/tutorial/modules.html) (đến hết phần "Executing modules as scripts").
- Bài tập: (b) tách chương trình gợi ý từ ở Bài 1.17 thành 3 file: `text_utils.py` (làm sạch), `suggest.py` (đếm và gợi ý), `main.py` (vòng lặp). Đọc văn bản nguồn từ file `.txt`. (c) mở `week-00-foundations/src/` và tự giải thích vì sao code ở đó được tách thành `settings.py`, `github_client.py`, `github_stats.py`.
- Xong khi: phần (c) viết được thành 3-5 câu trong nhật ký. Đây là câu "chưa thấy rõ mục đích của từng lớp" ở nhật ký 12/12.

### Phần F: Lập trình hướng đối tượng

**Bài 1.20 - Class và object**

- Học: `class`, `__init__`, `self`, thuộc tính, method, tạo nhiều object từ một class, `__str__`.
- Đọc: [Classes](https://docs.python.org/3/tutorial/classes.html), đọc phần 9.3 "A First Look at Classes".
- Bài tập: (a) class `TaiKhoan` có `nap`, `rut`, `xem_so_du`, rút quá số dư thì `raise ValueError`. (b) class `ChatBot` gói dict luật và hàm `tra_loi` của Bài 1.14.
- Xong khi: giải thích được `self` là gì bằng lời của mình.

**Bài 1.21 - Kế thừa và `dataclass`**

- Học: kế thừa, ghi đè method, `super()`, `@dataclass` giúp bớt viết `__init__`.
- Đọc: [Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance), [dataclasses](https://docs.python.org/3/library/dataclasses.html) (chỉ ví dụ đầu trang).
- Bài tập: (a) class `Shape` có `area()`, lớp con `Circle`, `Rectangle`. (b) `@dataclass Product`, viết hàm chuyển dict từ mockapi thành `Product`. (c) class `ProductClient` bọc 4 thao tác CRUD ở `practice/01` đến `04`.
- Xong khi: tự viết được một `dataclass` và một class kế thừa mà không nhìn mẫu.

### Phần G: Stack, queue, tree, graph

**Bài 1.22 - Stack và queue**

- Học: stack (vào sau ra trước) bằng list, queue (vào trước ra trước) bằng `collections.deque`.
- Đọc: [Using Lists as Stacks](https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-stacks), [Using Lists as Queues](https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-queues).
- Bài tập: (b) kiểm tra dấu ngoặc `()[]{}` trong chuỗi có đóng mở hợp lệ không, dùng stack.
- Xong khi: giải thích được vì sao bài dấu ngoặc cần stack chứ không cần queue.

**Bài 1.23 - Đệ quy và tree**

- Học: hàm đệ quy, điểm dừng, cây biểu diễn bằng class `Node` có list con, duyệt cây bằng đệ quy.
- Bài tập: (a) giai thừa và Fibonacci bằng đệ quy. (b) dựng cây thư mục bằng class `Node`, in ra có thụt lề và đếm số file. (c) duyệt thư mục thật bằng `pathlib` và in cây.
- Xong khi: chỉ ra được điểm dừng của mỗi hàm đệ quy mình viết.

**Bài 1.24 - Graph**

- Học: graph biểu diễn bằng dict (mỗi đỉnh trỏ tới list đỉnh kề), duyệt theo chiều rộng (BFS) dùng queue ở Bài 1.22.
- Bài tập: (b) bản đồ vài trạm xe buýt, tìm đường đi qua ít trạm nhất giữa 2 trạm. (c) thêm kiểm tra 2 trạm có nối với nhau không.
- Xong khi: tự vẽ ra giấy từng bước BFS chạy trên graph của mình.

### Phần H: Project, tự kiểm tra và review

Module 1 kết thúc bằng 2 project, đề bài gần với những gì bạn đã làm.

**Project 1.1 - Đưa công cụ văn bản lên web**

- Dùng Streamlit làm giao diện web cho chatbot (Bài 1.20) hoặc công cụ gợi ý từ (Bài 1.19).
- Có ô nhập, nút gửi, hiển thị kết quả, và histogram từ (Bài 1.15) dưới dạng biểu đồ.
- Xong khi: chạy được bằng `uv run streamlit run app.py`, README có ảnh chụp màn hình.

**Project 1.2 - Phân tích dữ liệu có AI hỗ trợ và tự kiểm chứng**

- Chọn một file dữ liệu nhỏ (CSV hoặc JSON). Nhờ AI viết code phân tích, rồi tự kiểm chứng từng kết quả AI đưa ra bằng code của chính mình (đếm lại, tính lại tay vài dòng).
- Ghi lại chỗ AI sai hoặc chỗ bạn chưa hiểu code AI viết.
- Xong khi: README có bảng "kết quả AI đưa ra" và "kết quả tự kiểm chứng" đặt cạnh nhau.

**Tự kiểm tra cuối module.** Không nhìn tài liệu, tự viết lại:

- [ ] Chatbot theo luật dùng dict, chạy vòng lặp, có hàm và type hints.
- [ ] Đếm tần suất từ và in top 10.
- [ ] Đọc JSON lồng nhau, xử lý được file lỗi.
- [ ] Một `dataclass` và một class có kế thừa.
- [ ] BFS trên một graph nhỏ.

Phần nào chưa viết được thì quay lại đúng bài đó trước khi sang Module 2.

**Review**

- [ ] README cho thư mục `module-01-python/`: liệt kê bài đã làm và 2 project.
- [ ] Một bài ghi chú tự viết: 5 khái niệm Python mình từng hiểu sai và bây giờ hiểu thế nào.

**Chủ đề phụ của Module 1.** Học sau khi xong lớp chính (Phần A-G). Mỗi chủ đề sẽ được tách thành bài nhỏ khi bắt đầu học.

- Hiểu dữ liệu `ALL`: dữ liệu bảng và chuỗi thời gian; dữ liệu ảnh và video; dữ liệu văn bản và âm thanh.
- SQL `DA/DE/DS`: SQL cơ bản với PostgreSQL; trích xuất dữ liệu bằng SQL; làm sạch dữ liệu bằng SQL.
- Kỹ năng cho người viết code `ALL`: công cụ làm việc nhóm (Overleaf, Jira, agile và scrum); phương pháp viết code (đặt tên, cấu trúc, style); Git và GitHub.
- Tự học cấu trúc dữ liệu và giải thuật `DS/MLE/RD`: Big-O (phân tích thời gian chạy); vét cạn; đệ quy và hai con trỏ; quy hoạch động.
- Tự học phân tích dữ liệu cơ bản: Excel; Tableau; Power BI.
- Thêm của mình: `pytest` và `ruff`, viết test cho hàm làm sạch văn bản ở Bài 1.8.
- Sau Module 1 có thể làm sản phẩm mở rộng SP1 (CLI Chat Assistant).
- Cuộc thi (không bắt buộc): HCMC AI Challenge.

## Module 2-10: khung nội dung

Mỗi module dưới đây liệt kê đủ lớp chính, chủ đề phụ, project và phần tự học. Khi bắt đầu module nào thì tách module đó thành bài nhỏ giống Module 1. Mỗi module có thêm một bài thi tự kiểm tra cuối module và tuần review (README, ghi chú), giống Module 1, nên không ghi lại ở từng module.

### Module 2: Toán nâng cao và lập trình nâng cao

- **Thêm trước module:** Pandas cơ bản (đọc CSV, lọc, nhóm, vẽ biểu đồ), vì project Module 2 và 3 đã cần đến. Phần Pandas ở Module 4 sẽ thành bài ôn và mở rộng.
- Lớp chính: lập trình Numpy, vector và ma trận; đại số tuyến tính và ứng dụng vào AI; K-Means (phân cụm); KNN cho hồi quy và phân loại; xác suất cơ bản và ứng dụng vào AI; thống kê cơ bản và ứng dụng vào AI. Sau mỗi 2 chủ đề có 1 bài tập tổng hợp.
- Luyện Numpy `PythonBeginner`: đại số tuyến tính, xác suất, thống kê bằng Numpy.
- SQL nâng cao `DA/DE/DS`: SQL transformation (aggregation, window function); biến đổi dữ liệu và feature engineering bằng DBT; trực quan hóa và dashboard bằng Tableau.
- Thống kê suy luận `DA/DS/ML`: ước lượng (MLE, MAP); khoảng tin cậy; kiểm định giả thuyết (A/B test).
- Project 2.1: phân khúc khách hàng cho chiến lược marketing bằng học không giám sát.
- Project 2.2: phân tích dữ liệu end-to-end (MySQL, SQL để trích xuất, DBT để biến đổi, dashboard Tableau, giả thuyết và kiểm định thống kê, đề xuất).
- Tự học NoSQL và vector database `DA/DE/DS`: NoSQL với MongoDB; NoSQL nâng cao; project NoSQL.
- Cuộc thi (không bắt buộc): HCMC AI Challenge.

### Module 3: Máy học cơ bản

- Lớp chính: Decision Tree cho bài toán phân loại; Decision Tree cho bài toán dự đoán; cross-validation; Random Forest; AdaBoost; Gradient Boost; XGBoost và LightGBM (thực hành).
- Dùng thuật toán cây như hộp đen `PythonBeginner`: thư viện cho Decision Tree; cho Random Forest và AdaBoost; cho Gradient Boost, XGBoost, LightGBM.
- Explainable AI `ALL`: LIME; ANCHOR; SHAP.
- Dữ liệu chuỗi thời gian `ALL`: khái niệm, aggregation, rolling mean, decomposition; trực quan hóa và phân tích xu hướng; project phân tích năng lượng (PG&E Energy Analytics Challenge 2026).
- Project 3.1: dự báo doanh số và nhu cầu bằng LightGBM và SHAP (kho dữ liệu kiến trúc Medallion, A/B test).
- Project 3.2: phân loại khả năng mắc bệnh tim theo triệu chứng (Boosting, TreeSHAP, Optuna, FastAPI, cross-validation, chọn model).
- Tự học khoa học dữ liệu nâng cao: Isolation Forest; đào sâu XGBoost; đào sâu LightGBM; CatBoost; ARIMA và SARIMA.
- Cuộc thi (không bắt buộc): HCMC AI Challenge.

### Module 4: Nền tảng Deep Learning

- Lớp chính: Linear Regression (loss L1, L2, Huber); từ Linear Regression sang Logistic Regression (phân loại nhị phân); Softmax Regression (phân loại nhiều lớp); PyTorch cho hồi quy và phân loại; MLP cho ảnh; MLP cho văn bản và chuỗi thời gian.
- Python cho phân tích dữ liệu `DA/DS`: làm sạch và biến đổi dữ liệu bằng Pandas; trực quan hóa bằng Pandas và Plotly; project phân tích dữ liệu (SQL trích xuất, Pandas làm sạch, dashboard).
- Data pipeline `DA/DE/DS`: nguồn dữ liệu và ingestion bằng PySpark; kho dữ liệu Snowflake và xử lý bằng PySpark; pipeline và orchestration bằng Airflow (kèm DBT).
- Chủ đề nâng cao `RD/MLE`: so sánh các thuật toán hồi quy tuyến tính và phi tuyến trên bài toán xâm nhập mặn; Genetic Algorithms (tối ưu và hồi quy tuyến tính); vấn đề Gradient Vanishing và cách xử lý.
- Project 4.1: dự đoán chuỗi thời gian bằng DLinear và NLinear.
- Project 4.2: công cụ tối ưu phân bổ hàng hóa cho chuỗi cửa hàng thời trang.
- Cuộc thi (không bắt buộc): Zalo AI Challenge.

### Module 5: Kiến trúc Deep Learning

- Lớp chính: từ MLP sang CNN; huấn luyện CNN và khả năng tổng quát; các kiến trúc CNN nâng cao; CNN1D và RNN cho văn bản; Transformer cho phân loại văn bản; Vision Transformer.
- Project DA/DS trên cloud `DA/DS/DE`: tồn kho (BigQuery, SQL, Power BI); vận hành (Snowflake, dbt, Power BI); tài chính (Redshift, dbt có test, Power BI).
- Simple Deployment `DE/DS/MLE/AIE`: thiết kế hệ thống microservices và Docker; FastAPI cho deploy ML; deploy ML bằng Gradio. **Thêm của mình:** quay lại `async`/`await` đã hoãn ở Module 0.
- Chủ đề nâng cao `RD/MLE`: loss và metric cho hồi quy; LSTM và GRU; loss cho phân loại.
- Project 5.1: phân loại hành động trong video.
- Project 5.2: OCR trích thông tin từ căn cước (YOLOv10 + CNN/Transformer).
- Tự học trực quan hóa dữ liệu ảnh và văn bản: PCA; t-SNE; UMAP.
- Cuộc thi (không bắt buộc): VNPT AI Challenge.

### Module 6: Vượt qua bài toán phân loại đơn giản

- Lớp chính: kết hợp CNN và Transformer (ConvNeXt 1 và 2); Swin Transformer 1 và 2; khởi tạo model nâng cao (transfer learning); optimizer cho mạng nơ-ron; từ phân loại ảnh sang định vị vật thể; từ phân loại văn bản sang POS tagging.
- Project DA/DS `DA/DS`: marketing (BigQuery, Pandas, kiểm định t-test và tỉ lệ, đề xuất); phân khúc hành vi người dùng (Snowflake, feature engineering, KMeans, chiến lược sản phẩm); dự báo doanh số (Redshift, Pandas hoặc PySpark, decomposition, hồi quy hoặc ARIMA).
- MLOps `DE/MLE/AIE`: Data Version Control; Feature Store; project kết hợp Feature Store và DVC.
- Chủ đề nâng cao `RD/MLE`: data augmentation; phân loại đa nhãn; Mixture of Experts.
- Project 6.1: Visual Grounding.
- Project 6.2: Visual QA (đề thi Olympic AI 2025).
- Cuộc thi (không bắt buộc): VNPT AI Challenge.

### Module 7: Deep Learning cho ảnh (Computer Vision)

- Lớp chính: segmentation; khử nhiễu và tăng độ phân giải ảnh; object detection (4 bài).
- AWS `DA/DE/MLOps/DS`: AWS Cloud Practitioner phần 1-3.
- MLOps Pipeline `DE/MLE/AIE`: CI/CD với GitHub Actions và Jenkins; data streaming với Kafka hoặc RabbitMQ và Spark Streaming; hệ thống AI hướng sự kiện.
- Chủ đề chung `DS/MLE/AIE`: phát hiện bất thường; hệ thống gợi ý (2 bài).
- Computer Vision nâng cao `MLE/AIE/RD`: theo dõi vật thể; phân tích ảnh y tế; project phát hiện người từ ảnh drone.
- Project 7.1: hệ thống nhận diện khuôn mặt.
- Project 7.2: đếm xe.
- Tự học chủ đề nâng cao: domain adaptation; học bán giám sát và không giám sát; knowledge distillation.

### Module 8: Deep Learning cho văn bản (NLP)

- Lớp chính: NER cho dữ liệu y tế; trích xuất khía cạnh và phân loại nội dung (kết hợp phân loại văn bản và NER); thu thập dữ liệu (crawling); tóm tắt văn bản; hỏi đáp; sinh văn bản; dịch máy.
- AWS `DA/DE/MLOps/DS`: AWS Cloud Practitioner phần 4-6.
- Chủ đề nâng cao `RD/AIE`: Diffusion Models (2 bài); project Diffusion Models.
- Tối ưu hiệu năng model `DE/MLE/AIE/RD`: knowledge distillation (nén model); quantization; ONNX và TensorRT.
- E2E MLOps `MLE/AIE/DE`: lập lịch và orchestration bằng Airflow; theo dõi và quản lý phiên bản model bằng MLflow; metric bằng Grafana và Prometheus, log bằng Loki.
- Project 8.1: hệ thống sinh lời thoại cho truyện tranh.
- Project 8.2: hệ thống dịch đa ngôn ngữ.
- Tự học Reinforcement Learning: CartPole; Deep Deterministic Policy Gradient; project RL.
- Tự học GenAI: style transfer; GANs; Pix2Pix và CycleGAN.

### Module 9: GenAI và LLM

- Lớp chính: tokenizer (hướng tới GPT); pretrain LLM (GPT); bài tập sinh thơ bằng GPT-2; fine-tune LLM; reasoning và alignment; hệ thống RAG đơn giản; RAG chuyên sâu.
- AWS `DA/DE/MLOps/DS`: AWS Cloud Practitioner phần 7-9.
- Graph Neural Network `MLE/AIE/RD`: phân loại node; dự đoán tính chất phân tử; project GNN.
- LLMOps `DE/AIE`: các mẫu hệ thống RAG thường gặp; inference và serving bằng vLLM; tự động hóa và orchestration.
- Chủ đề nâng cao `MLE/AIE/RD`: Active Learning; Federated Learning; Continual Learning.
- Project 9.1: PEFT cho bài trắc nghiệm.
- Project 9.2: RAG cho hệ thống học tập.
- **Thêm của mình:** sản phẩm mở rộng SP3 (RAG tự viết), SP4 (bộ eval) và SP6 (fine-tune, local model). Từ đây mọi thay đổi prompt hoặc pipeline đều có số trước và sau.
- Tự học 3D Point Cloud: 2 bài và 1 project.
- Tự học Flow Matching: 2 bài và 1 project.
- Tự học MLOps nâng cao: Kubernetes; Kubeflow; nền tảng dữ liệu và AI với Databricks.

### Module 10: AI Agent và đa phương thức

- Lớp chính: AI agent dùng tool calling; ReAct agent; đánh giá LLM; an toàn của LLM; Vision Language Model (2 bài).
- World Model `RD/MLE/AIE`: 2 bài và 1 project.
- LLM nâng cao `RD/AIE`: Small Language Models; MCP; multi-agent và gRPC.
- Tự động hóa DA/DS bằng GenAI: Text2SQL; sinh báo cáo; tự động hóa DA/DS end-to-end bằng AI agent.
- Project 10.1: multi-agent dùng Vision Language Model.
- Project 10.2: agent điều khiển máy tính đơn giản.
- **Thêm của mình:** sản phẩm mở rộng SP5 (agent tự viết, MCP server) và SP7 (capstone).
- Tự kiểm tra cuối lộ trình: 4 phần DS, ML, DL, LLM.

## Sản phẩm mở rộng

Các sản phẩm ứng dụng LLM, giữ lại từ lộ trình cũ. Mỗi sản phẩm gắn với module đã có đủ kiến thức nền. Sản phẩm sau dùng lại code của sản phẩm trước (ví dụ SP4 đo SP3, SP7 gộp SP2, SP3, SP5). Nguyên tắc chung: tự viết bằng code thuần trước, dùng framework sau. Từ SP4 trở đi, mọi thay đổi prompt hoặc pipeline phải có số eval trước và sau.

### SP1 - CLI Chat Assistant (sau Module 1)

Chatbot chạy trong terminal, nhớ hội thoại và biết mỗi phiên tốn bao nhiêu tiền. Cần: hàm, dict, list, file JSON, xử lý lỗi, `httpx`.

- [ ] Gọi LLM API lần đầu, in toàn bộ response để xem cấu trúc (content, usage, stop reason).
- [ ] Vòng lặp chat gửi kèm lịch sử hội thoại.
- [ ] Stream câu trả lời từng đoạn ra màn hình.
- [ ] System prompt: 3 persona (gia sư, reviewer code, người dịch), so cùng một câu hỏi.
- [ ] Đếm token và tính chi phí sau mỗi lượt theo bảng giá của provider.
- [ ] Thử temperature 0, 0.5, 1 trên cùng prompt 5 lần, ghi độ ổn định.
- [ ] Khi lịch sử gần đầy context window: cắt tin nhắn cũ, rồi thử thay bằng tóm tắt.
- [ ] Lưu và mở lại phiên chat từ file JSON.
- [ ] Retry có exponential backoff khi rate limit, timeout, mất mạng.
- [ ] Tách phần gọi model ra interface riêng để đổi provider chỉ sửa một chỗ.
- [ ] Tự thử prompt injection vào chatbot của mình, ghi lại kết quả.

Xong khi: chat liên tục 50 lượt không lỗi, biết chính xác chi phí mỗi phiên, đổi provider chỉ sửa một chỗ.

### SP2 - Data Extractor (sau Module 8)

Trích dữ liệu có cấu trúc từ hóa đơn, CV hoặc email ra JSON đúng schema.

- [ ] Thu thập 20 file mẫu thật (đã xóa thông tin nhạy cảm), tự điền đáp án đúng cho từng file.
- [ ] Định nghĩa schema bằng Pydantic, dùng structured output hoặc tool calling.
- [ ] Validate kết quả, sai format thì gửi lỗi lại cho model sửa, tối đa 2 lần.
- [ ] Hỗ trợ ảnh và PDF.
- [ ] Script so kết quả với đáp án, tính tỉ lệ đúng từng field.
- [ ] Sửa prompt cho field sai nhiều nhất, chạy lại và so số.

Xong khi: chạy trên 20 file, có bảng tỉ lệ đúng từng field, không file nào làm chương trình crash.

### SP3 - RAG tự viết từ đầu (cùng Module 9, mở rộng Project 9.2)

Hỏi đáp trên tài liệu của chính mình, luôn trích dẫn nguồn, không dùng LangChain hay LlamaIndex.

- [ ] Đọc 20-50 file PDF và Markdown ra text sạch.
- [ ] Chunking theo số ký tự có overlap, rồi theo heading. In vài chunk ra xem bằng mắt.
- [ ] Embedding từng chunk, tự tính cosine similarity bằng Numpy.
- [ ] Chuyển sang vector database (pgvector hoặc Chroma), so với bản Numpy.
- [ ] Ghép retrieval với LLM: top-k chunk vào prompt, trả lời kèm trích dẫn file và đoạn.
- [ ] Tài liệu không có thông tin thì trả lời "không tìm thấy" thay vì bịa.
- [ ] Lọc theo metadata (tên file, trang, ngày).
- [ ] Hybrid search (BM25 + embedding), reranking, query rewriting.
- [ ] Thêm, sửa, xóa tài liệu mà không tạo lại toàn bộ embedding.
- [ ] Bọc thành API FastAPI: `/ingest` và `/ask`.

Xong khi: mọi câu trả lời đều chỉ ra đoạn tài liệu gốc, câu hỏi ngoài tài liệu được trả lời "không tìm thấy".

### SP4 - Bộ eval cho RAG (ngay sau SP3)

Công cụ đo chất lượng để mọi thay đổi về sau đều có số chứng minh tốt hơn hay tệ hơn.

- [ ] Tự viết 30-50 cặp câu hỏi và đáp án chuẩn, ghi rõ chunk chứa đáp án. Thêm 5-10 câu không có trong tài liệu.
- [ ] Đo retrieval: hit rate (lấy đúng chunk trong top-k) và MRR (vị trí của chunk đúng).
- [ ] Đo câu trả lời bằng LLM-as-judge (đúng hay sai, có bám nguồn không). Tự chấm tay 10 câu để kiểm tra judge có đáng tin không.
- [ ] So 3 kích thước chunk, và có hoặc không có hybrid search, reranking, query rewriting. Chỉ giữ thứ thật sự tăng điểm.
- [ ] Gói thành một lệnh `python eval.py`, in bảng điểm và lưu lịch sử từng lần chạy.

Xong khi: có bảng điểm so sánh ít nhất 4 cấu hình và giải thích được vì sao cấu hình thắng tốt hơn.

### SP5 - Agent có tools và MCP (cùng Module 10)

Agent tự chọn và gọi tool để làm tác vụ nhiều bước. Tự viết agent loop trước, dùng framework sau.

- [ ] Một tool đơn giản (máy tính, xem giờ): model gọi tool, code thực thi và trả kết quả về.
- [ ] Tự viết agent loop có giới hạn số vòng lặp tối đa.
- [ ] Tool đọc ghi file giới hạn trong thư mục sandbox, tool tìm web, tool truy vấn RAG của SP3.
- [ ] Log từng bước (tool nào, input gì, kết quả gì) để trace lại được.
- [ ] Tool lỗi thì trả lỗi về cho model tự thử cách khác. Hỏi xác nhận trước khi ghi hoặc xóa file.
- [ ] 10 tác vụ nhiều bước làm bộ test, ghi lại mọi lần fail.
- [ ] Viết MCP server cung cấp tool RAG, kết nối với một client có sẵn và với agent của mình.
- [ ] Viết lại agent bằng một framework (LangGraph hoặc một Agent SDK), so số dòng code, độ dễ debug và kết quả trên 10 tác vụ.
- [ ] Thử prompt injection giấu trong nội dung web hoặc file, ghi lại cách agent phản ứng và cách giảm rủi ro.

Xong khi: agent làm được phần lớn 10 tác vụ, trace được từng bước và giải thích được vì sao các tác vụ còn lại fail.

### SP6 - Fine-tune và local model (cùng Module 9)

So fine-tune, model local và API bằng số liệu eval.

- [ ] Viết quyết định ngắn: bài toán của mình nên fine-tune, dùng prompt hay RAG, vì sao.
- [ ] Dataset 100-500 mẫu cho một tác vụ hẹp (ví dụ trích dữ liệu của SP2), chia train và test không để lẫn.
- [ ] Fine-tune model nhỏ bằng LoRA hoặc QLoRA (`peft`), đo điểm trước và sau trên cùng tập test.
- [ ] Ghi chi phí, thời gian, và kết luận có đáng fine-tune không.
- [ ] Chạy model nhỏ bằng Ollama, cắm vào interface của SP1, cho SP3 chạy được với cả API và local.
- [ ] Chạy bộ eval SP4 với cả hai, so chất lượng, tốc độ, chi phí. Thử 2 mức quantization.

Xong khi: có điểm trước và sau fine-tune trên cùng tập test, có bảng so sánh local và API, đổi qua lại chỉ bằng một dòng config.

### SP7 - Capstone: trợ lý học tập (sau Module 10)

Gộp các sản phẩm trước thành app thật có link public: nạp tài liệu, hỏi đáp có nguồn, agent tạo quiz và tóm tắt. Có ý tưởng app khác giải quyết vấn đề thật của mình thì đổi ý tưởng, giữ nguyên các bước.

- [ ] Trang mô tả: người dùng là ai, 3 tính năng chính, sơ đồ kiến trúc.
- [ ] Backend FastAPI gộp RAG (SP3) và agent (SP5), PostgreSQL + pgvector lưu người dùng, tài liệu, lịch sử chat.
- [ ] UI (Streamlit hoặc Next.js): upload file, chat, xem nguồn. Tạo quiz bằng structured output của SP2.
- [ ] Auth cơ bản, mỗi người chỉ thấy tài liệu của mình.
- [ ] Tracing mỗi request (prompt, response, token, latency, chi phí) và dashboard theo ngày.
- [ ] Đưa bộ eval SP4 vào CI (GitHub Actions).
- [ ] Guardrails: chặn prompt injection cơ bản, giới hạn độ dài input, rate limit theo người dùng.
- [ ] Giảm chi phí bằng cache và model nhỏ cho việc đơn giản, đo trước và sau.
- [ ] Test cho các endpoint chính. Docker Compose chạy bằng một lệnh, deploy lên cloud, API key để trong biến môi trường.
- [ ] Cho 3-5 người dùng thử, sửa lỗi quan trọng nhất, chạy lại eval.
- [ ] README hoàn chỉnh (demo GIF, kiến trúc, bảng eval, chi phí mỗi request, quyết định kỹ thuật) và một bài blog về điều học được nhiều nhất.

Xong khi: có link demo public người khác dùng được, eval chạy tự động trong CI, README đủ để nhà tuyển dụng hiểu mình đã làm gì trong 5 phút.

## Hồ sơ và phỏng vấn (sau cùng)

Không thêm kiến thức mới, chỉ biến những gì đã làm thành hồ sơ và luyện nói về nó. Dùng lại tài liệu trong vault: `04 Sự nghiệp` (CV, giới thiệu bản thân, STAR, câu hỏi phỏng vấn) và `02 Kiến thức/DSA`.

- [ ] Chọn 3-4 project mạnh nhất (gợi ý: capstone, RAG kèm eval, agent, một project ML hoặc deep learning có số).
- [ ] Viết lại README từng project theo cùng một khuôn: bài toán, kiến trúc, bảng số, quyết định kỹ thuật, cách chạy.
- [ ] Dọn GitHub: ghim repo, kiểm tra không còn API key hoặc dữ liệu cá nhân trong lịch sử commit.
- [ ] CV theo từng project, mỗi dòng có một con số (độ chính xác, chi phí, độ trễ). Giới thiệu bản thân 1 phút bằng tiếng Việt và tiếng Anh.
- [ ] Ôn thành tiếng: LLM và RAG (token, context window, hallucination, chunking, retrieval metrics, eval); ML (overfitting, bias và variance, metrics, data leakage); Python và DSA.
- [ ] Thiết kế hệ thống nhỏ, ví dụ "chatbot hỏi đáp tài liệu cho 1.000 người dùng": sơ đồ, chi phí, độ trễ, eval.
- [ ] Mock interview với bạn bè hoặc tự ghi âm rồi nghe lại.

## Checklist kỹ năng cuối lộ trình

Đánh dấu khi giải thích được cho người khác và có code chứng minh.

- [ ] Tự viết class, hàm, xử lý lỗi, type hints và test `pytest` trong Python mà không nhìn mẫu.
- [ ] Dùng Numpy và Pandas để làm sạch, biến đổi và trực quan hóa dữ liệu.
- [ ] Giải thích được vector, ma trận, xác suất, thống kê ở mức dùng cho ML.
- [ ] Làm một bài toán ML từ dữ liệu thô đến model đóng gói, có baseline và metrics.
- [ ] Giải thích được overfitting, data leakage và vì sao accuracy có thể đánh lừa.
- [ ] Tự viết vòng huấn luyện bằng PyTorch, đọc được kiến trúc CNN và Transformer ở mức cơ chế.
- [ ] Deploy model bằng FastAPI và Docker, có versioning và CI/CD.
- [ ] Giải thích được token, context window, temperature và vì sao model hallucinate.
- [ ] Gọi LLM API có streaming, retry và đếm chi phí. Lấy structured output đúng schema.
- [ ] Tự viết RAG từ đầu và bộ eval cho retrieval và câu trả lời, biết khi nào LLM-as-judge không đáng tin.
- [ ] Tự viết agent loop có tool calling, trace được từng bước. Viết được MCP server.
- [ ] Fine-tune một model nhỏ và chứng minh bằng eval là nó tốt hơn hoặc không. So được local model với API bằng số.
- [ ] Biết các rủi ro bảo mật chính (prompt injection, lộ dữ liệu) và cách giảm.
- [ ] Deploy app AI có tracing, theo dõi chi phí và eval trong CI.

## Mẫu nhật ký mỗi buổi

Copy vào `journal/YYYY-MM-DD.md`, mỗi buổi một file.

```markdown
# Bài X.Y - Tên bài

## Hôm nay làm gì
- 

## Lỗi gặp và cách sửa
- 

## Học được
- 

## Còn chưa hiểu
- 

## Buổi sau
- 
```

## Nguồn tham khảo

Khung module, thứ tự chủ đề và đề bài mini-app, project của lộ trình này dựa trên chương trình AIO của AI VIET NAM:

- File lịch học `AIO2026_v7.xlsx` trong [folder Drive "Combo: PreAIO2025 + AIO2026"](https://drive.google.com/drive/folders/1dBlxUMCeAjzCoX6p-ImJtlQxmLzJuCYr) do AI VIET NAM chia sẻ: nguồn chính của khung 10 module, nội dung từng buổi và nhãn hướng nghề.
- [Lộ trình AIO2027](https://learning.aivietnam.edu.vn/lo-trinh/): đối chiếu khi khung 2026 chưa rõ.
- [Trang tuyển sinh AIO2027](https://aio.aivietnam.edu.vn/): mô tả hình thức học và cấu trúc track.

Tài liệu học:

- [Python Tutorial](https://docs.python.org/3/tutorial/): tài liệu đọc chính cho Module 1.
- [Numpy](https://numpy.org/doc/stable/user/absolute_beginners.html), [Pandas](https://pandas.pydata.org/docs/getting_started/index.html), [scikit-learn](https://scikit-learn.org), [PyTorch tutorials](https://pytorch.org/tutorials), [Hugging Face Learn](https://huggingface.co/learn): tài liệu cho Module 2-9, chọn lại khi chi tiết hóa từng module.
- [Streamlit](https://docs.streamlit.io): cho Project 1.1.
- [FastAPI](https://fastapi.tiangolo.com): backend cho Module 3, 5 và SP3, SP7.
- [Model Context Protocol](https://modelcontextprotocol.io): cho SP5.
- [Ollama](https://ollama.com): chạy model local cho SP6.
- Tài liệu chính thức của LLM provider ([Claude](https://docs.claude.com) hoặc [OpenAI](https://platform.openai.com/docs)): prompt engineering, tool use, structured output cho SP1-SP7.

Trước khi dùng dịch vụ có phí, kiểm tra lại giới hạn miễn phí và bảng giá hiện tại.
