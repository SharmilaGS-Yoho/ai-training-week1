
from utils.math_tools import add, average


result = add(10, 20)
print("Addition:", result)


numbers = [10, 20, 30, 40, 50]

avg = average(numbers)
print("Average:", avg)

import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

url = "https://httpbin.org/headers"
headers = {
    "X-API-Key": api_key
}
response = requests.get(url, headers=headers, timeout=10)


data = response.json()

print("Server received key:", data["headers"]["X-Api-Key"])

#print(" API Key:", api_key)