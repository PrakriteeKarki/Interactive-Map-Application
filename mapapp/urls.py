from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.home,name="home"),
    path('nearest_station/',views.nearest_station,name="nearest_station")
]   