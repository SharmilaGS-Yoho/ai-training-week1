
import requests

url = "https://jsonplaceholder.typicode.com/posts/"

response = requests.get(url)
print("*******GET***********")
print(response.status_code)

if response.status_code == 200:
    data = response.json()
    for i in data:
        if i["id"] < 6:
            print("ID -",i["id"])
            print("Title",i["title"])
            
print("*******POST***********")
datas = {
    "title": "Python Learning",
    "body": "Learning HTTP methods using Python",
    "userId": 11
}

response = requests.post(url, json=datas)
data1 = response.json()
print("POST",response.status_code,",","id",data1["id"])

print("*******PUT***********")
url = "https://jsonplaceholder.typicode.com/posts/1"
datas = {
    "title": "Java Learning",
    "body": "Learning HTTP methods using java",
    "userId": 1
}
response=requests.put(url,json=datas)
print("PUT",response.status_code)

print("*******PATCH***********")
datas = {
    "title": "Core Java"
}

response = requests.patch(url, json=datas)
print("PATCH",response.status_code)


print("*******DELETE***********")
response = requests.delete(url)

print("DELETE",response.status_code)


print("*******GET/POST/9999***********")
url = "https://jsonplaceholder.typicode.com/posts/9999"

response = requests.get(url)

print("Status Code:", response.status_code)


if response.status_code == 404:
    print("GET /posts/9999 -> 404 Not found \n Sorry! The requested post was not found.")

else:
    print("Something went wrong. Please try again.")

print("*******STATUS CODES***********")
def explain_status(code):

    if code == 200:
        return "Success! Request completed successfully."

    elif code == 201:
        return "Created! New resource created successfully."

    elif code == 400:
        return "Bad Request! Please check your input."

    elif code == 401:
        return "Unauthorized! Authentication is required."

    elif code == 404:
        return "Not Found! Requested resource does not exist."

    elif code == 500:
        return "Internal Server Error! Something went wrong on the server."

    else:
        return "Unknown status code."


print(explain_status(200))
print(explain_status(201))
print(explain_status(400))
print(explain_status(401))
print(explain_status(404))
print(explain_status(500))
