import requests
import json


get_the_Api = requests.get("https://wttr.in/Dhaka?format=j1")


if get_the_Api.status_code == 200:

    response = get_the_Api.text

    convert_to_obj = json.loads(response)
    current_data = convert_to_obj['current_condition'][0]
    print(current_data)

    city = "Dhaka"
    temperature = current_data['temp_C']
    weather = current_data['weatherDesc'][0]['value']
    humidity = current_data['humidity']
    wind_Speed = current_data['windspeedKmph']


    # Output Weather Information

    print("weather Information")
    print("City:", city)
    print("Temperature:", temperature + "°C")
    print("Weather:", weather)
    print("Humidity:", humidity + "%")
    print("Wind Speed:", wind_Speed, "km/h")
else:
    print("the weather api connection failed")
    





