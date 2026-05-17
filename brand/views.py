from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Bizning avtomobil do'konimizga xush keilibsiz!")

def cars(request):
    return HttpResponse("Mashinalar sahifasiga xush kelibsiz!")