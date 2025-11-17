import requests
from datetime import datetime

MY_LAT= 20.462521
MY_LNG= 85.882988

parameters= {
    "lat":MY_LAT,
    "lng":MY_LNG,
    "formatted":0
}


response= requests.get("https://api.sunrise-sunset.org/json", params= parameters)
response.raise_for_status()


data= response.json()
sunrise= data["results"]["sunrise"]
sunset= data["results"]["sunset"]
print(data)
print("Sunrise= ", sunrise)
print("Sunset= ", sunset)

time_now= datetime.now()
print(time_now)

print(sunrise.split("T"))