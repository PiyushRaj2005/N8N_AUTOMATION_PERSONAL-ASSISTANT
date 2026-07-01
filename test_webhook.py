import requests

user_message = "Can you tell me about black holes in 3-4 lines?"
request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/175ba4fe-1d7c-4d38-b6d8-39e7dcf183a8"

response = requests.post(url, json=request_message)

print(response.status_code)
print(response.text)

try:
    data = response.json()
    if isinstance(data, list):
        print(data[0].get("output"))
    else:
        print(data.get("output"))
except Exception as e:
    print("Error parsing response:", e)