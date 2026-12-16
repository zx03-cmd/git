import requests

resp = requests.get("https://api64.ipify.org?format=json", timeout=10)
print(resp.json())
