from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def january_challenge(request):
    #response send back to the client
    return HttpResponse("This Works!!!!!!!!!!!!!!!!")

def february_challenge(request):
    return HttpResponse("Work for at least 30 minutes - This is February challenge!")