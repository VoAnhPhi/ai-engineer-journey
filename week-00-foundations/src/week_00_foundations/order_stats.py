from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
import io
import json
from pathlib import Path
import sys
from typing import Any


@dataclass
class Order:
    id: int | str
    customer: str
    product: str
    category: str
    quantity: int
    unit_price: float
    status: str
    created_at: str

    @property
    def total(self) -> float:
        return self.quantity * self.unit_price


def _validate_order(raw: Any, index: int) -> Order:
    if not isinstance(raw, dict):
        raise ValueError(f"Record #{index}: item is not a JSON object")

    order_id = raw.get("id", f"#{index}")

    required_fields = (
        "id",
        "customer",
        "product",
        "category",
        "quantity",
        "unit_price",
        "status",
        "created_at",
    )
    missing = [
        field for field in required_fields if field not in raw or raw[field] is None
    ]
    if missing:
        raise ValueError(
            f"Order {order_id}: missing required field(s): {', '.join(missing)}"
        )

    for text_field in ("customer", "product", "category", "status"):
        value = raw[text_field]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f"Order {order_id}: {text_field} must be a non-empty string"
            )

    quantity = raw["quantity"]
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError(f"Order {order_id}: quantity is not an integer")
    if quantity <= 0:
        raise ValueError(f"Order {order_id}: quantity must be greater than 0")

    unit_price = raw["unit_price"]
    if isinstance(unit_price, bool) or not isinstance(unit_price, (int, float)):
        raise ValueError(f"Order {order_id}: unit_price is not a number")
    if unit_price <= 0:
        raise ValueError(f"Order {order_id}: unit_price must be greater than 0")

    created_at = raw["created_at"]
    if not isinstance(created_at, str) or len(created_at) != 10:
        raise ValueError(f"Order {order_id}: created_at must match YYYY-MM-DD")
    try:
        date.fromisoformat(created_at)
    except ValueError as exc:
        raise ValueError(f"Order {order_id}: invalid date '{created_at}'") from exc

    return Order(
        id=raw["id"],
        customer=raw["customer"].strip(),
        product=raw["product"].strip(),
        category=raw["category"].strip(),
        quantity=quantity,
        unit_price=float(unit_price),
        status=raw["status"].strip(),
        created_at=created_at,
    )


def load_orders(path: Path) -> tuple[list[Order], list[str]]:
    raw_text = path.read_text(encoding="utf-8")
    data = json.loads(raw_text)

    if not isinstance(data, list):
        raise ValueError("JSON root must be a list of orders")

    valid_orders: list[Order] = []
    errors: list[str] = []

    for idx, item in enumerate(data, start=1):
        try:
            order = _validate_order(item, idx)
            valid_orders.append(order)
        except ValueError as exc:
            errors.append(str(exc))

    return valid_orders, errors


def _format_money(amount: float) -> str:
    if amount.is_integer():
        return f"{int(amount):,}"
    return f"{amount:,.2f}"


def print_report(orders: list[Order], errors: list[str]) -> None:
    # 1. Tổng hợp đơn hợp lệ & đơn bị bỏ qua
    print("=== TỔNG QUAN DỮ LIỆU ===")
    print(f"Đơn hợp lệ : {len(orders)}")
    print(f"Đơn bỏ qua : {len(errors)}")
    for err in errors:
        print(f"  - {err}")

    # List comprehension: lọc các đơn không bị cancelled
    active_orders = [order for order in orders if order.status.lower() != "cancelled"]

    # 2. Tổng doanh thu (không tính cancelled)
    total_revenue = sum(order.total for order in active_orders)
    print("\n=== DOANH THU (KHÔNG TÍNH CANCELLED) ===")
    print(f"Tổng doanh thu: {_format_money(total_revenue)}")

    # 3. Doanh thu theo category, sắp xếp giảm dần
    raw_category_rev: dict[str, float] = defaultdict(float)
    raw_customer_rev: dict[str, float] = defaultdict(float)

    for order in active_orders:
        raw_category_rev[order.category] += order.total
        raw_customer_rev[order.customer] += order.total

    # Dict comprehension: sắp xếp doanh thu theo category giảm dần
    category_revenue = {
        cat: rev
        for cat, rev in sorted(
            raw_category_rev.items(), key=lambda item: item[1], reverse=True
        )
    }

    print("\n=== DOANH THU THEO CATEGORY ===")
    for category, rev in category_revenue.items():
        print(f"  - {category}: {_format_money(rev)}")

    # 4. Top 3 khách hàng chi tiêu nhiều nhất
    top_customers = sorted(
        raw_customer_rev.items(), key=lambda item: item[1], reverse=True
    )[:3]
    print("\n=== TOP 3 KHÁCH HÀNG CHI TIÊU NHIỀU NHẤT ===")
    for rank, (customer, rev) in enumerate(top_customers, start=1):
        print(f"  {rank}. {customer}: {_format_money(rev)}")

    # 5. Số đơn theo từng status (tính cả cancelled)
    status_counts = Counter(order.status for order in orders)
    print("\n=== SỐ ĐƠN THEO TRẠNG THÁI (TẤT CẢ ĐƠN HỢP LỆ) ===")
    for status, count in status_counts.items():
        print(f"  - {status}: {count}")


def _use_utf8_output() -> None:
    # Khi output bị chuyển hướng (> file, pipe, CI), Python trên Windows ghi
    # bằng bảng mã cp1252, không có chữ tiếng Việt -> UnicodeEncodeError.
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")


def main() -> None:
    _use_utf8_output()

    if len(sys.argv) < 2:
        print("Lỗi: Thiếu đường dẫn file dữ liệu JSON.", file=sys.stderr)
        print(
            "Cách dùng: uv run python -m week_00_foundations.order_stats <duong-dan-file.json>",
            file=sys.stderr,
        )
        sys.exit(1)

    file_path = Path(sys.argv[1])

    try:
        orders, errors = load_orders(file_path)
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file '{file_path}'.", file=sys.stderr)
        sys.exit(1)
    except IsADirectoryError:
        print(f"Lỗi: '{file_path}' là thư mục, không phải file JSON.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as exc:
        print(
            f"Lỗi: File '{file_path}' sai cú pháp JSON (dòng {exc.lineno}, cột {exc.colno}): {exc.msg}",
            file=sys.stderr,
        )
        sys.exit(1)
    except ValueError as exc:
        print(f"Lỗi cấu trúc dữ liệu trong '{file_path}': {exc}", file=sys.stderr)
        sys.exit(1)

    print_report(orders, errors)


if __name__ == "__main__":
    main()
