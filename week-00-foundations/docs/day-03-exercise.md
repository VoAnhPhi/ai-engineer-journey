# Ngày 3 - Gọi HTTP API bằng httpx, đọc config từ .env

Mục tiêu: làm quen với 3 thứ sẽ lặp lại mỗi ngày từ Tuần 1 khi gọi LLM API -
gửi request có header xác thực, giữ API key ngoài code bằng `.env`, và xử lý
lỗi mạng/HTTP thành thông báo dễ hiểu. Thời gian: khoảng 60-80 phút.

API dùng hôm nay: **GitHub REST API**. Không cần key vẫn gọi được (60
request/giờ), có token thì lên 5.000 request/giờ. Cách nó trả lỗi `401`, `404`,
rate limit rất giống Claude API và OpenAI API, nên học ở đây dùng lại được ngay.

## Chuẩn bị

1. Cài thư viện: `uv add httpx python-dotenv`
2. Tạo token (không bắt buộc nhưng nên làm): GitHub -> Settings -> Developer
   settings -> Personal access tokens -> **Fine-grained tokens** -> Generate.
   Repository access: **Public repositories (read-only)**. Không cấp quyền nào khác.
3. Tạo 2 file trong `week-00-foundations/`:
   - `.env.example` (commit file này) - chỉ có tên biến, không có giá trị thật:
     ```
     GITHUB_TOKEN=
     GITHUB_API_TIMEOUT=10
     ```
   - `.env` (không commit) - copy từ `.env.example` rồi điền token thật.
4. Kiểm tra `.env` đã bị Git bỏ qua: `git check-ignore -v .env` phải in ra một
   dòng trỏ tới `.gitignore`. Nếu không in gì, **dừng lại** và sửa trước khi
   điền token.

## Yêu cầu

Viết file `src/week_00_foundations/github_stats.py`, chạy bằng:

```
uv run python -m week_00_foundations.github_stats <username>
```

1. **Config từ `.env`**: đọc `GITHUB_TOKEN` (có thể rỗng) và `GITHUB_API_TIMEOUT`
   (mặc định 10 giây). Gom vào một `dataclass` `Settings` với type hints.
   Token không bao giờ được in ra màn hình, kể cả khi lỗi.
2. **Một `httpx.Client` dùng chung** cho mọi request, đặt sẵn `base_url`,
   `timeout` và header:
   - `Accept: application/vnd.github+json`
   - `X-GitHub-Api-Version: 2022-11-28`
   - `Authorization: Bearer <token>` - chỉ thêm khi có token.
3. **Gọi 2 endpoint**:
   - `GET /users/{username}` - thông tin người dùng;
   - `GET /users/{username}/repos?per_page=100&sort=updated` - danh sách repo.
4. **In thống kê**:
   - tên, số repo public, số follower, ngày tạo tài khoản (`dd/mm/yyyy`);
   - tổng số sao của tất cả repo;
   - top 5 repo nhiều sao nhất (tên, số sao, ngôn ngữ);
   - số repo theo ngôn ngữ, sắp xếp giảm dần (repo không có ngôn ngữ gom vào
     `"(không rõ)"`);
   - dòng cuối: số request còn lại trong giờ, lấy từ header
     `X-RateLimit-Remaining` của response cuối cùng.
5. **Xử lý lỗi**: mỗi tình huống in một thông báo dễ hiểu rồi thoát với exit
   code khác 0, không in stack trace:
   - không truyền username;
   - user không tồn tại (`404`);
   - token sai (`401`);
   - hết rate limit (`403` hoặc `429` kèm `X-RateLimit-Remaining: 0`) - in
     thời điểm được gọi lại, đổi từ header `X-RateLimit-Reset` (Unix timestamp)
     sang giờ địa phương;
   - timeout;
   - không có mạng.
6. **Sửa lỗi encoding của Ngày 2** (xem phần review bên dưới) cho cả
   `order_stats.py` và file mới.

## Gợi ý

- `from dotenv import load_dotenv` rồi gọi `load_dotenv()` trước khi `os.getenv(...)`.
  `os.getenv("X", "10")` trả về **chuỗi**, nhớ đổi kiểu.
- `response.raise_for_status()` ném `httpx.HTTPStatusError`; lấy status bằng
  `exc.response.status_code`.
- Lỗi tầng mạng đều là con của `httpx.RequestError`: `httpx.TimeoutException`,
  `httpx.ConnectError`. Bắt lớp cụ thể trước, lớp cha sau.
- `datetime.fromisoformat("2011-01-25T18:44:36Z")` chạy được từ Python 3.11.
  `datetime.fromtimestamp(ts)` đổi Unix timestamp sang giờ máy.
- `response.headers` không phân biệt hoa thường: `headers["x-ratelimit-remaining"]`
  cũng được.

## Review Ngày 2

Logic đúng: 17 đơn hợp lệ, 3 đơn bỏ qua có lý do, doanh thu `books` tính tay
`370.000 + 420.000 + 350.000 = 1.140.000` khớp với script. Validate kỹ (chặn cả
`bool` giả làm số), exception tách đúng loại, lỗi đi ra `stderr`.

Một bug thật: khi output bị chuyển hướng (`> out.txt`, pipe sang lệnh khác, chạy
trong CI), Python trên Windows ghi stdout bằng bảng mã `cp1252`, không có chữ
tiếng Việt, nên script crash:

```
UnicodeEncodeError: 'charmap' codec can't encode character 'Ổ' in position 5
```

Trong terminal thường bạn không thấy lỗi vì console Windows tự xử lý Unicode.
Cách tái hiện: `uv run python -m week_00_foundations.order_stats data/orders.json > out.txt`.
Cách sửa: gọi `sys.stdout.reconfigure(encoding="utf-8")` (và `sys.stderr` tương tự)
ở đầu `main()`. Lỗi này sẽ quay lại ở Tuần 1, khi model trả lời tiếng Việt và
bạn ghi ra file log.

Nhỏ hơn: phần "số đơn theo status" in theo thứ tự gặp trong file; dùng
`status_counts.most_common()` để sắp giảm dần cho dễ đọc.

## Tự kiểm tra

- [ ] `uv run python -m week_00_foundations.github_stats octocat` in đủ thống kê.
- [ ] Username không tồn tại (ví dụ `khong-co-user-nay-12345`): báo không tìm thấy.
- [ ] Đặt `GITHUB_TOKEN=sai` trong `.env`: báo token không hợp lệ, không in token.
- [ ] Xóa token: vẫn chạy, dòng rate limit hiện khoảng 60 thay vì khoảng 5.000.
- [ ] Đặt `GITHUB_API_TIMEOUT=0.001`: báo timeout.
- [ ] Tắt Wi-Fi: báo không có mạng.
- [ ] Chạy cả hai script với `> out.txt`: không còn `UnicodeEncodeError`.
- [ ] `git status` không thấy `.env`, có thấy `.env.example`.

Làm xong, commit với message `feat(week-00): add github stats script`, viết
nhật ký `journal/2026-12-11.md`, rồi gửi mình review.
