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

#print(" API Key:", api_key)Day2_Task2_API_Practicekey.py