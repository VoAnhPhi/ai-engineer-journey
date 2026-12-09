# Ngày 2 - Thống kê đơn hàng từ JSON

Mục tiêu: ôn 4 thứ Python sẽ dùng suốt lộ trình - type hints, `dataclass`,
comprehension, xử lý exception. Thời gian: khoảng 60-80 phút.

## Dữ liệu

- `data/orders.json`: 20 đơn hàng. Có **3 đơn lỗi cố ý**, script phải phát hiện
  và bỏ qua chúng, không được crash.
- `data/broken.json`: file JSON sai cú pháp, dùng để test xử lý lỗi.

Mỗi đơn hợp lệ có: `id`, `customer`, `product`, `category`, `quantity` (số
nguyên > 0), `unit_price` (số > 0), `status`, `created_at` (dạng `YYYY-MM-DD`).

## Yêu cầu

Viết file `src/week_00_foundations/order_stats.py`, chạy bằng:

```
uv run python -m week_00_foundations.order_stats data/orders.json
```

1. **`dataclass` `Order`** với đủ type hints cho từng field. Thêm một
   property `total` = `quantity * unit_price`.
2. **Hàm `load_orders(path: Path) -> tuple[list[Order], list[str]]`** trả về
   danh sách đơn hợp lệ và danh sách thông báo lỗi cho từng đơn bị bỏ qua
   (ví dụ `"Order 1010: unit_price is not a number"`).
3. **Xử lý exception** cho 3 tình huống, mỗi tình huống in một thông báo dễ hiểu
   rồi thoát với exit code khác 0, không in stack trace:
   - file không tồn tại;
   - JSON sai cú pháp (`data/broken.json`);
   - không truyền đường dẫn file.
4. **In thống kê**, chỉ tính các đơn **không bị `cancelled`**:
   - tổng số đơn hợp lệ, số đơn bị bỏ qua và lý do;
   - tổng doanh thu;
   - doanh thu theo `category`, sắp xếp giảm dần;
   - top 3 khách hàng chi tiêu nhiều nhất;
   - số đơn theo từng `status` (lần này tính cả `cancelled`).
5. Dùng **ít nhất 2 comprehension** (list, dict hoặc set) ở chỗ hợp lý.

## Gợi ý

- `json.loads` ném `json.JSONDecodeError`; `Path.read_text` ném `FileNotFoundError`.
- `sys.argv` để đọc tham số, `sys.exit(1)` để thoát với lỗi.
- `collections.Counter` và `defaultdict` giúp gom nhóm gọn hơn.
- In số tiền có dấu phân cách: `f"{12500000:,}"` cho ra `12,500,000`.
- Đọc file có tiếng Việt: `path.read_text(encoding="utf-8")`.

## Tự kiểm tra

- [ ] Chạy với `data/orders.json`: ra đúng 17 đơn hợp lệ và 3 đơn bị bỏ qua, có lý do.
- [ ] Chạy với `data/broken.json`: báo lỗi JSON, không có stack trace.
- [ ] Chạy với `data/khong-co.json`: báo không tìm thấy file.
- [ ] Chạy không có tham số: in hướng dẫn sử dụng.
- [ ] Tự tính tay doanh thu một `category` và so với kết quả script.

Làm xong, commit với message `feat(week-00): add order stats script`, rồi gửi
mình review.
