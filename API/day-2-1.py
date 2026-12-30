#  the below things for the to understand what actually happeninhg in 
# knowing the data in api    


"""
import requests

output = requests.get("https://jsonplaceholder.typicode.com/users")
data=output.json()
print(data)

print(output.status_code)
print(output.text)
print(type(data))
print(type(data[0]))
print(data[0].keys())

"""

#  2. for the correct excution
"""
import requests
output=requests.get("https://jsonplaceholder.typicode.com/posts")
print("Status_code:",output.status_code )

if output.status_code ==200:
    data=output.json()
    print("data type:",type(data))
    print("first user:",data[0])
    print("first user keys:",data[0].keys())
else:    
    print("ERROR:",output.status_code)    

"""





"""
#  this code specialy for the else wrong output beacuse of the wrong 
import requests

url = "https://jsonplaceholder.typicode.com/invalid"

output = requests.get(url)

print("Status Code:", output.status_code)

if output.status_code == 200:
    data = output.json()
    print("Data Type:", type(data))
    print("First Post:", data[0])
    print("First Post Keys:", data[0].keys())

else:
    print("ERROR:", output.status_code)
"""




# ====================for posting ==============================

import requests
new_post={
    "username": "navya",
    "entercode":345,
    "password" : 123
}
response=requests.post("https://jsonplaceholder.typicode.com/posts",
        json=new_post               )

if response.status_code==201:
   post_data=response.json()
   print("username:",post_data["username"] ) 
   print("entercode:",post_data["entercode"] ) 
   print("password:",post_data["password"] ) 
else:
    print("POST Error:", response.status_code)
      
#=============