import httpx

BASE_URL = "https://672a15f3976a834dd0221493.mockapi.io/api/v1/product"

product_id = 4

response = httpx.delete(f"{BASE_URL}/{product_id}")

print("Status:", response.status_code)
print(response.json())