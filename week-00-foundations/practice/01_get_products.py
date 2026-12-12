import httpx

BASE_URL = "https://672a15f3976a834dd0221493.mockapi.io/api/v1/product"

# --- 1. Lấy danh sách ---
response = httpx.get(BASE_URL)

# print("Status:", response.status_code)
# print("Content-Type:", response.headers["content-type"])

products = response.json()  # JSON dạng mảng -> list các dict
# print("Kiểu dữ liệu:", type(products), "| Số sản phẩm:", len(products))

print("\n--- Sản phẩm đầu tiên (dict thô) ---")
print(products[0])

# --- 2. Hiển thị dạng bảng ---
print("\n--- Danh sách ---")
print(f"{'ID':<4} {'Tên':<12} {'Giá':>5} {'Số lượng':>9}")
for product in products:
    print(f"{product['id']:<4} {product['name']:<12} {product['price']:>5} {product['quantity']:>9}")

# --- 3. Lấy một sản phẩm theo id ---
one = httpx.get(f"{BASE_URL}/3")
print("\n--- GET /product/3 ---")
print("Status:", one.status_code)
print(one.json())

# --- 4. Id không tồn tại ---
missing = httpx.get(f"{BASE_URL}/99999")
print("\n--- GET /product/99999 ---")
print("Status:", missing.status_code)
print("Body:", missing.text)
