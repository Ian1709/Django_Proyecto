from django.shortcuts import render

def sumar(request, num1, num2):
    context = {
        'titulo': 'Suma',
        'operacion': 'Resultado de la Suma',
        'num1': num1,
        'num2': num2,
        'simbolo': '+',
        'resultado': num1 + num2
    }
    return render(request, 'operaciones_tarea/resultado.html', context)

def restar(request, num1, num2):
    context = {
        'titulo': 'Resta',
        'operacion': 'Resultado de la Resta',
        'num1': num1,
        'num2': num2,
        'simbolo': '-',
        'resultado': num1 - num2
    }
    return render(request, 'operaciones_tarea/resultado.html', context)

def multiplicar(request, num1, num2):
    context = {
        'titulo': 'Multiplicación',
        'operacion': 'Resultado de la Multiplicación',
        'num1': num1,
        'num2': num2,
        'simbolo': '×',
        'resultado': num1 * num2
    }
    return render(request, 'operaciones_tarea/resultado.html', context)