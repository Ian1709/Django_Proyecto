from django.shortcuts import render
from django.http import HttpResponse

def sumar(request, num1, num2):
    resultado = num1 + num2
    return HttpResponse(f"<h1>La suma de {num1} + {num2} = {resultado}</h1>")

def restar(request, num1, num2):
    resultado = num1 - num2
    return HttpResponse(f"<h1>La resta de {num1} - {num2} = {resultado}</h1>")

def multiplicar(request, num1, num2):
    resultado = num1 * num2
    return HttpResponse(f"<h1>La multiplicación de {num1} * {num2} = {resultado}</h1>")