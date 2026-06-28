import requests

url = ("http://google.com")

response = requests.get(url)

print(f"Status code: {response.status_code}")
print(f"page length: {len(response.text)} characters")

print(response.text[:1000])