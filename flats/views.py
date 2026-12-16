from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.


def show_message(request):
    return HttpResponse('Hi, Welcome to our apartments.')

# def show_flats(request):
#     #this function being used to prepare the response
#     return HttpResponse("Hi, this page will display all flats in our apartments")


def show_flats(request):
    return HttpResponse('<h1>Hi, below are our flats in our apartments</h1>')