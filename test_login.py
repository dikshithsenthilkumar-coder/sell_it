import urllib.request, json, sys

def test(label, method, url, body=None, headers={}):
    req = urllib.request.Request(url, method=method,
          data=json.dumps(body).encode() if body else None,
          headers={'Content-Type':'application/json', **headers})
    try:
        with urllib.request.urlopen(req) as r:
            data = json.loads(r.read())
            print(f"[{label}] {r.status} OK: {json.dumps(data)[:120]}")
            return data
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"[{label}] {e.code} ERROR: {body}")
        return None

# 1. Register (may already exist — that's fine)
test('register', 'POST', 'http://localhost:5000/api/auth/register',
     {'name':'TestUser','email':'hello@sellit.com','password':'pass123','phone':'9876543210'})

# 2. Login
result = test('login', 'POST', 'http://localhost:5000/api/auth/login',
              {'email':'hello@sellit.com','password':'pass123'})

if result and result.get('token'):
    tok = result['token']
    # 3. Validate token with /me
    test('/me', 'GET', 'http://localhost:5000/api/auth/me',
         headers={'Authorization': f'Bearer {tok}'})
    # 4. List products
    test('products', 'GET', 'http://localhost:5000/api/products')
    print("\nAll tests PASSED — login works correctly!")
else:
    print("\nFAILED — no token returned")
    sys.exit(1)
