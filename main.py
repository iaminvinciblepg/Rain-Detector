import requests
import os
from twilio.rest import Client
N_LAT=9.081999
N_LONG=8.675277
api_key="YOUR_API_KEY"

account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"

params={
    "lat":N_LAT,
    "lon":N_LONG,
    "appid":api_key,
    "cnt":4
}

response=requests.get(url="https://api.openweathermap.org/data/2.5/forecast",params=params)
response.raise_for_status()
data=response.json()
#print(data["list"][3]["weather"])
#print(data["list"][3]["dt_txt"])
will_rain=False
for list in data["list"]:
    weather_id=list["weather"][0]["id"]
    if weather_id<700:
        will_rain=True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_='YOUR_TWILIO_WHATSAPP_NUMBER',
        body="🌧 Rain is coming soon! Don’t forget your umbrella ☂️",
        to='YOUR_PERSONAL_WHATSAPP_NUMBER'
    )
    print(message.status)