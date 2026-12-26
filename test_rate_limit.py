import requests

url = "http://127.0.0.1:8000/api/v1/auth/login"

for i in range(7):
    response = requests.post(
        url,
        json={
            "username": "invalid_user",
            "password": "WrongPassword123"
        }
    )

    print(f"Request {i+1}: {response.status_code}")