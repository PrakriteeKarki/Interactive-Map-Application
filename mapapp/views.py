from django.shortcuts import render
from .models import EVChargingLocation
from geopy.distance import geodesic
from django.http import JsonResponse
# Create your views here.
def home(request):
    stations = list(EVChargingLocation.objects.all().values('latitude','longitude'))
    return render(request,'index.html',{'stations':stations})

def nearest_station(request):
    stations = list(EVChargingLocation.objects.all().values('latitude','longitude'))
    latitude = request.GET.get('latitude')
    longitude = request.GET.get('longitude')
    user_coordinate = (latitude,longitude)
    station_distance= {}
    for station in stations:
        station_location = (float(station['latitude']), float(station['longitude']))
        distance = geodesic(station_location,user_coordinate).km
        station_distance[distance]=station_location
        
    min_distance = min(station_distance)
    station_coords = station_distance[min_distance]


    return JsonResponse({
        'coordinates':station_coords,
        'distance':min_distance,
    })