
"""
GET
GET Request

GET is used to retrieve or fetch data from a server.

Example: You want to retrieve information about a particular user.
POST
POST Request

POST is used to send data to a server, usually to create a new resource.

Example: You want to create a new user by sending their name and email.

"""

# create an API which is having get post requests for any free resource external api link




import requests

# ---------------- GET REQUEST ----------------

print("----- GET REQUEST -----")

output = requests.get("https://jsonplaceholder.typicode.com/posts")

if output.status_code == 200:
    data = output.json()

    print("Status Code:", output.status_code)
    print("All Posts:", data)
    print("First Post Title:", data[0]["title"])
    print("First Post Body:", data[0]["body"])

else:
    print("GET Error:", output.status_code)


# ---------------- POST REQUEST ----------------

print("\n----- POST REQUEST -----")

new_post = {
    "userId": 1,
    "title": "Learning Python API",
    "body": "I am practising GET and POST requests."
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post
)

if response.status_code == 201:
    post_data = response.json()

    print("Status Code:", response.status_code)
    print("New Post Details:", post_data)
    print("Post ID:", post_data["id"])
    print("Title:", post_data["title"])
    print("Body:", post_data["body"])

else:
    print("POST Error:", response.status_code)
