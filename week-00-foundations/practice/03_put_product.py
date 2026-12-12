import httpx

BASE_URL = "https://672a15f3976a834dd0221493.mockapi.io/api/v1/product"

product_id = 4  # đổi thành id của sản phẩm bạn vừa tạo ở bước POST

updated_product = {
    "name": "Bàn phím cơ (đã sửa)",
    "price": 60,
    "quantity": 10,
    "image": "image 34",
}

response = httpx.put(f"{BASE_URL}/{product_id}", json=updated_product)

print("Status:", response.status_code)
print(response.json())
