from django.shortcuts import render

def principal(request):
    return render(request, 'principal.html')

def contacto(request):
    return render(request, 'contacto.html')

def cursos(request):
    return render(request, 'cursos.html')