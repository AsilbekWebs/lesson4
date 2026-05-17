from django.urls import path
from .views import home
from .views import cars

urlpatterns = [
    path("home", home),
    path("cars",cars)

]