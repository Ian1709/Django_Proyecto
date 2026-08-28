from django.shortcuts import render

def landing(request):
    return render(request, 'sesion01/landing.html')