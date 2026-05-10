from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(response):
    return HttpResponse("Hello, world! This is my new app.")

def view1(response):
    return HttpResponse("This is view 1 of my new app.")