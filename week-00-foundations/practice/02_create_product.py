import httpx

BASE_URL = "https://672a15f3976a834dd0221493.mockapi.io/api/v1/product"

new_product = {
    "name": "Bàn phím cơ",
    "price": 55,
    "quantity": 10,
    "image": "image 34",
}

response = httpx.post(BASE_URL, json=new_product)

print("Status:", response.status_code)
print(response.json())
print("Header đã gửi:", response.request.headers["content-type"])
print("Body đã gửi:", response.request.content)
