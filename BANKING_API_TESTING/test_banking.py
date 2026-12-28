import requests

base_url = "http://127.0.0.1:5001/api"

headers = {
    "Authorization": "Bearer demo-token-123",
    "Content-Type": "application/json"
}


# 1. GET METHOD - Check Balance

url = base_url + "/accounts/101/balance"

response = requests.get(url, headers=headers)

print("\n--- GET METHOD ---")
print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    data = response.json()

    print("Account ID:", data["account_id"])
    print("Balance:", data["balance"])
    print("Currency:", data["currency"])

    assert data["balance"] == 50000
    print("GET API TEST PASSED")
else:
    print("GET API TEST FAILED")


# 2. POST METHOD - Add Beneficiary

url = base_url + "/beneficiaries"

data = {
    "name": "Akash",
    "account_number": "1234567890"
}

response = requests.post(url, json=data, headers=headers)

print("\n--- POST METHOD ---")
print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 201:
    result = response.json()

    print("Beneficiary ID:", result["id"])
    assert result["name"] == "Akash"

    print("POST API TEST PASSED")
else:
    print("POST API TEST FAILED")


# 3. PUT METHOD - Update Complete Details

url = base_url + "/beneficiaries/1"

data = {
    "name": "Akash Kumar",
    "account_number": "9876543210"
}

response = requests.put(url, json=data, headers=headers)

print("\n--- PUT METHOD ---")
print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    result = response.json()

    assert result["name"] == "Akash Kumar"
    print("PUT API TEST PASSED")
else:
    print("PUT API TEST FAILED")


# 4. PATCH METHOD - Update Specific Field

url = base_url + "/beneficiaries/1"

data = {
    "name": "Akash"
}

response = requests.patch(url, json=data, headers=headers)

print("\n--- PATCH METHOD ---")
print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    result = response.json()

    assert result["name"] == "Akash"
    print("PATCH API TEST PASSED")
else:
    print("PATCH API TEST FAILED")


# 5. DELETE METHOD - Delete Beneficiary

url = base_url + "/beneficiaries/1"

response = requests.delete(url, headers=headers)

print("\n--- DELETE METHOD ---")
print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    print("DELETE API TEST PASSED")
else:
    print("DELETE API TEST FAILED")