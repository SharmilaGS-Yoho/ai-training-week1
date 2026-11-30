import requests
import json



# 1. Handle Timeout and ConnectionError


url = "https://httpbin.org/headers"

try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    print("Request successful!")
    print(response.json())
except requests.exceptions.Timeout:
    print("Timeout for 5sec. Please try again later.")

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet connection.")

# 2. Handle Timeout using delay/10 with 3 seconds

url = "https://httpbin.org/delay/10"

try:
    response = requests.get(url, timeout=3)

    response.raise_for_status()

    print(response.json())

except requests.exceptions.Timeout:
    print("Timeout for 3sec. Please try again later.")

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet connection.")

#3. Handle HTTP 500 Error




url = "https://httpbin.org/status/500"

try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    print("Request successful!")

except requests.exceptions.Timeout:
    print("Request timed out. Please try again later.")

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")

except requests.exceptions.HTTPError as e:
    print("HTTP Error handled successfully!")
    print("Error details:", e)

#4. Parse nested JSON and save result in result.json

import json

url = "https://httpbin.org/json"


response = requests.get(url, timeout=3)
response.raise_for_status()


data = response.json()


slideshow = data.get("slideshow", {})

result = {
    "author": slideshow.get("author"),
    "date": slideshow.get("date"),
    "title": slideshow.get("title"),
    "slides": slideshow.get("slides", [])
}


with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("Result saved successfully!")
print(result)


#Bonus Challenge
import requests

def safe_get(url):

    for i in range(3):
        try:
            response = requests.get(url, timeout=3)
            response.raise_for_status()

            print("Request successful!")
            return response

        except requests.exceptions.Timeout:
            print("Timeout! Retrying...")

    print("Failed after 3 attempts.")
    return None



url = "https://httpbin.org/delay/10"

response = safe_get(url)

if response:
    print(response.json())
