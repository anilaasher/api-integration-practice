import requests

def get_user(user_id: int) -> dict:
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

try:
    user = get_user(1)
    print(user["name"])
except requests.exceptions.HTTPError as error:
    print("The API returned an error:", error)
except requests.exceptions.ConnectionError:
    print("Could not connect. Check your internet.")