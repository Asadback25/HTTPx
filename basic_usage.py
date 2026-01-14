import requests
import httpx

# 1. By using requests

print('--- requests ---')

resp = requests.get('https://httpbin.org/get')

print(resp.text)

print(resp.json())

print(resp.status_code)

print(resp.headers)

print(resp.cookies)

# 2. And that time we use httpx

print('--- httpx ---')

resp = httpx.get('https://httpbin.org/get')

print(resp.text)

print(resp.json())

print(resp.status_code)

print(resp.headers)

print(resp.cookies)

# The basic usage of both are almost same
