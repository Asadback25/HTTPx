import httpx


# Simple API

resp = httpx.get('https://httpbin.org/get')
print(resp.status_code)

resp = httpx.post('https://httpbin.org/post', json={'foo': 'bar'})
print(resp.status_code)

resp = httpx.put('https://httpbin.org/put', data='hello world')
print(resp.status_code)

resp = httpx.delete('https://httpbin.org/delete')
print(resp.status_code)


# Params

params = {'key':'value', 'key2':'value2'}

resp = httpx.get('https://httpbin.org/get', params=params)
print(resp.url)


# Headers

headers = {'User-Agent': 'my-app/0.0.1'}

resp = httpx.get('https://httpbin.org/get', headers=headers)
print(resp.headers)


# JsonResponse

data = { 'name': 'John', 'age': 30}
resp = httpx.post('https://httpbin.org/post', json=data)
print(resp.json())


# Cookies

resp = httpx.get('https://httpbin.org/cookies/set?chocolate=chip')
print(resp.cookies['chocolate'])