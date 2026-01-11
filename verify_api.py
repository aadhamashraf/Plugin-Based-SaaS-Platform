import time
import requests
import sys

BASE_URL = "http://127.0.0.1:8000"

def wait_for_server():
    print("Waiting for server to start...")
    for _ in range(10):
        try:
            response = requests.get(BASE_URL + "/")
            if response.status_code == 200:
                print("Server is up!")
                return True
        except requests.ConnectionError:
            time.sleep(1)
    return False

def test_tenant_flow():
    print("Testing Tenant Flow...")
    
    # 1. Create Tenant
    slug = f"test-tenant-{int(time.time())}"
    payload = {
        "name": "Test Tenant",
        "slug": slug,
        "description": "A test tenant created by verification script."
    }
    
    print(f"Creating tenant: {slug}")
    response = requests.post(f"{BASE_URL}/tenants/", json=payload)
    if response.status_code != 200:
        print(f"Failed to create tenant: {response.text}")
        sys.exit(1)
        
    data = response.json()
    tenant_id = data["id"]
    print(f"Created Tenant ID: {tenant_id}")
    
    # 2. Get Tenant by ID
    print(f"Fetching tenant by ID: {tenant_id}")
    response = requests.get(f"{BASE_URL}/tenants/{tenant_id}")
    if response.status_code != 200:
        print(f"Failed to get tenant: {response.text}")
        sys.exit(1)
        
    validation = response.json()
    assert validation["slug"] == slug
    assert validation["name"] == "Test Tenant"
    
    # 3. List Tenants
    print("Listing tenants...")
    response = requests.get(f"{BASE_URL}/tenants/")
    items = response.json()
    assert len(items) >= 1
    found = any(t["id"] == tenant_id for t in items)
    if found:
        print("Tenant found in list.")
    else:
        print("Tenant NOT found in list!")
        sys.exit(1)

    print("Tenant Flow Verified Successfully!")

def test_auth_flow():
    print("\nTesting Auth Flow...")
    
    # 1. Register User
    email = f"user-{int(time.time())}@example.com"
    password = "securepassword123"
    
    print(f"Registering user: {email}")
    payload = {"email": email, "password": password}
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    
    if response.status_code != 200:
        print(f"Failed to register user: {response.text}")
        sys.exit(1)
        
    user_data = response.json()
    assert user_data["email"] == email
    print(f"Registered User ID: {user_data['id']}")
    
    # 2. Login
    print("Logging in...")
    response = requests.post(f"{BASE_URL}/auth/login", json=payload)
    
    if response.status_code != 200:
        print(f"Failed to login: {response.text}")
        sys.exit(1)
        
    token_data = response.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"
    print("Login successful! Token received.")

    print("Auth Flow Verified Successfully!")

if __name__ == "__main__":
    if wait_for_server():
        test_tenant_flow()
        test_auth_flow()
    else:
        print("Server failed to start.")
        sys.exit(1)
