import requests

response= requests.get(url="http://api.open-notify.org/iss-now.json")

response.raise_for_status()

data= response.json()

latitude= data["iss_position"]["latitude"]
longitude= data["iss_position"]["longitude"]
location= (latitude, longitude)
print(data)
print(data["iss_position"])
print(location)


# if response.status_code == 404:
#     raise Exception("That resource does not exist")
# elif response.status_code == 401:
#     raise Exception("You are not authorised to access this data")

print("Response= ",response)
print("Response status code= ",response.status_code)