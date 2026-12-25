import requests

def send_stock_update(item: str, remove: int) -> dict:
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {"item_name": item, "remove": remove}
    response = requests.post(url, json=data, timeout=10)
    response.raise_for_status()
    print("Status code:", response.status_code)
    return response.json()

try:
    reply = send_stock_update("Blue jumper", 1)
    print("API replied:", reply)
except requests.exceptions.HTTPError as error:
    print("The API returned an error:", error)
except requests.exceptions.ConnectionError:
    print("Could not connect. Check your internet.")