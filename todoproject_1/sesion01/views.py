from django.shortcuts import render

def welcome(request):
    return render(request, 'sesion01/landing.html')