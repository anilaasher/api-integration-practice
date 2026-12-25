import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_customer(customer_id: int) -> dict:
    response = requests.get(f"{BASE_URL}/users/{customer_id}", timeout=10)
    response.raise_for_status()
    return response.json()

def change_for_crm(customer: dict) -> dict:
    return {
        "full_name": customer["name"],
        "email": customer["email"],
        "city": customer["address"]["city"],
    }

def send_to_crm(record: dict) -> dict:
    response = requests.post(f"{BASE_URL}/posts", json=record, timeout=10)
    response.raise_for_status()
    return response.json()

try:
    customer = get_customer(1)
    print("1. Got customer:", customer["name"])

    record = change_for_crm(customer)
    print("2. Changed to:", record)

    reply = send_to_crm(record)
    print("3. Sent. CRM replied:", reply)
except requests.exceptions.HTTPError as error:
    print("The API returned an error:", error)
except requests.exceptions.ConnectionError:
    print("Could not connect. Check your internet.")