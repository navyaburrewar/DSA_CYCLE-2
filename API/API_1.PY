"""
import requests

react_1 = requests.get("https://randomuser.me/api/")
print(react_1.status_code)
print(react_1.text)

"""
#we are trying to get some data from an external api -- if we get the data it will show data with status code 200



# Handling Response (status_code, .json())

# import requests

# output = requests.get("https://dog.ceo/api/breeds/image/random") #200

# if output.status_code == 200:
#     data = output.json()
#     print(data)
#     print("Image URL:", data["message"])
#     print("Status:", data["status"])
# else:
#     print("Error:", output.status_code)



# import requests

# try:
#     response = requests.get("https://jsonplaceholder.typicode.com/posts/6")
#     response.raise_for_status()
#     print(response.json())

# except Exception as e:
#     print("Error:", e)
# """

import requests

output = requests.get("https://randomuser.me/api/")

print(output.status_code)
print(output.text)