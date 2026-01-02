import json

# with open("data.json", "r") as f:
#     data = json.load(f)

# print(data)



def load_data (filename):
   with open(filename, "r" ) as file :
      data = json.load(file)
      return data
   

def display_users(data):
    print("Users and Their Connections:\n")
    for user in data["users"]:
        print(f"{user['name']} (ID: {user['id']}) - Friends: {user['friends']} - Liked Pages: {user['liked_pages']}")
    print("\nPages:\n")
    for page in data["pages"]:
        print(f"{page['id']}: {page['name']}")

#         # Load and display the data
# data = load_data("data.json")
# display_users(data)

data = load_data("data.json")
display_users(data)