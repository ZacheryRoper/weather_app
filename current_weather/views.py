from django.shortcuts import render
import requests
import datetime

#the request variable refers to the web page request that we started. 
def index(request):

#the input element in our html file allows for user input to be submitted to a server, 
#allowing us to collect their input data. We assign that to the variable city if present.
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Sacramento'

#appid contains the API key required for the weather information, URL contains the url needed to 
#access the API, PARAMS defines the city we're searching for as well as the appid needed, which is
#pass to the requests.get() function. This function performs the request using the url and ]
#parameters defined, and RES contains the json() version of that result. We then parse the 
#json file for the information we need, and use return render(request) to pass all of the info to html.
    appid = 'e57ff6d7d4a4c0f871e335413a6decb2'
    URL = 'https://api.openweathermap.org/data/2.5/weather'
    PARAMS = {'q':city, 'appid':appid}
    r = requests.get(url=URL, params=PARAMS)
    res = r.json()
    description = res['weather'][0]['description']
    icon = res['weather'][0]['icon']
    temperature = res['main']['temp']

    date = datetime.date.today()
    context = {'description':description, 'icon':icon, 'temperature':temperature, 
               'date':date, 'city':city}
    return render(request, 'current_weather/index.html', context)
